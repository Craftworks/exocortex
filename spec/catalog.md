# spec/catalog — 目録層のファイルとスキーマ

目録層に置くファイルの持ち方と、frontmatter の項目を定める。層の役割と参照の向きは ARCHITECTURE.md にある。

## ファイルの持ち方

出典は1つにつき1ファイルとし、ファイル名には出典 ID を使う（例：`release-it-2e.md`）。出典の種類はディレクトリで分け、信頼度の高い順に並べる。

- `catalog/standards/`：公式の仕様と標準
- `catalog/books/`：実務家の書籍
- `catalog/community/`：コミュニティの慣行、ライブラリの設計文書
- `catalog/experience/`：作者の実務経験

種類はディレクトリが正本であり、frontmatter には持たせない。ファイルは、先頭の frontmatter と本文からなる。概要は本文に置く。

## frontmatter に入れるものの基準

次の6項目で判定する。

1. **一覧で拾いたいか**：管理画面や CLI で一覧表を作るとき、列や絞り込み条件として拾いたい項目か。運用テスト：一覧表の列名として書けるか。書けなければ本文へ
2. **短く一意に書けるか**：文字列・数値・日付・真偽値、または短いリストで表せるか。運用テスト：1行で書けて、書き方に揺れが無いか。文章になるものは本文へ
3. **状態や判定に関わるか**：採否や確認日のように、他の層の処理が依存する項目か。運用テスト：その値が変わったら、主張層や原則層の扱いが変わるか
4. **安定しているか**：頻繁に書き換わるものは本文か git 履歴へ。frontmatter は現在の属性だけを持つ。運用テスト：月1回以上書き換える見込みがあるか
5. **まとまりを壊さないか**：同じ対象の属性群は同じ場所に置く。運用テスト：その項目だけを別に置いたとき、残りの項目の意味が読み取りにくくなるか。書名・著者・ISBN・出版社・出版年は1つの版の属性群なので、割らない
6. **参照が一意に決まるか**：章・節の参照先が1つに定まるか。運用テスト：主張層が「第5章」と書いたとき、どの版の第5章かが frontmatter だけで決まるか。決まらなければ、正本の版を示す項目が足りていない

言語の網羅は基準にしない。キーは英語で統一し、言語は値の側（`lang: ja`）で持つ。対応する言語は英語と日本語だけである。

## 共通の項目

すべての出典に、次の3項目を持つ。

- `id`：出典 ID。ファイル名と一致させる。廃止しても再利用しない
- `status`：採否。`adopted`、`rejected`、`undecided` のいずれか。いつでも付け直せる
- `confirmed_on`：判定や内容を最後に確認した日

採否の理由と、却下する場合の理由区分は本文の判定節に書く。

## 書籍（`catalog/books/`）

版の情報を `editions` リストで持つ。

```yaml
---
id: release-it-2e
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 2
    title: "Release It!: Design and Deploy Production-Ready Software"
    authors: ["Michael T. Nygard"]
    publisher: Pragmatic Bookshelf
    year: 2018
    reference: true
    formats:
      - format: print
        isbn: "9781680502398"
      - format: ebook
        isbn: "9781680504552"
  - lang: ja
    edition: null
    based_on_edition: 1
    title: "Release It! 本番用ソフトウェア製品の設計とデプロイのために"
    authors: ["Michael T. Nygard"]
    publisher: オーム社
    year: 2009
    reference: false
    formats:
      - format: print
        isbn: "9784274067495"
---
```

規則は次のとおりである。

- `reference: true` はちょうど1件。章・節の参照はこの版の章番号で行う
- 翻訳は `based_on_edition` で翻訳元の版を示す。翻訳元が不明な場合は `based_on_edition: unknown` と書き、本文の書誌メモに理由を残す。推測で埋めない
- `extra_chapters` は、番号のない目次の項目のうち、抽出器が章として読むものを、目次の見出しのとおりに並べる（例：`extra_chapters: ["Conclusion", "Appendix A: Concurrency II"]`）。`reference: true` の版に、1行の一覧で書く。該当する項目がなければ、キーを書かない
- `authors` は版の中に置く。版によって著者が変わるため、出典の直下には置かない
- `publisher` は無い場合 `null` とする（著者直販など）。`formats` の各要素は `isbn` か `url` のどちらかを持つ
- `format` は `print`、`ebook`、`unknown` のいずれかとする。ISBN は分かっているが、紙と電子のどちらの形式のものかを確かめられない場合は `unknown` とする。推測で埋めない

### 出典 ID の付け方

書籍の出典 ID は、参照の正本にする版の書名から、次の規則で作る。

- 副題は落とす。書名の `:` より後ろを副題とみなす（例：`Release It!: Design and Deploy Production-Ready Software` は `release-it`）
- 書名に含まれる版の表記（`, 2nd Edition` など）は書名から外し、第2版以降なら末尾に `-<版>e` を付ける（例：`release-it-2e`）。第1版には付けない
- 冠詞は落とさない（例：`a-philosophy-of-software-design-2e`、`the-pragmatic-programmer`）
- 英字は小文字にし、単語をハイフンでつなぐ。アポストロフィは詰め（例：`The Programmer's Brain` は `the-programmers-brain`）、そのほかの記号は落とす。使う文字は ASCII の英小文字、数字、ハイフンだけである
- catalog/ のどの種類にもすでにある出典 ID と同じになるときは、作者が付け直す

