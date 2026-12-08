---
id: refactoring-2e
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 2
    title: "Refactoring: Improving the Design of Existing Code"
    authors: ["Martin Fowler"]
    publisher: "Addison-Wesley Professional"
    year: 2018
    reference: true
    formats:
      - format: print
        isbn: "9780134757599"
      - format: ebook
        isbn: "9780134757698"
  - lang: ja
    edition: 2
    based_on_edition: 2
    title: "リファクタリング 既存のコードを安全に改善する（第2版）"
    authors: ["Martin Fowler"]
    publisher: "オーム社"
    year: 2019
    reference: false
    formats:
      - format: print
        isbn: "9784274224546"
---

# Refactoring: Improving the Design of Existing Code (2nd Edition)

## 概要

既存ソフトウェアの振る舞いを変えずに内部構造を改善したい開発者が、 コードの問題点を発見し、テストで安全性を確保しながら段階的に設計を改善する方法を学ぶ本。

## 判定

辞書扱いの枠は廃止し、出典として採用した（2026-12-08）。大きい原則はスキルに落とさず、MCP や RAG 等で引く形を想定する。

## 書誌メモ

英語版は2018年発売、©2019のため図書館書誌では2019年刊と記すものもある。電子版はInformITの eBook ISBNとした。電子版ISBNが複数あり形式対応は未確認：9780134757704（VitalSource eTextbook）。Web Edition のISBN 9780135425664 は電子書籍ではないため入れていない。
日本語版の電子版ISBNは未確認。
LCCN 2018950015、Open Library OL26629721M、Work OL18146365W。OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.informit.com/store/refactoring-improving-the-design-of-existing-code-9780134757698

## 目次 (en)

参照の正本である英語版第2版（2018年）の章・節見出し。出典は出版社 InformIT の公式目次。

- Foreword to the First Edition
- Preface
- Chapter 1: Refactoring: A First Example
  - The Starting Point
  - Comments on the Starting Program
  - The First Step in Refactoring
  - Decomposing the statement Function
  - Status: Lots of Nested Functions
  - Splitting the Phases of Calculation and Formatting
  - Status: Separated into Two Files (and Phases)（現状：2つのファイル
  - Reorganizing the Calculations by Type
  - Status: Creating the Data with the Polymorphic Calculator
  - Final Thoughts
- Chapter 2: Principles in Refactoring
  - Defining Refactoring
  - The Two Hats
  - Why Should We Refactor?
  - When Should We Refactor?
  - Problems with Refactoring
  - Refactoring, Architecture, and Yagni
  - Refactoring and the Wider Software Development Process
  - Refactoring and Performance
  - Where Did Refactoring Come From?
  - Automated Refactorings
  - Going Further
- Chapter 3: Bad Smells in Code
  - Mysterious Name
  - Duplicated Code
  - Long Function
  - Long Parameter List
  - Global Data
  - Mutable Data
  - Divergent Change
  - Shotgun Surgery
  - Feature Envy
  - Data Clumps
  - Primitive Obsession
  - Repeated Switches
  - Loops
  - Lazy Element
  - Speculative Generality
  - Temporary Field
  - Message Chains
  - Middle Man
  - Insider Trading
  - Large Class
  - Alternative Classes with Different Interfaces
  - Data Class
  - Refused Bequest
  - Comments
- Chapter 4: Building Tests
  - The Value of Self-Testing Code
  - Sample Code to Test
  - A First Test
  - Add Another Test
  - Modifying the Fixture
  - Probing the Boundaries
  - Much More Than This
- Chapter 5: Introducing the Catalog
  - Format of the Refactorings
  - The Choice of Refactorings
- Chapter 6: A First Set of Refactorings
  - Extract Function
  - Inline Function
  - Extract Variable
  - Inline Variable
  - Change Function Declaration
  - Encapsulate Variable
  - Rename Variable
  - Introduce Parameter Object
  - Combine Functions into Class
  - Combine Functions into Transform
  - Split Phase
- Chapter 7: Encapsulation
  - Encapsulate Record
  - Encapsulate Collection
  - Replace Primitive with Object
  - Replace Temp with Query
  - Extract Class
  - Inline Class
  - Hide Delegate
  - Remove Middle Man
  - Substitute Algorithm
- Chapter 8: Moving Features
  - Move Function
  - Move Field
  - Move Statements into Function
  - Move Statements to Callers
  - Replace Inline Code with Function Call
  - Slide Statements
  - Split Loop
  - Replace Loop with Pipeline
  - Remove Dead Code
- Chapter 9: Organizing Data
  - Split Variable
  - Rename Field
  - Replace Derived Variable with Query
  - Change Reference to Value
  - Change Value to Reference
- Chapter 10: Simplifying Conditional Logic
  - Decompose Conditional
  - Consolidate Conditional Expression
  - Replace Nested Conditional with Guard Clauses
  - Replace Conditional with Polymorphism
  - Introduce Special Case
  - Introduce Assertion
- Chapter 11: Refactoring APIs
  - Separate Query from Modifier
  - Parameterize Function
  - Remove Flag Argument
  - Preserve Whole Object
  - Replace Parameter with Query
  - Replace Query with Parameter
  - Remove Setting Method
  - Replace Constructor with Factory Function
  - Replace Function with Command
  - Replace Command with Function
