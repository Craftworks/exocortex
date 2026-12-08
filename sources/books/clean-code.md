---
id: clean-code
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Clean Code: A Handbook of Agile Software Craftsmanship"
    authors: ["Robert C. Martin"]
    publisher: "Prentice Hall"
    year: 2008
    reference: true
    formats:
      - format: print
        isbn: "9780132350884"
      - format: ebook
        isbn: "9780136083252"
  - lang: ja
    edition: null
    based_on_edition: 1
    title: "Clean Code アジャイルソフトウェア達人の技"
    authors: ["Robert C. Martin"]
    publisher: "ドワンゴ"
    year: 2017
    reference: false
    formats:
      - format: print
        isbn: "9784048930598"
---

# Clean Code: A Handbook of Agile Software Craftsmanship

## 概要

保守や変更を続けるソフトウェアのコード品質に悩むプログラマが、 命名、関数、コメント、エラー処理、テスト、クラス設計などを通じて読みやすいコードを書く方法を学ぶ本。

## 判定

対抗枠として保持する。A Philosophy of Software Design を正とし、対立しない主張は取り入れうる。主張の対立の処理は抽出器側が担う。

## 書誌メモ

英語版は2008年発売、©2009。電子版ISBNはVitalSource eTextbookのもの。
日本語版は2017年の再刊版（発売はKADOKAWA）を載せた。初版はアスキー・メディアワークス、2009年、ISBN 9784048676885。
LCCN 2008024750、OCLC 223933035、Open Library OL16900934M。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.informit.com/store/clean-code-a-handbook-of-agile-software-craftsmanship-9780136083221
目次の出典: https://toc.uni.li/FLMF042920.pdf
目次の出典: https://openlibrary.org/books/OL26222911M/Clean_Code

## 目次 (en)

英語版（Prentice Hall, 2008、第1版）の目次。出典は目次ページのスキャン（Contents, pp. vii–xvii）で、出版社 InformIT ページと Open Library で照合した。

- Foreword
- Introduction
- On the Cover
- Chapter 1: Clean Code
  - There Will Be Code
  - Bad Code
  - The Total Cost of Owning a Mess
  - The Grand Redesign in the Sky
  - Attitude
  - The Primal Conundrum
  - The Art of Clean Code?
  - What Is Clean Code?
  - Schools of Thought
  - We Are Authors
  - The Boy Scout Rule
  - Prequel and Principles
  - Conclusion
  - Bibliography
- Chapter 2: Meaningful Names
  - Introduction
  - Use Intention-Revealing Names
  - Avoid Disinformation
  - Make Meaningful Distinctions
  - Use Pronounceable Names
  - Use Searchable Names
  - Avoid Encodings
  - Hungarian Notation
  - Member Prefixes
  - Interfaces and Implementations
  - Avoid Mental Mapping
  - Class Names
  - Method Names
  - Don't Be Cute
  - Pick One Word per Concept
  - Don't Pun
  - Use Solution Domain Names
  - Use Problem Domain Names
  - Add Meaningful Context
  - Don't Add Gratuitous Context
  - Final Words
- Chapter 3: Functions
  - Small!
    - Blocks and Indenting
  - Do One Thing
    - Sections within Functions
  - One Level of Abstraction per Function
    - Reading Code from Top to Bottom: The Stepdown Rule
  - Switch Statements
  - Use Descriptive Names
  - Function Arguments
    - Common Monadic Forms
    - Flag Arguments
    - Dyadic Functions
    - Triads
    - Argument Objects
    - Argument Lists
    - Verbs and Keywords
  - Have No Side Effects
    - Output Arguments
  - Command Query Separation
  - Prefer Exceptions to Returning Error Codes
    - Extract Try/Catch Blocks
    - Error Handling Is One Thing
    - The Error.java Dependency Magnet
  - Don't Repeat Yourself（繰り返さない
  - Structured Programming
  - How Do You Write Functions Like This?
  - Conclusion
  - SetupTeardownIncluder
  - Bibliography
