# spec/citations — citations のファイルの形式

主張層のうち、公開する citations のファイルの持ち方と形式を定める。層の役割と参照の向きは ARCHITECTURE.md、公開範囲は spec/publication.md、非公開の主張ファイルの形式は spec/claims.md にある。

## ファイルの持ち方

出典は1つにつき1ファイルとし、ファイル名には出典 ID を使う（例：`citations/books/release-it-2e.md`）。ディレクトリの分け方は目録層と同じである。

citations には、grounded 方式で作り、原典と照合済みの主張だけを載せる。research 方式の主張 ID は仮の ID なので、載せない。

citations のファイルは、抽出器が作業場所に作り、突き合わせを経て citations/ に入る（spec/extractor-grounded.md の「突き合わせと取り込み」）。

## 形式

ファイルは、先頭の frontmatter と、主張ごとに1行の表からなる。

```markdown
---
id: release-it-2e
---

# release-it-2e

| 主張 ID | 章 | 節 |
|---|---|---|
| release-it-2e#timeouts | 5 | Timeouts |
| release-it-2e#steady-state | 5 | 未確認 |
```

- `id`：出典 ID。ファイル名と一致させる
- 主張 ID：`<出典ID>#<スラッグ>`。スラッグは短い名前にとどめ、主張の要約にしない
- 章：照合で句が見つかった行を含む章。照合のコードが付ける。書き方は spec/catalog.md の「章と節の指し方」に従う
- 節：句が見つかった行が、目次と一致した節の見出しの下にあるときだけ、その節を書く。目次に節がある章で一致が取れないときは「未確認」と書き、目次の見出しから推定で付けない。目次に節がない章では「—」と書く

主張の文、原典の本文、`anchors` と `lines` は書かない。

## 公開前の検査

公開前の確認（spec/publication.md）で、次を機械的に検査する。

- 表の列が「主張 ID」「章」「節」の3つだけであること
- すべての主張 ID が、同じ出典の主張ファイルに grounded 方式の主張として存在すること（主張ファイルがある環境だけで検査する）
- 章と節が、目録の目次に実在すること
