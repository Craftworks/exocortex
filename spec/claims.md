# spec/claims — 主張ファイルの形式

主張層のうち、公開しない claims に置く主張ファイルの持ち方と、frontmatter と本文の形式を定める。層の役割と参照の向きは ARCHITECTURE.md、公開する citations の形式は spec/citations.md、主張ファイルを作る抽出器の契約は spec/extractor-grounded.md にある。

## ファイルの持ち方

出典は1つにつき1ファイルとし、ファイル名には出典 ID を使う（例：`claims/books/release-it-2e.md`）。ディレクトリの分け方は目録層と同じで、同じ出典は catalog、citations、claims で同じファイル名になる。

claims/ は .gitignore で除外し、リポジトリに入れない。

ファイルは、先頭の frontmatter と本文からなる。frontmatter は来歴記録であり、本文には主張を書く。来歴記録を別のファイルにはしない。

1つの主張ファイルは、1つの方式だけで作る。research 方式の主張と grounded 方式の主張を、同じファイルに混ぜない。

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
text_sha256: 9b41d0...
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
- `inputs`：抽出に渡した入力ファイルの一覧。入力が1つでも一覧の形で書く。パスの前に起点を書く。`corpus:` は corpus（環境変数 `EXOCORTEX_CORPUS`）から、`tmp:` は一時的な場所（環境変数 `EXOCORTEX_TMP`）から、`repo:` はリポジトリのルートからの相対パスである
- `framework_commit`：主張を作ったときの、Exocortex のリポジトリのコミット。抽出器のコードやプロンプトを直したときに、どの主張ファイルを作り直すかを、この値で決める
- `models`：工程ごとに、使ったモデルの ID。使わなかった工程のキーは書かない。工程の分け方は spec/extractor-grounded.md の「トークン節約の仕組み」に合わせる
  - `candidates`：章ごとの候補抽出
  - `second_pass`：候補が少ない節で、拾い漏れを探す2周目
  - `overview`：目次と章のダイジェストに対する全体分析。全体分析はまだ実装していない
  - `conflicts`：他書との対立の検出
  - `actionability`：実行可能性の判定
  - `usefulness`：タスクへの有用性の判定
  - `routine`：用語集の整形など、定型的な工程
  - `research`：research 方式の工程
  - `escalation`：確信度の低い候補と、他書と対立する候補を、工程によらず回した先のモデル

### grounded 方式の項目

grounded 方式では、共通の項目に加えて次の3項目を持つ。

- `source_sha256`：原典ファイルの SHA-256。同じ版でも、電子書籍の配信し直しや形式の差し替えで原典ファイルが替わることがあるので、接地記録がどの原典ファイルに対するものかを、この値で確かめる
- `text_sha256`：原典の全文テキストの SHA-256。接地記録の行範囲は、この全文テキストの行を指す。テキスト化のコードが変わると、同じ原典ファイルからでも行がずれることがあるので、照合し直すときに作り直した全文テキストのハッシュがこの値と違えば、行範囲は無効とみなす
- `unread_chapters`：読めなかった章の一覧。予算切れ、テキスト化の失敗、モデルの出力が出力の形に合わないことで読めなかった章を、spec/catalog.md の「章と節の指し方」で書く。すべて読めたときは空の一覧（`[]`）にする

grounded 方式では、`inputs` に research 方式の成果物が含まれていないことを確かめる。

## 本文（主張）

主張は1つにつき1つの見出しとし、見出しの直後に YAML のブロックで主張の属性を書き、その後に主張の文を自分の言葉で書く。

### grounded 方式の主張

````markdown
## タイムアウトを置く

```yaml
id: release-it-2e#timeouts
status: adopted
anchors: ["Timeouts", "Circuit Breaker"]
lines: [4210, 4236]
```

自分で制御できない相手を呼ぶときは、待ち時間の上限を置く。上限がないと、
相手の障害が呼び出し側のスレッドや接続を抱え込み、障害が伝わる。
````

- `id`：主張 ID。いったん主張ファイルに入った grounded 方式の主張 ID は、変えず、再利用しない
- `status`：採否。`adopted` か `rejected` のどちらか。主張ファイルに入った時点で `adopted` になり、`rejected` にするかどうかは作者が決める。`rejected` にした主張もファイルから消さない
- `anchors`：接地記録のうち、照合に使う句。候補を作るモデルが書く。原典の全文テキストにそのまま現れる、固有名詞・用語・数を含む短い句とする。1つ40文字以内（英語は8語以内）、1主張あたり1つ以上3つまでとする。モデルの出力が上限を超えていれば、抽出器が上限に収める（spec/extractor-grounded.md）。記録が上限を超えていたらエラーにする
- `lines`：接地記録のうち、照合で句が見つかった全文テキストの行範囲（両端を含む、1から数える）。モデルは書かず、照合のコードが書く

章・節参照は citations にだけ書き、主張ファイルには写さない。照合のときは、citations から章を引き、テキスト化が出す章の行範囲と突き合わせる。

### research 方式の主張

research 方式の主張は、citations に載せない（spec/citations.md）。そのため、目次から付けた章・節参照は、主張ファイルの YAML のブロックに `chapter` と `section` として書く。`anchors` と `lines` は持たない。

```yaml
id: release-it-2e#timeouts
status: adopted
chapter: "5"
section: "Timeouts"
```

`chapter` と `section` の書き方は、spec/catalog.md の「章と節の指し方」に従う。research 方式の主張には、次の扱いを認める。

- 1つの主張が複数の章にまたがるときは、`chapter` を一覧で書く（例：`chapter: ["7", "8"]`）
- 章を確かめられないとき、目次の部（Part）しか分からないときは、`chapter: 未確認` と書く
- `section` は、現時点では省略してよい
- 来歴の分からない項目は `unknown` と書く（例：`models` の `research: unknown`）。推測で埋めない

## 原典の本文を書かない

来歴記録と接地記録には原典の本文を含めない。`anchors` は照合のための短い句であり、本文としては扱わないが、上記の長さと数の上限を守る。frontmatter と主張の YAML のブロックに本文系のキー（`text`、`content`、`excerpt`、`full_text`、`snippet`、`quote` など）が入っていたら、エラーにする。

## research 方式の主張の無効化

research 方式は、原典を読まずにモデルの知識と Web 検索で主張を作り、モデルが知らない範囲は推論で埋める。grounded 方式の主張ファイルができるまでのつなぎであり、同じ出典の grounded 方式の主張ファイルが claims/ に入った時点で、その出典の research 方式の主張はすべて無効になる。

- 無効化はファイルの単位で一律に行う。主張ごとに作者が判定するという規則の例外である
- research 方式の主張ファイルは、消さずに `var/archive/claims/research/<種類>/<出典ID>.md` へ丸ごと移す（例：`var/archive/claims/research/books/release-it-2e.md`）。主張ファイルは git に入らないので、退避したファイルが唯一の記録になる。`var/` は .gitignore で除外する
- 退避したファイルの主張の `status` は書き換えない。退避先にあることが、無効であることを示す
- research 方式の主張 ID は仮の ID である。grounded 方式の主張に、同じ主張 ID を使い直してよい
- 「`rejected` の主張もファイルから消さない」規則は、grounded 方式の主張にだけ適用する

突き合わせの手順は、spec/extractor-grounded.md の「突き合わせと取り込み」にある。