- Chapter 4: Comments
  - Comments Do Not Make Up for Bad Code
  - Explain Yourself in Code
  - Good Comments
  - Legal Comments
  - Informative Comments
  - Explanation of Intent
  - Clarification
  - Warning of Consequences
  - TODO Comments
  - Amplification
  - Javadocs in Public APIs
  - Bad Comments
  - Mumbling
  - Redundant Comments
  - Misleading Comments
  - Mandated Comments
  - Journal Comments
  - Noise Comments
  - Scary Noise
  - Don't Use a Comment When You Can Use a Function or a Variable
  - Position Markers
  - Closing Brace Comments
  - Attributions and Bylines
  - Commented-Out Code
  - HTML Comments
  - Nonlocal Information
  - Too Much Information
  - Inobvious Connection
  - Function Headers
  - Javadocs in Nonpublic Code
  - Example
  - Bibliography
- Chapter 5: Formatting
  - The Purpose of Formatting
  - Vertical Formatting
    - The Newspaper Metaphor
    - Vertical Openness Between Concepts
    - Vertical Density
    - Vertical Distance
    - Vertical Ordering
  - Horizontal Formatting
    - Horizontal Openness and Density
    - Horizontal Alignment
    - Indentation
    - Dummy Scopes
  - Team Rules
  - Uncle Bob's Formatting Rules
- Chapter 6: Objects and Data Structures
  - Data Abstraction
  - Data/Object Anti-Symmetry
  - The Law of Demeter
    - Train Wrecks
    - Hybrids
    - Hiding Structure
  - Data Transfer Objects
    - Active Record
  - Conclusion
  - Bibliography
- Chapter 7: Error Handling
  - Use Exceptions Rather Than Return Codes
  - Write Your Try-Catch-Finally Statement First
  - Use Unchecked Exceptions
  - Provide Context with Exceptions
  - Define Exception Classes in Terms of a Caller's Needs
  - Define the Normal Flow
  - Don't Return Null
  - Don't Pass Null
  - Conclusion
  - Bibliography
- Chapter 8: Boundaries
  - Using Third-Party Code
  - Exploring and Learning Boundaries
  - Learning log4j
  - Learning Tests Are Better Than Free
  - Using Code That Does Not Yet Exist
  - Clean Boundaries
  - Bibliography
- Chapter 9: Unit Tests
  - The Three Laws of TDD
  - Keeping Tests Clean
  - Tests Enable the -ilities
  - Clean Tests
  - Domain-Specific Testing Language
  - A Dual Standard
  - One Assert per Test
  - Single Concept per Test
  - F.I.R.S.T.
  - Conclusion
  - Bibliography
- Chapter 10: Classes
  - Class Organization
  - Encapsulation
  - Classes Should Be Small!
  - The Single Responsibility Principle
  - Cohesion
  - Maintaining Cohesion Results in Many Small Classes
  - Organizing for Change
  - Isolating from Change
  - Bibliography
- Chapter 11: Systems
  - How Would You Build a City?
  - Separate Constructing a System from Using It
  - Separation of Main
  - Factories
  - Dependency Injection
  - Scaling Up
  - Cross-Cutting Concerns
  - Java Proxies
  - Pure Java AOP Frameworks
  - AspectJ Aspects
  - Test Drive the System Architecture
  - Optimize Decision Making
  - Use Standards Wisely, When They Add Demonstrable Value
  - Systems Need Domain-Specific Languages
  - Conclusion
  - Bibliography
- Chapter 12: Emergence
  - Getting Clean via Emergent Design
  - Simple Design Rule 1: Runs All the Tests
  - Simple Design Rules 2–4: Refactoring
  - No Duplication
  - Expressive
  - Minimal Classes and Methods
  - Conclusion
  - Bibliography
- Chapter 13: Concurrency
  - Why Concurrency?
  - Myths and Misconceptions
  - Challenges
  - Concurrency Defense Principles
    - Single Responsibility Principle
    - Corollary: Limit the Scope of Data
    - Corollary: Use Copies of Data
    - Corollary: Threads Should Be as Independent as Possible
  - Know Your Library
    - Thread-Safe Collections
  - Know Your Execution Models
    - Producer-Consumer
    - Readers-Writers
    - Dining Philosophers
  - Beware Dependencies Between Synchronized Methods
  - Keep Synchronized Sections Small
  - Writing Correct Shut-Down Code Is Hard
  - Testing Threaded Code
    - Treat Spurious Failures as Candidate Threading Issues
    - Get Your Nonthreaded Code Working First
    - Make Your Threaded Code Pluggable
    - Make Your Threaded Code Tunable
    - Run with More Threads Than Processors
    - Run on Different Platforms
    - Instrument Your Code to Try and Force Failures
    - Hand-Coded
    - Automated
  - Conclusion
  - Bibliography
