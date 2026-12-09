---
id: tidy-first
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Tidy First?: A Personal Exercise in Empirical Software Design"
    authors: ["Kent Beck"]
    publisher: "O'Reilly Media"
    year: 2023
    reference: true
    formats:
      - format: print
        isbn: "9781098151249"
      - format: ebook
        isbn: "9781098151201"
  - lang: ja
    edition: null
    based_on_edition: 1
    title: "Tidy First? ―個人で実践する経験主義的ソフトウェア設計"
    authors: ["Kent Beck"]
    publisher: "オライリー・ジャパン"
    year: 2024
    reference: false
    formats:
      - format: print
        isbn: "9784814400911"
---

# Tidy First? 個人で実践する経験主義的ソフトウェア設計

## 概要

既存コードを変更するプログラマが、機能変更とコード整理の順序やタイミングを判断し、 結合性、凝集性、変更コストなどを考慮しながら小さな設計改善を進める方法を学ぶ本。

## 判定

構造変更と振る舞い変更を分け、変更コストで整理の投資判断をする本として採用した（2026-11-19 判定）。

## 書誌メモ

英語版は2023年発売、©2024のため書誌によっては2024年表記もある。電子版はEPUBのISBNとした。電子版ISBNが複数あり形式対応は未確認：9781098151218、9781098151232。
Open Library Work OL35973549W、Edition OL50637763M。LCCN・OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.oreilly.com/library/view/tidy-first/9781098151232/preface01.html
目次の出典: https://www.oreilly.com/library/view/tidy-first/9781098151232/app01.html
目次の出典: https://www.oreilly.com/library/view/tidy-first/9781098151232/ix01.html
目次の出典: https://www.workingsoftware.dev/summary-of-tidy-first-book

## 目次 (en)

英語版（O'Reilly、2023年）の目次。出典は O'Reilly 公式ページ（Preface、Appendix、Index）と目次全文の転記。公式目次に章配下の節見出しが載っていないため、部・章まで（章止まり）である。

- Foreword
- Preface
- Introduction
- Part I. Tidyings
  - 1. Guard Clauses
  - 2. Dead Code
  - 3. Normalize Symmetries
  - 4. New Interface, Old Implementation
  - 5. Reading Order
  - 6. Cohesion Order
  - 7. Move Declaration and Initialization Together
  - 8. Explaining Variables
  - 9. Explaining Constants
  - 10. Explicit Parameters
  - 11. Chunk Statements
  - 12. Extract Helper
  - 13. One Pile
  - 14. Explaining Comments
  - 15. Delete Redundant Comments
- Part II. Managing
  - 16. Separate Tidying
  - 17. Chaining
  - 18. Batch Sizes
  - 19. Rhythm
  - 20. Getting Untangled
  - 21. First, After, Later, Never
- Part III. Theory
  - 22. Beneficially Relating Elements
  - 23. Structure and Behavior
  - 24. Economics: Time Value and Optionality
  - 25. A Dollar Today > A Dollar Tomorrow
  - 26. Options
  - 27. Options Versus Cash Flows
  - 28. Reversible Structure Changes
  - 29. Coupling
  - 30. Constantine's Equivalence
  - 31. Coupling Versus Decoupling
  - 32. Cohesion
  - 33. Conclusion
- Appendix. Annotated Reading List and References
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 序文
- 前書き
- はじめに
- 第I部：整理
  - 第1章：ガード節
  - 第2章：デッドコード
  - 第3章：対称性の正規化
  - 第4章：新しいインターフェース、古い実装
  - 第5章：読み順
  - 第6章：凝集性の順序
  - 第7章：宣言と初期化を一緒に移動する
  - 第8章：説明変数
  - 第9章：説明定数
  - 第10章：明示的な引数
  - 第11章：文のチャンク化
  - 第12章：ヘルパーの抽出
  - 第13章：一つの山
  - 第14章：説明コメント
  - 第15章：冗長なコメントを削除する
- 第II部：管理
  - 第16章：整理を分ける
  - 第17章：連鎖させる
  - 第18章：バッチサイズ
  - 第19章：リズム
  - 第20章：もつれをほどく
  - 第21章：先に、後で、後回し、やらない
- 第III部：理論
  - 第22章：要素を有益に関係づける
  - 第23章：構造と振る舞い
  - 第24章：経済学：時間価値とオプション性
  - 第25章：今日の1ドル > 明日の1ドル
  - 第26章：オプション
  - 第27章：オプション対キャッシュフロー
  - 第28章：可逆的な構造変更
  - 第29章：結合性
  - 第30章：Constantine の等価性
  - 第31章：結合対分離
  - 第32章：凝集性
  - 第33章：結論
- 付録：注釈付き読書リストと参考文献
- 索引

### 注記

注記: Preface 内には "What Is Tidy First?" 等の小見出しが存在するが、章配下の節が目次で確認できないため、部分的に節を混ぜず章止まりに統一した。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### 序文

（未確認）

### 前書き

（未確認）

### はじめに

（未確認）

### 第I部：整理

振る舞いを変えずに読みやすさと変更しやすさを上げる小さな構造変更を15種列挙する。ガード節、デッドコード削除、説明変数、ヘルパー抽出などである。

### 第II部：管理

整頓を振る舞い変更と分けて小さく連鎖させ、バッチサイズとリズムで量を管理する。先に整頓するかは First、After、Later、Never の4択で判断する。

### 第III部：理論

ソフトウェアの価値は今日の振る舞いと明日の変更を可能にする構造のオプションから生じる。結合と凝集、時間価値とオプションの経済学で整頓を判断する。

### 付録：注釈付き読書リストと参考文献

（未確認）

### 索引

（未確認）
