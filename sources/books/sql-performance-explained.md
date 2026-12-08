---
id: sql-performance-explained
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: null
    title: "SQL Performance Explained: Everything Developers Need to Know about SQL Performance"
    authors: ["Markus Winand"]
    publisher: null
    year: 2012
    reference: true
    formats:
      - format: print
        isbn: "9783950307825"
  - lang: ja
    edition: null
    based_on_edition: unknown
    title: "SQLパフォーマンス詳解：開発者のためのSQLパフォーマンスのすべて 日本語版"
    authors: ["Markus Winand"]
    publisher: null
    year: 2018
    reference: false
    formats:
      - format: print
        isbn: "9783950307849"
---

# SQL Performance Explained

## 概要

インデックスとクエリ性能の原理（B-tree、実行計画、結合）を説く本。

## 判定

インデックスとクエリ性能の原理を説く実務の原理書として採用した（2026-11-19 判定）。

## 書誌メモ

著者自己出版のため publisher は null とした。英語版の版表示は未確認のため、翻訳元は unknown とした。
電子版ISBN 9783950307801 は2011年の Volume 1 E-book版の記録で、現在の完全版PDFにも同じISBNかは未確認のため formats には入れていない。
日本語版の出版年はNDL書誌の2018年とした。訳者は2015年にPDF版・印刷版の販売開始を発表しており、2015年時点の印刷版にも同じISBNかは未確認。
Open Library 紙版 OL28154826M、Work OL20799019W。LCCN・OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://SQL-Performance-Explained.com/
目次の出典: https://www.scribd.com/document/359709554/SQL-Performance-Explained-pdf
目次の出典: https://biblioteca.ips.edu.pe/assets/uploads/libro_6ac9292f91ed4.pdf
目次の出典: https://ebookultra.com/download/sql-performance-explained-markus-winand/

## 目次 (en)

英語版（2012年版、ISBN 978-3-9503078-2-5）の印刷目次。出典は2012年版印刷目次（Contents, pp. iii–v）の再現で、公式サイト現行目次等で構成と階層を照合した。

- Preface
- 1. Anatomy of an Index
  - The Index Leaf Nodes
  - The Search Tree (B-Tree)（探索木
  - Slow Indexes, Part I
- 2. The Where Clause
  - The Equality Operator
    - Primary Keys
    - Concatenated Indexes
    - Slow Indexes, Part II
  - Functions
    - Case-Insensitive Search Using UPPER or LOWER
    - User-Defined Functions
    - Over-Indexing（インデックスの付けすぎ
  - Parameterized Queries
  - Searching for Ranges
    - Greater, Less and BETWEEN
    - Indexing LIKE Filters
    - Index Merge（インデックスマージ
  - Partial Indexes
  - NULL in the Oracle Database
    - Indexing NULL
    - NOT NULL Constraints
    - Emulating Partial Indexes
  - Obfuscated Conditions（難読化された条件
    - Date Types
    - Numeric Strings
    - Combining Columns
    - Smart Logic（スマートなロジック
    - Math
- 3. Performance and Scalability
  - Performance Impacts of Data Volume
  - Performance Impacts of System Load
  - Response Time and Throughput
- 4. The Join Operation
  - Nested Loops
  - Hash Join
  - Sort Merge
- 5. Clustering Data
  - Index Filter Predicates Used Intentionally
  - Index-Only Scan（インデックスのみのスキャン
  - Index-Organized Tables（インデックス構成表
- 6. Sorting and Grouping
  - Indexing Order By
  - Indexing ASC, DESC and NULLS FIRST/LAST
  - Indexing Group By
- 7. Partial Results
  - Querying Top-N Rows（上位N行の取得
  - Paging Through Results
  - Using Window Functions for Pagination
- 8. Modifying Data
  - Insert
  - Delete
  - Update
- A. Execution Plans
  - Oracle Database
  - PostgreSQL
  - SQL Server
  - MySQL
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 序文
- 第1章：インデックスの内部構造
  - インデックスのリーフノード
  - B-Tree）
  - 遅いインデックス、第I部
