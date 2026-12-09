---
id: database-internals
status: rejected
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Database Internals: A Deep Dive into How Distributed Data Systems Work"
    authors: ["Alex Petrov"]
    publisher: "O'Reilly Media"
    year: 2019
    reference: true
    formats:
      - format: print
        isbn: "9781492040347"
      - format: ebook
        isbn: "9781492040330"
  - lang: ja
    edition: null
    based_on_edition: unknown
    title: "詳説データベース ―ストレージエンジンと分散データシステムの仕組み"
    authors: ["Alex Petrov"]
    publisher: "オライリー・ジャパン"
    year: 2021
    reference: false
    formats:
      - format: print
        isbn: "9784873119540"
---

# Database Internals

## 概要

概要は未記入。

## 判定

辞書寄りの実装知識で、判断基準の元にならないため外した（2026-11-19 判定）。
理由区分：不要

## 書誌メモ

電子版はO'Reilly公式ライブラリページのURLに使われているISBNとした。電子版ISBNが複数あり形式対応は未確認：9781492040309。
日本語版に「第1版の翻訳」という版表示があるかは未確認のため、翻訳元は unknown とした。
Open Library 版 OL28933309M、Work OL21360140W。OCLC 1103591515は eBook レコードのもので紙版レコードかは未確認。LCCNは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.oreilly.com/library/view/database-internals/9781492040330/
目次の出典: https://www.oreilly.com/library/view/database-internals/9781492040330/ch14.html
目次の出典: http://biblioteca.izt.uam.mx/vufind/Record/OR_on1121200582/TOC

## 目次 (en)

参照の正本である英語版（2019年、O'Reilly）の部・章見出し。節見出しまでを網羅する公式目次を公開ページ上で確認できなかったため、章止まりである。出典は O'Reilly の公式ページと章プレビュー、部・章構成の照合に使った図書館目録の目次。

- Preface
- Part I. Storage Engines
  - 1. Introduction and Overview
  - 2. B-Tree Basics
  - 3. File Formats
  - 4. Implementing B-Trees
  - 5. Transaction Processing and Recovery
  - 6. B-Tree Variants
  - 7. Log-Structured Storage
  - Part I Conclusion
- Part II. Distributed Systems
  - 8. Introduction and Overview
  - 9. Failure Detection
  - 10. Leader Election
  - 11. Replication and Consistency
  - 12. Anti-Entropy and Dissemination
  - 13. Distributed Transactions
  - 14. Consensus
  - Part II Conclusion
- A. Bibliography
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 序文
- 第I部：ストレージエンジン
  - 第1章：はじめにと概要
  - 第2章：B-Tree の基礎
  - 第3章：ファイルフォーマット
  - 第4章：B-Tree の実装
  - 第5章：トランザクション処理と回復
  - 第6章：B-Tree の変種
  - 第7章：ログ構造ストレージ
  - 第I部の結論
- 第II部：分散システム
  - 第8章：はじめにと概要
  - 第9章：障害検知
  - 第10章：リーダー選出
  - 第11章：レプリケーションと一貫性
  - 第12章：アンチエントロピーと伝播
  - 第13章：分散トランザクション
  - 第14章：コンセンサス
  - 第II部の結論
- 付録A：参考文献
- 索引

### 注記

注記: 節は未取得。O'Reilly 公式ページでは書誌と章プレビューは確認できたが、節見出しを載せている非公式な転載は出典として採用せず、章止まりとした。Chapter 14 の表記は O'Reilly 章プレビューで確認した。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### 序文

（未確認）

### 第I部：ストレージエンジン

（未確認）

### 第II部：分散システム

（未確認）

### 付録A：参考文献

（未確認）

### 索引

（未確認）