- Chapter 14: Successive Refinement
  - Args Implementation
  - How Did I Do This?
  - Args: The Rough Draft
  - So I Stopped
  - On Incrementalism
  - String Arguments
  - Conclusion
- Chapter 15: JUnit Internals
  - The JUnit Framework
  - Conclusion
- Chapter 16: Refactoring SerialDate
  - First, Make It Work
  - Then Make It Right
  - Conclusion
  - Bibliography
- Chapter 17: Smells and Heuristics
  - Comments
    - C1: Inappropriate Information
    - C2: Obsolete Comment
    - C3: Redundant Comment
    - C4: Poorly Written Comment
    - C5: Commented-Out Code
  - Environment
    - E1: Build Requires More Than One Step
    - E2: Tests Require More Than One Step
  - Functions
    - F1: Too Many Arguments
    - F2: Output Arguments
    - F3: Flag Arguments
    - F4: Dead Function
  - General
    - G1: Multiple Languages in One Source File
    - G2: Obvious Behavior Is Unimplemented
    - G3: Incorrect Behavior at the Boundaries
    - G4: Overridden Safeties
    - G5: Duplication
    - G6: Code at Wrong Level of Abstraction
    - G7: Base Classes Depending on Their Derivatives
    - G8: Too Much Information
    - G9: Dead Code
    - G10: Vertical Separation
    - G11: Inconsistency
    - G12: Clutter
    - G13: Artificial Coupling
    - G14: Feature Envy（G14：機能への羨望
    - G15: Selector Arguments
    - G16: Obscured Intent
    - G17: Misplaced Responsibility
    - G18: Inappropriate Static
    - G19: Use Explanatory Variables
    - G20: Function Names Should Say What They Do
    - G21: Understand the Algorithm
    - G22: Make Logical Dependencies Physical
    - G23: Prefer Polymorphism to If/Else or Switch/Case
    - G24: Follow Standard Conventions
    - G25: Replace Magic Numbers with Named Constants
    - G26: Be Precise
    - G27: Structure over Convention
    - G28: Encapsulate Conditionals
    - G29: Avoid Negative Conditionals
    - G30: Functions Should Do One Thing
    - G31: Hidden Temporal Couplings
    - G32: Don't Be Arbitrary
    - G33: Encapsulate Boundary Conditions
    - G34: Functions Should Descend Only One Level of Abstraction
    - G35: Keep Configurable Data at High Levels
    - G36: Avoid Transitive Navigation
  - Java
    - J1: Avoid Long Import Lists by Using Wildcards
    - J2: Don't Inherit Constants
    - J3: Constants versus Enums
  - Names
    - N1: Choose Descriptive Names
    - N2: Choose Names at the Appropriate Level of Abstraction
    - N3: Use Standard Nomenclature Where Possible
    - N4: Unambiguous Names
    - N5: Use Long Names for Long Scopes
    - N6: Avoid Encodings
    - N7: Names Should Describe Side-Effects
  - Tests
    - T1: Insufficient Tests
    - T2: Use a Coverage Tool!
    - T3: Don't Skip Trivial Tests
    - T4: An Ignored Test Is a Question about an Ambiguity
    - T5: Test Boundary Conditions
    - T6: Exhaustively Test Near Bugs
    - T7: Patterns of Failure Are Revealing
    - T8: Test Coverage Patterns Can Be Revealing
    - T9: Tests Should Be Fast
  - Conclusion
  - Bibliography
- Appendix A: Concurrency II
  - Client/Server Example
  - The Server
  - Adding Threading
  - Server Observations
  - Conclusion
  - Possible Paths of Execution
  - Number of Paths
  - Digging Deeper
  - Conclusion
  - Knowing Your Library
  - Executor Framework
  - Nonblocking Solutions
  - Nonthread-Safe Classes
  - Dependencies Between Methods Can Break Concurrent Code
  - Tolerate the Failure
  - Client-Based Locking
  - Server-Based Locking
  - Increasing Throughput
  - Single-Thread Calculation of Throughput
  - Multithread Calculation of Throughput
  - Deadlock
  - Mutual Exclusion
  - Lock & Wait
  - No Preemption
  - Circular Wait
  - Breaking Mutual Exclusion
  - Breaking Lock & Wait
  - Breaking Preemption
  - Breaking Circular Wait
  - Testing Multithreaded Code
  - Tool Support for Testing Thread-Based Code
  - Conclusion
  - Tutorial: Full Code Examples
    - Client/Server Nonthreaded
    - Client/Server Using Threads
