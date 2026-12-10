# spec/claims — 主張ファイルの形式

主張層のうち、公開しない claims に置く主張ファイルの持ち方と、frontmatter の項目を定める。層の役割と参照の向きは ARCHITECTURE.md、主張ファイルを作る抽出器の契約は spec/extractor-grounded.md にある。

## ファイルの持ち方

出典は1つにつき1ファイルとし、ファイル名には出典 ID を使う（例：`claims/books/release-it-2e.md`）。ディレクトリの分け方は目録層と同じで、同じ出典は catalog、citations、claims で同じファイル名になる。

claims/ は .gitignore で除外し、リポジトリに入れない。

ファイルは、先頭の frontmatter と本文からなる。frontmatter は来歴記録であり、本文には主張を書く。来歴記録を別のファイルにはしない。

## 来歴記録（frontmatter）

来歴記録は、その主張ファイルを、どの出典から、どの方式で、何を入力にして作ったかを記録する。

```yaml
---
id: a-philosophy-of-software-design-2e
mode: grounded
inputs:
  - corpus:books/a-philosophy-of-software-design-2e.epub
  - repo:catalog/books/a-philosophy-of-software-design-2e.md
framework_commit: 8e9a618
source_sha256: 3f2a9c...
unread_chapters: []
models:
  candidates: claude-sonnet-5-5
  actionability: claude-sonnet-5-5
  usefulness: claude-opus-5-5
  escalation: claude-opus-5-5
---
```

### 共通の項目

どちらの方式でも、次の5項目を持つ。

- `id`：出典 ID。ファイル名と一致させる
- `mode`：主張を作った抽出器の方式。`research` か `grounded` のどちらか。原典と照合済みかどうかは、この値で分かる
- `inputs`：抽出に渡した入力ファイルの一覧。入力が1つでも一覧の形で書く。パスの前に起点を書く。`corpus:` は corpus（環境変数 `EXOCORTEX_CORPUS`）から、`repo:` はリポジトリのルートからの相対パスである
- `framework_commit`：主張を作ったときの、Exocortex のリポジトリのコミット。抽出器のコードやプロンプトを直したときに、どの主張ファイルを作り直すかを、この値で決める
- `models`：工程ごとに、使ったモデルの ID。使わなかった工程のキーは書かない。工程の分け方は spec/extractor-grounded.md の「トークン節約の仕組み」に合わせる
  - `candidates`：章ごとの候補抽出。章のダイジェストも同じ読みで出す
  - `second_pass`：候補が少ない節で、拾い漏れを探す2周目
  - `overview`：目次とダイジェストに対する全体分析
  - `conflicts`：他書との対立の検出
  - `actionability`：実行可能性の判定
  - `usefulness`：タスクへの有用性の判定
  - `routine`：用語集の整形など、定型的な工程
  - `research`：research 方式の工程
  - `escalation`：確信度の低い候補と、他書と対立する候補を、工程によらず回した先のモデル

### grounded 方式の項目

grounded 方式では、共通の項目に加えて次の2項目を持つ。

- `source_sha256`：原典ファイルの SHA-256。接地記録の行範囲は、このファイルから作った原典の全文テキストの行を指す。同じ版でも、電子書籍の配信し直しや形式の差し替えで原典ファイルが替わることがあるので、行範囲がどのファイルに対するものかを、この値で確かめる
- `unread_chapters`：読めなかった章の一覧。予算切れやテキスト化の失敗で読めなかった章を、目録の目次の章番号で書く。すべて読めたときは空の一覧（`[]`）にする

grounded 方式では、`inputs` に research 方式の成果物が含まれていないことを確かめる。

### 原典の本文を書かない

来歴記録には原典の本文を含めない。本文系のキー（`text`、`content`、`excerpt` など）が入っていたら、エラーにする。