- 第2章：WHERE句
  - 等号演算子
    - 主キー
    - 複合インデックス
    - 遅いインデックス、第II部
  - 関数
    - UPPERまたはLOWERを使った大文字・小文字を区別しない検索
    - ユーザー定義関数
    - Over-Indexing）
  - パラメータ化クエリ
  - 範囲検索
    - 大なり・小なりとBETWEEN
    - LIKEフィルタへのインデックス適用
    - Index Merge）
  - 部分インデックス
  - Oracle DatabaseにおけるNULL
    - NULLへのインデックス適用
    - NOT NULL制約
    - 部分インデックスのエミュレーション
  - Obfuscated Conditions）
    - 日付型
    - 数値文字列
    - 列の結合
    - Smart Logic）
    - 数式
- 第3章：性能とスケーラビリティ
  - データ量が性能に与える影響
  - システム負荷が性能に与える影響
  - 応答時間とスループット
- 第4章：結合操作
  - ネステッドループ
  - ハッシュ結合
  - ソートマージ
- 第5章：データのクラスタリング
  - 意図的に使うインデックスのフィルタ述語
  - Index-Only Scan）
  - Index-Organized Tables）
- 第6章：ソートとグループ化
  - ORDER BYへのインデックス適用
  - ASC、DESCおよびNULLS FIRST/LASTへのインデックス適用
  - GROUP BYへのインデックス適用
- 第7章：部分的な結果
  - Top-N）
  - 結果のページング
  - ページ分割へのウィンドウ関数の利用
- 第8章：データの変更
  - 挿入
  - 削除
  - 更新
- 付録A：実行計画
  - Oracle Database
  - PostgreSQL
  - SQL Server
  - MySQL
- 索引

### 注記

注記: 目次に部の見出しは無い。公式サイト現行の Table of Contents は見出し文言が複数箇所で2012年版と異なる（章題・節題の言い換え、付録 A の第9章扱い等）ため、本目次は2012年版印刷目次の文言で並べ、現行公式目次と混同しないこと。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### 序文

インデックス設計は運用や DBA の後仕事ではなく、クエリを書く開発者の設計作業である。性能問題の大半はインデックスの問題として捉えられる。

### 第1章：インデックスの内部構造

インデックスはソート済み二重連結リストのリーフと探索ツリーからなる。遅さはツリー探索ではなく、走査するリーフ範囲とテーブルアクセスから来る。

### 第2章：WHERE句

複合インデックスは等号条件の列を先に、範囲条件の列を後に置く。関数適用や難読化された条件はインデックス探索を使えなくするため、書き方を直す。

### 第3章：性能とスケーラビリティ

インデックスの効きはデータ量と負荷で反転する。応答時間とスループットを分けて見て、想定データ量と本番相当の負荷で測って性能を判断すべきである。

### 第4章：結合操作

結合は方式ごとに効く設計が違う。Nested Loop は結合列のインデックス、Hash Join は別の索引付け、Sort-Merge は両側のソート済み集合を要する。

### 第5章：データのクラスタリング

範囲が絞れても行が散らばれば I/O は減らない。フィルタ述語の意図的な利用、Index-Only Scan などでテーブルアクセス自体を減らす。

### 第6章：ソートとグループ化

ORDER BY と GROUP BY はインデックスの並びで賄い、ソートを省略して先頭行から返せるパイプライニングを狙う。これがインデックスの三つ目の力である。

### 第7章：部分的な結果

Top-N とページングは並びを利用して先頭から返す。深い OFFSET は捨てる行数に比例して悪化するため、前ページの最終キーから続ける seek 方式がよい。

### 第8章：データの変更

インデックスは INSERT、UPDATE、DELETE を遅くし容量も使う。過剰なインデックスは逆効果であり、必要なものだけを設計して持つことが求められる。

### 付録A：実行計画

実行計画は述語の種類で読む。アクセス述語は範囲を絞るが、フィルタ述語は絞らない。インデックスが使われていることと範囲が絞れていることは別である。

### 索引

（未確認）