- Appendix B: org.jfree.date.SerialDate
- Appendix C: Cross References of Heuristics
- Epilogue
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 序文
- はじめに
- 表紙について
- 第1章：クリーンコード
  - コードは存在し続ける
  - 悪いコード
  - 散らかったコードを所有する総コスト
  - 天上での大規模再設計
  - 態度
  - 原初の難問
  - クリーンコードの技芸とは
  - クリーンコードとは何か
  - 考え方の流派
  - 私たちは著者である
  - ボーイスカウトの規則
  - 前史と原則
  - 結論
  - 参考文献
- 第2章：意味のある名前
  - はじめに
  - 意図を表す名前を使う
  - 誤った情報を避ける
  - 意味のある区別をする
  - 発音できる名前を使う
  - 検索できる名前を使う
  - エンコーディングを避ける
  - ハンガリアン記法
  - メンバープレフィックス
  - インターフェースと実装
  - 頭の中での対応付けを避ける
  - クラス名
  - メソッド名
  - 気取らない
  - 概念ごとに1つの語を選ぶ
  - 言葉遊びをしない
  - 解決策ドメインの名前を使う
  - 問題ドメインの名前を使う
  - 意味のある文脈を加える
  - 不要な文脈を加えない
  - 最後に
- 第3章：関数
  - 小さく
    - ブロックとインデント
  - 1つのことを行う
    - 関数内のセクション
  - 関数ごとに1つの抽象レベル
    - コードを上から下へ読む：ステップダウンの規則
  - switch 文
  - 記述的な名前を使う
  - 関数の引数
    - 一般的な単項形式
    - フラグ引数
    - 2引数関数
    - 3引数関数
    - 引数オブジェクト
    - 引数リスト
    - 動詞とキーワード
  - 副作用を持たない
    - 出力引数
  - コマンドとクエリの分離
  - エラーコードの返却より例外を優先する
    - try/catch ブロックを抽出する
    - エラー処理は1つのこと
    - Error.java という依存の磁石
  - DRY）
  - 構造化プログラミング
  - どうすればこんな関数が書けるのか
  - 結論
  - SetupTeardownIncluder
  - 参考文献
- 第4章：コメント
  - コメントは悪いコードの埋め合わせにならない
  - コードで説明する
  - 良いコメント
  - 法的なコメント
  - 情報提供のコメント
  - 意図の説明
  - 明確化
  - 結果への警告
  - TODO コメント
  - 強調
  - 公開 API の Javadoc
  - 悪いコメント
  - つぶやき
  - 冗長なコメント
  - 誤解を招くコメント
  - 義務付けられたコメント
  - 履歴コメント
  - ノイズコメント
  - 恐ろしいノイズ
  - 関数や変数で表せるならコメントを使わない
  - 位置マーカー
  - 閉じ括弧コメント
  - 帰属と署名
  - コメントアウトされたコード
  - HTML コメント
  - 局所的でない情報
  - 情報が多すぎる
  - 自明でないつながり
  - 関数ヘッダー
  - 非公開コードの Javadoc
  - 例
  - 参考文献
- 第5章：フォーマッティング
  - フォーマッティングの目的
  - 垂直方向のフォーマッティング
    - 新聞の比喩
    - 概念間の垂直方向の開放性
    - 垂直方向の密度
    - 垂直方向の距離
    - 垂直方向の順序
  - 水平方向のフォーマッティング
    - 水平方向の開放性と密度
    - 水平方向の整列
    - インデント
    - ダミースコープ
  - チームの規則
  - Uncle Bob のフォーマッティング規則
- 第6章：オブジェクトとデータ構造
  - データ抽象化
  - データとオブジェクトの非対称性
  - デメテルの法則
    - 列車事故
    - ハイブリッド
    - 構造を隠す
  - データ転送オブジェクト
    - Active Record
  - 結論
  - 参考文献
- 第7章：エラー処理
  - 戻り値コードではなく例外を使う
  - try-catch-finally 文を先に書く
  - 非検査例外を使う
  - 例外に文脈を与える
  - 呼び出し側の必要に応じて例外クラスを定義する
  - 正常系を定義する
  - null を返さない
  - null を渡さない
  - 結論
  - 参考文献
