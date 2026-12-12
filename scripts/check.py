"""公開前の確認と参照整合の検証。いまあるのは、接地検証のやり直しと、解説ファイルの検査である。

claims/ の grounded 方式の主張ファイルと、作業場所にある主張ファイルの案を照合し直す。
あわせて、claims/ の解説ファイルを、主張ファイルと突き合わせて検査する。主張ファイルと
citations、解説ファイルの本文系のキーの検査は、原典を要さない。
原典から全文テキストを作り直し、原典ファイルと全文テキストの SHA-256 が来歴記録と
一致するときだけ照合する。所見に出すのは主張 ID と理由だけで、原典の文は出さない。
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from extractor.chapters import split_chapters
from extractor.drafts import RecordedClaim, find_body_keys, read_citation_chapters, read_claims
from extractor.errors import ExtractError, SourceMissing
from extractor.frontmatter import read_top_level
from extractor.generate import parse_anchors
from extractor.grounding import SUPPORTED, Grounder
from extractor.preconditions import KINDS, find_catalog_entry, find_source_file
from extractor.textize import sha256_file, textize
from extractor.toc import read_toc
from extractor.workdir import CITATIONS_FILE, CLAIMS_FILE, WORK_ROOT


@dataclass(frozen=True)
class Target:
    """照合し直す主張ファイル1つと、その章を引く citations のファイル。"""

    label: str  # 来歴記録の inputs と同じ、起点付きの書き方
    source_id: str
    claims: Path
    citations: Path
    citations_label: str


EXPLANATIONS_SUFFIX = ".explanations.md"


def run_check(*, repo_root: Path) -> int:
    targets = _targets(repo_root)
    explanations = _explanation_files(repo_root)
    if not targets:
        print("check: 照合し直す主張ファイルがない")
    failed = False
    for target in targets:
        failed = _check_body_keys(target) or failed
        try:
            findings, count = _recheck(target, repo_root)
        except SourceMissing as e:
            print(f"{target.label}: 接地検証を省略（{e}）")
            continue
        except ExtractError as e:
            print(f"{target.label}: エラー: {e}")
            failed = True
            continue
        except (OSError, UnicodeError) as e:
            print(f"{target.label}: エラー: ファイルを読めない（{type(e).__name__}）")
            failed = True
            continue
        print(f"{target.label}: 接地検証 {count} 件、所見 {len(findings)} 件")
        for claim_id, reason in findings:
            print(f"  {claim_id}: {reason}")
        failed = failed or bool(findings)
    for path in explanations:
        failed = _check_explanations(path) or failed
    return 1 if failed else 0


def _targets(repo_root: Path) -> list[Target]:
    targets = []
    for kind in KINDS:
        for path in sorted((repo_root / "claims" / kind).glob("*.md")):
            if path.name.endswith(EXPLANATIONS_SUFFIX):
                continue
            # research 方式は原典と照合しない。mode が読めないファイルは、黙って飛ばさない。
            if _is_research(path):
                continue
            citations = repo_root / "citations" / kind / path.name
            targets.append(Target(f"repo:claims/{kind}/{path.name}", path.stem, path, citations,
                                  f"repo:citations/{kind}/{path.name}"))
    tmp = os.environ.get("EXOCORTEX_TMP", "")
    if tmp:
        for path in sorted(Path(tmp, WORK_ROOT).glob(f"*/{CLAIMS_FILE}")):
            source_id = path.parent.name
            label = f"tmp:{WORK_ROOT}/{source_id}/{CLAIMS_FILE}"
            targets.append(Target(label, source_id, path, path.with_name(CITATIONS_FILE),
                                  f"tmp:{WORK_ROOT}/{source_id}/{CITATIONS_FILE}"))
    return targets


def _check_body_keys(target: Target) -> bool:
    """grounded 方式の主張ファイルと、対の citations の本文系のキーを検査する。

    あれば結果を出して True を返す。読めないファイルは、照合のほうが報告するので、ここでは
    飛ばす。research 方式の主張ファイルは検査せず、対の citations も検査しない。
    """
    try:
        if read_top_level(target.claims).get("mode") != "grounded":
            return False
    except (OSError, UnicodeError):
        return False
    failed = False
    for label, path in ((target.label, target.claims), (target.citations_label, target.citations)):
        try:
            keys = find_body_keys(path.read_text(encoding="utf-8")) if path.is_file() else []
        except (OSError, UnicodeError):
            continue
        for key in keys:
            # 値は原典の文でありうるので、キーだけを示す。
            print(f"{label}: エラー: 記録に本文系のキー {key} がある。原典の本文は記録に書かない")
            failed = True
    return failed


def _explanation_files(repo_root: Path) -> list[Path]:
    return [path for kind in KINDS
            for path in sorted((repo_root / "claims" / kind).glob(f"*{EXPLANATIONS_SUFFIX}"))]


def _check_explanations(path: Path) -> bool:
    """解説ファイル1つを検査して結果を出す。所見かエラーがあれば True を返す。"""
    label = f"repo:claims/{path.parent.name}/{path.name}"
    try:
        errors, findings, count = _inspect_explanations(path)
    except ExtractError as e:
        print(f"{label}: エラー: {e}")
        return True
    except (OSError, UnicodeError) as e:
        print(f"{label}: エラー: ファイルを読めない（{type(e).__name__}）")
        return True
    for key in errors:
        # 値は原典の文でありうるので、キーだけを示す。
        print(f"{label}: エラー: 記録に本文系のキー {key} がある。原典の本文は記録に書かない")
    print(f"{label}: 解説 {count} 件、所見 {len(findings)} 件")
    for claim_id, reason in findings:
        print(f"  {claim_id}: {reason}")
    return bool(errors or findings)


def _inspect_explanations(path: Path) -> tuple[list[str], list[tuple[str, str]], int]:
    """(本文系のキー, 主張 ID と理由の所見, 解説の件数) を返す。"""
    text = path.read_text(encoding="utf-8")
    explanations = read_claims(text, first_only=True)
    claims_path = path.with_name(f"{path.name.removesuffix(EXPLANATIONS_SUFFIX)}.md")
    grounded_ids: set[str] = set()
    claims_hash = None
    if claims_path.is_file():
        try:
            provenance = read_top_level(claims_path)
            if provenance.get("mode") == "grounded":
                claims = read_claims(claims_path.read_text(encoding="utf-8"))
                grounded_ids = {c.claim_id for c in claims if c.claim_id}
                claims_hash = provenance.get("text_sha256")
        except (OSError, UnicodeError) as e:
            raise ExtractError(
                f"主張ファイル {claims_path.name} を読めない（{type(e).__name__}）") from e
    findings = []
    if claims_hash is not None and read_top_level(path).get("text_sha256") != claims_hash:
        reason = "text_sha256 が主張ファイルと違う。lines は無効（照合していない）"
        findings = [(_name(e, i), reason) for i, e in enumerate(explanations, 1)]
        if not findings:
            findings = [("来歴記録", reason)]
    for i, explanation in enumerate(explanations, 1):
        if explanation.claim_id is None:
            findings.append((_name(explanation, i), "id を持つ YAML のブロックが読めない"))
        elif explanation.claim_id not in grounded_ids:
            findings.append((explanation.claim_id,
                             "同じ出典の主張ファイルに、grounded 方式の主張として存在しない"))
    return find_body_keys(text, first_only=True), findings, len(explanations)


def _is_research(path: Path) -> bool:
    try:
        return read_top_level(path).get("mode") == "research"
    except (OSError, UnicodeError):
        return False  # 照合の対象に残して、読めないことを報告する


def _recheck(target: Target, repo_root: Path) -> tuple[list[tuple[str, str]], int]:
    """(主張 ID と理由の所見, 主張の件数) を返す。"""
    entry = find_catalog_entry(repo_root, target.source_id)
    provenance = read_top_level(target.claims)
    if provenance.get("mode") != "grounded":
        raise ExtractError("来歴記録の mode が、grounded でも research でもない")
    claims = read_claims(target.claims.read_text(encoding="utf-8"))
    chapter_of = (read_citation_chapters(target.citations.read_text(encoding="utf-8"))
                  if target.citations.is_file() else {})
    source = find_source_file(entry)
    # citations にある主張は、すべて主張ファイルから読めることを確かめる。
    read_ids = {claim.claim_id for claim in claims}
    unread = [(claim_id, "citations にあるが、主張ファイルから読めない")
              for claim_id in chapter_of if claim_id not in read_ids]

    def invalid(what: str):
        reason = f"{what}の SHA-256 が来歴記録と違う。行範囲は無効（照合していない）"
        return [(_name(c, i), reason) for i, c in enumerate(claims, 1)] + unread, len(claims)

    # 原典ファイルが違うと分かれば、テキスト化しない。
    if sha256_file(source) != provenance.get("source_sha256"):
        return invalid("原典ファイル")
    textized = textize(source)
    if textized.metadata["text_sha256"] != provenance.get("text_sha256"):
        return invalid("全文テキスト")

    lines = textized.reading_order()
    split = split_chapters(lines, read_toc(entry.path))
    grounder = Grounder(split.chapters, lines)
    refs = {chapter.ref for chapter in split.chapters}
    findings = []
    for i, claim in enumerate(claims, 1):
        reason = _verify(claim, chapter_of.get(claim.claim_id or ""), refs, grounder)
        if reason:
            findings.append((_name(claim, i), reason))
    return findings + unread, len(claims)


def _verify(claim: RecordedClaim, ref: str | None, refs: set[str], grounder: Grounder) -> str | None:
    """照合し直して、所見があればその理由を返す。"""
    if claim.claim_id is None:
        return "id を持つ YAML のブロックが読めない"
    if ref is None:
        return "citations に行がなく、章が分からない"
    if ref not in refs:
        return f"citations の章 {ref} が、全文テキストの章にない"
    try:
        anchors = parse_anchors(claim.anchors, "anchors ")
    except ExtractError as e:
        return str(e)
    result = grounder.verify(ref, anchors)
    if result.verdict != SUPPORTED:
        return f"{result.verdict}: {result.reason}"
    assert result.lines is not None
    if claim.lines != list(result.lines):
        return f"lines が記録と違う。照合し直すと {list(result.lines)}"
    return None


def _name(claim: RecordedClaim, number: int) -> str:
    return claim.claim_id or f"{number} 番目の主張"