書名を ASCII で書けない書籍（日本語の書籍など）の出典 ID は、作者が付ける。

版のリストは翻訳目録ではない。次の3条件のいずれかに当たる版だけを載せる。

1. 参照の正本：主張層の章・節参照が指す版（`reference: true` の1件）
2. 実際に使う版：読む、または主張の照合に使う版
3. 混同防止：章構成が正本と違い、取り違えると参照がずれる版

## 公式の仕様と標準（`catalog/standards/`）

文書単位で1ファイルとし、出典 ID は文書名そのものにする（例：`rfc9110`）。共通の3項目に、`title`、発行元（IETF、W3C、ISO、ECMA など）、`year`、`url` を持つ。置き換え関係は `obsoletes` と `obsoleted_by` で示す。

```yaml
---
id: rfc9110
status: adopted
confirmed_on: 2026-12-08
title: "HTTP Semantics"
publisher: IETF
year: 2022
url: "https://www.rfc-editor.org/rfc/rfc9110"
obsoletes: [rfc7230, rfc7231, rfc7232, rfc7233, rfc7234, rfc7235]
---
```

置き換えられた旧文書は `status: rejected` とし、本文の判定節に理由区分「置き換え済み」と書く。言語仕様のように版が出るものも、版ごとにファイルを作る（例：`ecmascript-2024`）。

標準・仕様の役割は、原則の根拠というより、参照先の固定と照合先である。主張の抽出は必要になったときに行う。

## コミュニティ（`catalog/community/`）

現役実践者のブログ、公開リポジトリ、講演、公式の技術文書を置く。共通の3項目に、`title`、`author`、`url`、`published_on`（公開日）を持つ。

```yaml
---
id: example-article
status: undecided
confirmed_on: 2026-12-08
title: "記事の題名"
author: "著者名"
url: "https://example.com/article"
published_on: 2026-01-01
---
```

アーカイブ URL は持たせない。更新で内容がずれたことは `confirmed_on` と主張層の引用箇所で検出できる。消えやすい出典で原則の根拠になっている主張がある場合は、その時点でアーカイブを取り、本文の書誌メモに足す。

## 実務経験（`catalog/experience/`）

共通の3項目に、`title`、`occurred_on`（起きた日、または時期）、`origin` を持つ。`origin` は、自分の観測なら `own`、他者の事例報告なら `reported` とする。

```yaml
---
id: example-incident
status: adopted
confirmed_on: 2026-12-08
title: "事例の題名"
occurred_on: 2015-06-01
origin: own
---
```

他者の事例は、原文への参照が要るものは community に置き、自分の言葉で事例として書き直すものは experience に置く。人物や組織を特定できない形で書く。

## 本文の構成

種類ごとに、次の節を持つ。

- books：概要、判定、書誌メモ、目次
- standards、community：概要、判定、書誌メモ。主張を取り出すときは目次も持つ
- experience：経緯、前提条件、判定

判定節には現在の判定理由だけを書き、判定が変わった履歴は git 履歴に任せる。却下する場合は、判定節に理由区分の定型行を書く（例：「理由区分：時期が早い」）。区分は「不要」「時期が早い」「誤り」「置き換え済み」のいずれかとする。

主張は本文に書かず、主張層に書く。読書の記録はリポジトリの外に持つ。

## 目次

目次は、版ごとに「目次 (lang)」の見出しで節を立て（例：`## 目次 (en)`）、見出しを入れ子のリストで書く。最初の段落に、どの版の目次か、何から写して何と照合したかを書く。

章・節参照の正本は、`reference: true` の版の目次である。ほかの版の目次は、混同防止と照合のために置く。

### 章と節の指し方

主張層、来歴記録の `unread_chapters`、抽出器は、章と節を次のように指す。

- 章：目次の項目に番号があれば、その番号で指す（例：`1. Living in Production` と `10 Define Errors Out Of Existence` は、それぞれ `1` と `10`）。番号のない項目は、見出しの文字列そのもので指す（例：`Preface`）。番号の後ろの区切り（`1. Living in Production` の `.` や `1: Introduction` の `:`）は、番号に含めない
- 部：章のまとまり（例：`Part I — Create Stability`）は章として扱わず、章の指し方にも含めない
- 節：章の直下の項目を、見出しの文字列そのもので指す（例：`Timeouts`）

番号も見出しも、目次に書いたとおりに写し、言い換えない。

### 抽出器が章として読む項目

抽出器は、番号のある章と、`extra_chapters` に書いた番号のない項目を読む。それ以外の番号のない項目は、章の範囲の区切りにするだけで、`unread_chapters` にも書かない。部と節は `extra_chapters` に書けない。

`extra_chapters` に書くのは、番号付きの章にない判断を含む項目である。たとえば、独自の内容を持つ付録や結びの章は書く。前書き、索引、参考文献や、本文の内容を再掲するまとめは書かない。書くかどうかは、出典を採用するときに作者が決める。