- 第8章：境界
  - サードパーティコードを使う
  - 境界を探索し学ぶ
  - log4j を学ぶ
  - 学習テストは無料より良い
  - まだ存在しないコードを使う
  - きれいな境界
  - 参考文献
- 第9章：単体テスト
  - TDD の3法則
  - テストをきれいに保つ
  - テストが「〜性」を可能にする
  - きれいなテスト
  - ドメイン固有のテスト言語
  - 二重の基準
  - テストごとに1つの assert
  - テストごとに1つの概念
  - F.I.R.S.T.
  - 結論
  - 参考文献
- 第10章：クラス
  - クラスの構成
  - カプセル化
  - クラスは小さくあるべき
  - 単一責任の原則
  - 凝集度
  - 凝集度を保つと小さなクラスが多くなる
  - 変更に備えた構成
  - 変更から隔離する
  - 参考文献
- 第11章：システム
  - 都市をどう作るか
  - システムの構築と使用を分ける
  - main の分離
  - ファクトリ
  - 依存性注入
  - スケールアップ
  - 横断的関心事
  - Java プロキシ
  - 純 Java AOP フレームワーク
  - AspectJ のアスペクト
  - システムアーキテクチャをテスト駆動する
  - 意思決定を最適化する
  - 実証できる価値があるときに標準を賢く使う
  - システムにはドメイン固有言語が必要
  - 結論
  - 参考文献
- 第12章：創発
  - 創発的設計できれいにする
  - 単純な設計の規則1：すべてのテストを実行する
  - 単純な設計の規則2〜4：リファクタリング
  - 重複がない
  - 表現力がある
  - クラスとメソッドを最小にする
  - 結論
  - 参考文献
- 第13章：並行性
  - なぜ並行性か
  - 神話と誤解
  - 課題
  - 並行性の防御原則
    - 単一責任の原則
    - 系：データのスコープを制限する
    - 系：データのコピーを使う
    - 系：スレッドはできるだけ独立させる
  - ライブラリを知る
    - スレッドセーフなコレクション
  - 実行モデルを知る
    - 生産者と消費者
    - 読み手と書き手
    - 食事する哲学者
  - 同期メソッド間の依存に注意する
  - 同期セクションを小さく保つ
  - 正しいシャットダウンコードを書くのは難しい
  - スレッドコードをテストする
    - 散発的な失敗をスレッド問題の候補として扱う
    - まずスレッドを使わないコードを動かす
    - スレッドコードを差し替え可能にする
    - スレッドコードを調整可能にする
    - プロセッサより多いスレッドで実行する
    - 異なるプラットフォームで実行する
    - 失敗を強制できるようコードに計測を入れる
    - 手書き
    - 自動化
  - 結論
  - 参考文献
- 第14章：段階的な洗練
  - Args の実装
  - どうやってこれを行ったか
  - Args：粗い草案
  - そこで止めた
  - 漸進主義について
  - 文字列引数
  - 結論
- 第15章：JUnit の内部
  - JUnit フレームワーク
  - 結論
- 第16章：SerialDate のリファクタリング
  - まず動かす
  - 次に正しくする
  - 結論
  - 参考文献