- Chapter 12: Dealing with Inheritance
  - Pull Up Method
  - Pull Up Field
  - Pull Up Constructor Body
  - Push Down Method
  - Push Down Field
  - Replace Type Code with Subclasses
  - Remove Subclass
  - Extract Superclass
  - Collapse Hierarchy
  - Replace Subclass with Delegate
  - Replace Superclass with Delegate
- Bibliography
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 初版への序文
- まえがき
- 第1章：リファクタリング：最初の例
  - 出発点
  - 開始時点のプログラムへのコメント
  - リファクタリングの第一歩
  - statement 関数の分解
  - 現状：多数のネストした関数
  - 計算とフォーマットのフェーズの分離
  - とフェーズ）への分離
  - 型による計算の再構成
  - 現状：ポリモーフィックな Calculator によるデータの作成
  - 最後に
- 第2章：リファクタリングの原則
  - リファクタリングの定義
  - 2つの帽子
  - なぜリファクタリングすべきか
  - いつリファクタリングすべきか
  - リファクタリングの問題点
  - リファクタリング、アーキテクチャ、YAGNI
  - リファクタリングとより広いソフトウェア開発プロセス
  - リファクタリングとパフォーマンス
  - リファクタリングはどこから来たのか
  - 自動化されたリファクタリング
  - さらに学ぶために
- 第3章：コードの不吉な臭い
  - 不可解な名前
  - 重複したコード
  - 長すぎる関数
  - 長すぎるパラメータリスト
  - グローバルデータ
  - ミュータブルなデータ
  - 変更の偏り
  - ショットガン手術
  - 特性の横恋慕
  - データの群れ
  - 基本データ型への執着
  - 繰り返される switch 文
  - ループ
  - 怠け者の要素
  - 投機的な一般化
  - 一時的なフィールド
  - メッセージの連鎖
  - 仲介人
  - 内部者取引
  - 大きすぎるクラス
  - インターフェイスの異なる代替クラス群
  - データクラス
  - 相続拒否
  - コメント
- 第4章：テストの構築
  - 自己テストコードの価値
  - テスト対象のサンプルコード
  - 最初のテスト
  - もう1つテストを追加する
  - フィクスチャの変更
  - 境界の探査
  - これだけではない
- 第5章：カタログの紹介
  - リファクタリングの形式
  - リファクタリングの選択
- 第6章：最初のリファクタリング集
  - 関数の抽出
  - 関数のインライン化
  - 変数の抽出
  - 変数のインライン化
  - 関数宣言の変更
  - 変数のカプセル化
  - 変数名の変更
  - パラメータオブジェクトの導入
  - 関数群のクラスへの統合
  - 関数群の Transform への統合
  - フェーズの分割
- 第7章：カプセル化
  - レコードのカプセル化
  - コレクションのカプセル化
  - 基本データ型からオブジェクトへの置き換え
  - 一時変数から問い合わせへの置き換え
  - クラスの抽出
  - クラスのインライン化
  - 委譲の隠蔽
  - 仲介人の除去
  - アルゴリズムの置き換え
- 第8章：特性の移動
  - 関数の移動
  - フィールドの移動
  - 文の関数内への移動
  - 文の呼び出し側への移動
  - インラインコードから関数呼び出しへの置き換え
  - 文のスライド
  - ループの分割
  - ループからパイプラインへの置き換え
  - デッドコードの除去
- 第9章：データの再編成
  - 変数の分割
  - フィールド名の変更
  - 導出変数から問い合わせへの置き換え
  - 参照から値への変更
  - 値から参照への変更
- 第10章：条件ロジックの単純化
  - 条件分岐の分解
  - 条件式の統合
  - ネストした条件分岐からガード節への置き換え
  - 条件分岐からポリモーフィズムへの置き換え
  - 特殊ケースの導入
  - アサーションの導入
- 第11章：API のリファクタリング
  - 問い合わせと更新の分離
  - 関数のパラメータ化
  - フラグ引数の除去
  - オブジェクト全体の受け渡し
  - パラメータから問い合わせへの置き換え
  - 問い合わせからパラメータへの置き換え
  - セッターメソッドの除去
  - コンストラクタからファクトリ関数への置き換え
  - 関数から Command への置き換え
  - Command から関数への置き換え
- 第12章：継承の扱い
  - メソッドの引き上げ
  - フィールドの引き上げ
  - コンストラクタ本体の引き上げ
  - メソッドの引き下げ
  - フィールドの引き下げ
  - 型コードからサブクラスへの置き換え
  - サブクラスの除去
  - スーパークラスの抽出
  - 階層の統合
  - サブクラスから委譲への置き換え
  - スーパークラスから委譲への置き換え
- 参考文献
- 索引

### 注記

注記: 出版社ページの Copyright 表記は 2019。第3章の節は出典ページで一部が1行にまとめて表示されていたため、各見出しを個別の箇条書きに分けた。文言自体は出典どおりである。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。


### 初版への序文

（未確認）

### まえがき

（未確認）

### 第1章：リファクタリング：最初の例

（未確認）

### 第2章：リファクタリングの原則

（未確認）

### 第3章：コードの不吉な臭い

（未確認）

### 第4章：テストの構築

（未確認）

### 第5章：カタログの紹介

（未確認）

### 第6章：最初のリファクタリング集

（未確認）

### 第7章：カプセル化

（未確認）

### 第8章：特性の移動

（未確認）

### 第9章：データの再編成

（未確認）

### 第10章：条件ロジックの単純化

（未確認）

### 第11章：API のリファクタリング

（未確認）

### 第12章：継承の扱い

（未確認）

### 参考文献

（未確認）

### 索引

（未確認）