- 第17章：臭いとヒューリスティクス
  - コメント
    - C1：不適切な情報
    - C2：古くなったコメント
    - C3：冗長なコメント
    - C4：下手に書かれたコメント
    - C5：コメントアウトされたコード
  - 環境
    - E1：ビルドに2段階以上が必要
    - E2：テストに2段階以上が必要
  - 関数
    - F1：引数が多すぎる
    - F2：出力引数
    - F3：フラグ引数
    - F4：死んだ関数
  - 全般
    - G1：1つのソースファイルに複数の言語
    - G2：明らかな振る舞いが未実装
    - G3：境界での誤った振る舞い
    - G4：上書きされた安全策
    - G5：重複
    - G6：誤った抽象レベルにあるコード
    - G7：派生クラスに依存する基底クラス
    - G8：情報が多すぎる
    - G9：死んだコード
    - G10：垂直方向の分離
    - G11：一貫性のなさ
    - G12：散らかり
    - G13：人工的な結合
    - feature envy）
    - G15：セレクタ引数
    - G16：曖昧にされた意図
    - G17：置き場所を誤った責任
    - G18：不適切な static
    - G19：説明的な変数を使う
    - G20：関数名は行うことを言うべき
    - G21：アルゴリズムを理解する
    - G22：論理的な依存を物理的にする
    - G23：if/else や switch/case よりポリモーフィズムを優先する
    - G24：標準的な規約に従う
    - G25：マジックナンバーを名前付き定数に置き換える
    - G26：正確であること
    - G27：規約より構造
    - G28：条件式をカプセル化する
    - G29：否定の条件式を避ける
    - G30：関数は1つのことを行うべき
    - G31：隠れた時間的結合
    - G32：恣意的にならない
    - G33：境界条件をカプセル化する
    - G34：関数は抽象レベルを1段だけ下るべき
    - G35：設定可能なデータは高いレベルに保つ
    - G36：推移的なナビゲーションを避ける
  - Java
    - J1：ワイルドカードを使って長いインポートリストを避ける
    - J2：定数を継承しない
    - J3：定数対 enum
  - 名前
    - N1：記述的な名前を選ぶ
    - N2：適切な抽象レベルの名前を選ぶ
    - N3：可能な場合は標準的な命名法を使う
    - N4：曖昧でない名前
    - N5：長いスコープには長い名前を使う
    - N6：エンコーディングを避ける
    - N7：名前は副作用を記述すべき
  - テスト
    - T1：テストが不十分
    - T2：カバレッジツールを使う
    - T3：自明なテストを飛ばさない
    - T4：無視されたテストは曖昧さへの問いである
    - T5：境界条件をテストする
    - T6：バグの近くを網羅的にテストする
    - T7：失敗のパターンは示唆に富む
    - T8：テストカバレッジのパターンは示唆に富むことがある
    - T9：テストは速くあるべき
  - 結論
  - 参考文献
- 付録A：並行性 II
  - クライアント／サーバーの例
  - サーバー
  - スレッド処理を追加する
  - サーバーの観察
  - 結論
  - 実行の可能な経路
  - 経路の数
  - 深掘りする
  - 結論
  - ライブラリを知る
  - Executor フレームワーク
  - ノンブロッキングな解決策
  - スレッドセーフでないクラス
  - メソッド間の依存が並行コードを壊すことがある
  - 失敗を許容する
  - クライアント側のロック
  - サーバー側のロック
  - スループットを上げる
  - 単一スレッドでのスループット計算
  - マルチスレッドでのスループット計算
  - デッドロック
  - 相互排他
  - ロックと待機
  - 横取りなし
  - 循環待機
  - 相互排他を破る
  - ロックと待機を破る
  - 横取りなしを破る
  - 循環待機を破る
  - マルチスレッドコードをテストする
  - スレッドベースのコードのテストへのツール支援
  - 結論
  - チュートリアル：コード例の全体
    - スレッドを使わないクライアント／サーバー
    - スレッドを使うクライアント／サーバー
- 付録B：org.jfree.date.SerialDate
- 付録C：ヒューリスティクスの相互参照
- エピローグ
- 索引

### 注記

注記: 目次に部の見出しは無い（出版社説明文では three parts とあるが、目次自体に Part の見出しは立っていない）。下位階層の字下げは、目次スキャンの字下げが読み取れた箇所だけに付け、それ以外は章直下に並べた。出版社ページの目次は省略形で小見出しの一部が落ちているため、全見出しの正本には使っていない。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### 序文

（未確認）

### はじめに

（未確認）

### 表紙について

（未確認）

### 第1章：クリーンコード

（未確認）

### 第2章：意味のある名前

（未確認）

### 第3章：関数

（未確認）

### 第4章：コメント

（未確認）

### 第5章：フォーマッティング

（未確認）

### 第6章：オブジェクトとデータ構造

（未確認）

### 第7章：エラー処理

（未確認）

### 第8章：境界

（未確認）

### 第9章：単体テスト

（未確認）

### 第10章：クラス

（未確認）

### 第11章：システム

（未確認）

### 第12章：創発

（未確認）

### 第13章：並行性

（未確認）

### 第14章：段階的な洗練

（未確認）

### 第15章：JUnit の内部

（未確認）

### 第16章：SerialDate のリファクタリング

（未確認）

### 第17章：臭いとヒューリスティクス

（未確認）

### 付録A：並行性 II

（未確認）

### 付録B：org.jfree.date.SerialDate

（未確認）

### 付録C：ヒューリスティクスの相互参照

（未確認）

### エピローグ

（未確認）

### 索引

（未確認）
