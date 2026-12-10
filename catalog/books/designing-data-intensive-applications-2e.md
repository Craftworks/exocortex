---
id: designing-data-intensive-applications-2e
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 2
    title: "Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and Maintainable Systems"
    authors: ["Martin Kleppmann", "Chris Riccomini"]
    publisher: "O'Reilly Media"
    year: 2026
    reference: true
    formats:
      - format: print
        isbn: "9781098119065"
      - format: ebook
        isbn: "9781098119027"
  - lang: ja
    edition: null
    based_on_edition: 2
    title: "データ指向アプリケーションデザイン 第2版 ―信頼性、拡張性、保守性の高い分散システム設計の原理"
    authors: ["Martin Kleppmann", "Chris Riccomini"]
    publisher: "オライリー・ジャパン"
    year: 2026
    reference: false
    formats:
      - format: print
        isbn: "9784814401802"
---

# Designing Data-Intensive Applications (2nd Edition)

## 概要

大量のデータを扱うシステムの設計・運用に携わるエンジニアが、 データモデル、ストレージ、分散処理、レプリケーション、整合性、障害耐性などの仕組みと 設計上のトレードオフを理解するための本。

## 判定

データモデル、整合性、分散のトレードオフを原理から説く分野の標準として採用した（2026-11-19 判定。取り込みはジャストインタイムと選択読み）。

## 書誌メモ

電子版は著者公式ページが ebook として明記するISBNとした。電子版ISBNが複数あり形式対応は未確認：9781098119034、9781098119058。
Open Library ID、LCCN、OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.shroffpublishers.com/index.php?dispatch=attachments.getfile&attachment_id=3798
目次の出典: https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/ch01.html
目次の出典: https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/ix01.html

## 目次 (en)

英語版第2版（O'Reilly、2026年）の目次。出典は Shroff Publishers 配布の目次 PDF で、版は O'Reilly 書籍ページと目次 PDF の章立てで確認した。

- Preface
- 1. Trade-Offs in Data Systems Architecture
  - Operational Versus Analytical Systems
  - Characterizing Transaction Processing and Analytics
  - Data Warehousing
  - Systems of Record and Derived Data（記録システム
  - Cloud Versus Self-Hosting
  - Pros and Cons of Cloud Services
  - Cloud Native System Architecture
  - Operations in the Cloud Era
  - Distributed Versus Single-Node Systems
  - Problems with Distributed Systems
  - Microservices and Serverless
  - Cloud Computing Versus Supercomputing
  - Data Systems, Law, and Society
  - Summary
- 2. Defining Nonfunctional Requirements
  - Case Study: Social Network Home Timelines
  - Representing Users, Posts, and Follows
  - Materializing and Updating Timelines
  - Describing Performance
  - Latency and Response Time
  - Average, Median, and Percentiles
  - Use of Response Time Metrics
  - Reliability and Fault Tolerance
  - Fault Tolerance
  - Hardware and Software Faults
  - Humans and Reliability
  - Scalability
  - Understanding Load
  - Shared-Memory, Shared-Disk, and Shared-Nothing Architectures
  - Principles for Scalability
  - Maintainability
  - Operability: Making Life Easy for Operations
  - Simplicity: Managing Complexity
  - Evolvability: Making Change Easy
  - Summary
- 3. Data Models and Query Languages
  - Relational Versus Document Models
  - The Object-Relational Mismatch
  - Normalization, Denormalization, and Joins
  - Many-to-One and Many-to-Many Relationships
  - Stars and Snowflakes: Schemas for Analytics
  - When to Use Which Model
  - Graph-Like Data Models
  - Property Graphs
  - The Cypher Query Language
  - Graph Queries in SQL
  - Triple Stores and SPARQL
  - Datalog: Recursive Relational Queries
  - GraphQL
  - Event Sourcing and CQRS
  - DataFrames, Matrices, and Arrays
  - Summary
- 4. Storage and Retrieval
  - Storage and Indexing for OLTP
  - Log-Structured Storage
  - B-Trees
  - Comparing B-Trees and LSM-Trees
  - Multicolumn and Secondary Indexes
  - Storing Values Within the Index
  - Keeping Everything in Memory
  - Data Storage for Analytics
  - Cloud Data Warehouses
  - Column-Oriented Storage
  - Query Execution: Compilation and Vectorization
  - Materialized Views and Data Cubes
  - Multidimensional and Full-Text Indexes
  - Full-Text Search
  - Vector Embeddings
  - Summary
- 5. Encoding and Evolution
  - Formats for Encoding Data
  - Language-Specific Formats
  - JSON, XML, and Binary Variants
  - Protocol Buffers
  - Avro
  - The Merits of Schemas
  - Modes of Dataflow
  - Dataflow Through Databases
  - Dataflow Through Services: REST and RPC
  - Durable Execution and Workflows
  - Event-Driven Architectures
  - Summary
- 6. Replication
  - Single-Leader Replication
  - Synchronous Versus Asynchronous Replication
  - Setting Up New Followers
  - Handling Node Outages
  - Implementation of Replication Logs
  - Problems with Replication Lag
  - Solutions for Replication Lag
  - Multi-Leader Replication
  - Geographically Distributed Operation
  - Sync Engines and Local-First Software
  - Dealing with Conflicting Writes
  - Leaderless Replication
  - Writing to the Database When a Node Is Down
  - Single-Leader Versus Leaderless Replication Performance
  - Multi-Region Operation
  - Detecting Concurrent Writes
  - Summary
- 7. Sharding
  - Pros and Cons of Sharding
  - Sharding for Multitenancy
  - Sharding of Key-Value Data
  - Sharding by Key Range
  - Sharding by Hash of Key
  - Skewed Workloads and Relieving Hot Spots
  - Operations: Automatic Versus Manual Rebalancing
  - Request Routing
  - Sharding and Secondary Indexes
  - Local Secondary Indexes
  - Global Secondary Indexes
  - Summary
- 8. Transactions
  - What Exactly Is a Transaction?
  - The Meaning of ACID
  - Single-Object and Multi-Object Operations
  - Weak Isolation Levels
  - Read Committed（Read Committed
  - Snapshot Isolation and Repeatable Read
  - Preventing Lost Updates
  - Write Skew and Phantoms
  - Serializability
  - Actual Serial Execution
  - Two-Phase Locking
  - Serializable Snapshot Isolation
  - Distributed Transactions
  - Two-Phase Commit
  - Distributed Transactions Across Different Systems
  - Database-Internal Distributed Transactions
  - Exactly-Once Message Processing Revisited
  - Summary
- 9. The Trouble with Distributed Systems
  - Faults and Partial Failures
  - Unreliable Networks
  - The Limitations of TCP
  - Network Faults in Practice
  - Fault Detection
  - Timeouts and Unbounded Delays
  - Synchronous Versus Asynchronous Networks
  - Unreliable Clocks
  - Monotonic Versus Time-of-Day Clocks
  - Clock Synchronization and Accuracy
  - Relying on Synchronized Clocks
  - Process Pauses
  - Knowledge, Truth, and Lies
  - The Majority Rules
  - Distributed Locks and Leases
  - Byzantine Faults
  - System Model and Reality
  - Formal Methods and Randomized Testing
  - Summary
- 10. Consistency and Consensus
  - Linearizability
  - What Makes a System Linearizable?
  - Relying on Linearizability
  - Implementing Linearizable Systems
  - The Cost of Linearizability
  - ID Generators and Logical Clocks
  - Logical Clocks
  - Linearizable ID Generators
  - Consensus
  - The Many Faces of Consensus
  - Consensus in Practice
  - Coordination Services
  - Summary
- 11. Batch Processing
  - Batch Processing with Unix Tools
  - Simple Log Analysis
  - Chain of Commands Versus Custom Program
  - Sorting Versus In-Memory Aggregation
  - Batch Processing in Distributed Systems
  - Distributed Filesystems
  - Object Stores
  - Distributed Job Orchestration
  - Batch Processing Models
  - MapReduce
  - Dataflow Engines
  - Shuffling Data
  - Joins and Grouping
  - Query Languages
  - DataFrames
  - Batch Use Cases
  - Extract–Transform–Load
  - Analytics
  - Machine Learning
  - Serving Derived Data
  - Summary
- 12. Stream Processing
  - Transmitting Event Streams
  - Messaging Systems
  - Log-Based Message Brokers
  - Databases and Streams
  - Keeping Systems in Sync
  - Change Data Capture
  - State, Streams, and Immutability
  - Processing Streams
  - Uses of Stream Processing
  - Reasoning About Time
  - Stream Joins
  - Fault Tolerance
  - Summary
- 13. A Philosophy of Streaming Systems
  - Data Integration
  - Combining Specialized Tools by Deriving Data
  - Batch and Stream Processing
  - Unbundling Databases
  - Composing Data Storage Technologies
  - Designing Applications Around Dataflow
  - Observing Derived State
  - Aiming for Correctness
  - The End-to-End Argument for Databases
  - Enforcing Constraints
  - Timeliness and Integrity
  - Trust, but Verify
  - Summary
- 14. Doing the Right Thing
  - Predictive Analytics
  - Bias and Discrimination
  - Responsibility and Accountability
  - Feedback Loops
  - Privacy and Tracking
  - Surveillance
  - Consent and Freedom of Choice
  - Privacy and Use of Data
  - Data as Assets and Power
  - Remembering the Industrial Revolution
  - Legislation and Self-Regulation
  - Summary
- Glossary
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- まえがき
- 1. データシステムアーキテクチャにおけるトレードオフ
  - 運用システムと分析システム
  - トランザクション処理と分析の特徴づけ
  - データウェアハウジング
  - Systems of Record）と派生データ
  - クラウドとセルフホスティング
  - クラウドサービスの長所と短所
  - クラウドネイティブなシステムアーキテクチャ
  - クラウド時代の運用
  - 分散システムと単一ノードシステム
  - 分散システムの問題
  - マイクロサービスとサーバーレス
  - クラウドコンピューティングとスーパーコンピューティング
  - データシステム、法、社会
  - まとめ
- 2. 非機能要件の定義
  - ケーススタディ：ソーシャルネットワークのホームタイムライン
  - ユーザー、投稿、フォローの表現
  - タイムラインの実体化と更新
  - 性能の記述
  - レイテンシと応答時間
  - 平均、中央値、パーセンタイル
  - 応答時間指標の利用
  - 信頼性とフォールトトレランス
  - フォールトトレランス
  - ハードウェアとソフトウェアの障害
  - 人間と信頼性
  - 拡張性
  - 負荷の理解
  - 共有メモリ、共有ディスク、シェアードナッシング・アーキテクチャ
  - 拡張性の原則
  - 保守性
  - 運用性：運用を楽にすること
  - 単純さ：複雑さの管理
  - 進化可能性：変更を容易にすること
  - まとめ
- 3. データモデルとクエリ言語
  - リレーショナルモデルとドキュメントモデル
  - オブジェクトとリレーショナルの不整合
  - 正規化、非正規化、結合
  - 多対一と多対多の関係
  - スターとスノーフレーク：分析用スキーマ
  - どのモデルをいつ使うか
  - グラフ型データモデル
  - プロパティグラフ
  - Cypher クエリ言語
  - SQL におけるグラフクエリ
  - トリプルストアと SPARQL
  - Datalog：再帰的リレーショナルクエリ
  - GraphQL
  - イベントソーシングと CQRS
  - DataFrame、行列、配列
  - まとめ
- 4. ストレージと取り出し
  - OLTP のためのストレージとインデックス
  - ログ構造ストレージ
  - Bツリー
  - Bツリーと LSMツリーの比較
  - 複数列インデックスとセカンダリインデックス
  - インデックス内に値を格納する
  - すべてをメモリに保持する
  - 分析のためのデータストレージ
  - クラウドデータウェアハウス
  - 列指向ストレージ
  - クエリ実行：コンパイルとベクトル化
  - マテリアライズドビューとデータキューブ
  - 多次元インデックスと全文インデックス
  - 全文検索
  - ベクトル埋め込み
  - まとめ
- 5. エンコーディングと進化
  - データをエンコードするフォーマット
  - 言語固有のフォーマット
  - JSON、XML とバイナリのバリエーション
  - Protocol Buffers
  - Avro
  - スキーマの利点
  - データフローの方式
  - データベースを通るデータフロー
  - サービスを通るデータフロー：REST と RPC
  - Durable Execution とワークフロー
  - イベント駆動アーキテクチャ
  - まとめ
- 6. レプリケーション
  - 単一リーダーレプリケーション
  - 同期レプリケーションと非同期レプリケーション
  - 新しいフォロワーのセットアップ
  - ノード障害への対処
  - レプリケーションログの実装
  - レプリケーション遅延の問題
  - レプリケーション遅延への対処
  - マルチリーダーレプリケーション
  - 地理的に分散した運用
  - 同期エンジンとローカルファースト・ソフトウェア
  - 競合する書き込みへの対処
  - リーダーレスレプリケーション
  - ノードがダウンしているときのデータベースへの書き込み
  - 単一リーダーとリーダーレスのレプリケーション性能
  - マルチリージョン運用
  - 並行する書き込みの検出
  - まとめ
- 7. シャーディング
  - シャーディングの長所と短所
  - マルチテナンシーのためのシャーディング
  - キーバリューデータのシャーディング
  - キーの範囲によるシャーディング
  - キーのハッシュによるシャーディング
  - 偏ったワークロードとホットスポットの緩和
  - 運用：自動リバランシングと手動リバランシング
  - リクエストのルーティング
  - シャーディングとセカンダリインデックス
  - ローカルセカンダリインデックス
  - グローバルセカンダリインデックス
  - まとめ
- 8. トランザクション
  - トランザクションとは正確には何か
  - ACID の意味
  - 単一オブジェクト操作と複数オブジェクト操作
  - 弱い分離レベル
  - コミット済み読み取り）
  - スナップショット分離と Repeatable Read
  - 更新の喪失の防止
  - 書き込みスキューとファントム
  - 直列化可能性
  - 実際の直列実行
  - 2相ロック
  - 直列化可能なスナップショット分離
  - 分散トランザクション
  - 2相コミット
  - 異なるシステムにまたがる分散トランザクション
  - データベース内部の分散トランザクション
  - Exactly-Once メッセージ処理の再考
  - まとめ
- 9. 分散システムの厄介さ
  - 障害と部分的障害
  - 信頼できないネットワーク
  - TCP の限界
  - 実務におけるネットワーク障害
  - 障害検出
  - タイムアウトと上限のない遅延
  - 同期ネットワークと非同期ネットワーク
  - 信頼できない時計
  - 単調時計と時刻時計
  - 時計の同期と精度
  - 同期した時計への依存
  - プロセスの一時停止
  - 知識、真実、嘘
  - 多数決が支配する
  - 分散ロックとリース
  - ビザンチン障害
  - システムモデルと現実
  - 形式手法とランダム化テスト
  - まとめ
- 10. 整合性と合意
  - 線形化可能性
  - システムを線形化可能にするものは何か
  - 線形化可能性への依存
  - 線形化可能なシステムの実装
  - 線形化可能性のコスト
  - ID 生成器と論理時計
  - 論理時計
  - 線形化可能な ID 生成器
  - 合意
  - 合意のさまざまな側面
  - 実務における合意
  - 協調サービス
  - まとめ
- 11. バッチ処理
  - Unix ツールによるバッチ処理
  - 単純なログ分析
  - コマンドの連鎖と専用プログラム
  - ソートとメモリ内集計
  - 分散システムにおけるバッチ処理
  - 分散ファイルシステム
  - オブジェクトストア
  - 分散ジョブのオーケストレーション
  - バッチ処理モデル
  - MapReduce
  - データフローエンジン
  - データのシャッフル
  - 結合とグループ化
  - クエリ言語
  - DataFrame
  - バッチのユースケース
  - 抽出・変換・ロード
  - 分析
  - 機械学習
  - 派生データの提供
  - まとめ
- 12. ストリーム処理
  - イベントストリームの伝送
  - メッセージングシステム
  - ログベースのメッセージブローカー
  - データベースとストリーム
  - システムを同期した状態に保つ
  - 変更データキャプチャ
  - 状態、ストリーム、不変性
  - ストリームの処理
  - ストリーム処理の用途
  - 時間についての推論
  - ストリーム結合
  - フォールトトレランス
  - まとめ
- 13. ストリーミングシステムの哲学
  - データ統合
  - データを派生させることによる専用ツールの組み合わせ
  - バッチ処理とストリーム処理
  - データベースのアンバンドリング
  - データストレージ技術の組み合わせ
  - データフローを中心としたアプリケーション設計
  - 派生状態の観察
  - 正確さを目指す
  - データベースにおけるエンドツーエンド論法
  - 制約の強制
  - 適時性と完全性
  - 信頼せよ、しかし検証せよ
  - まとめ
- 14. 正しいことを行う
  - 予測分析
  - バイアスと差別
  - 責任と説明責任
  - フィードバックループ
  - プライバシーと追跡
  - 監視
  - 同意と選択の自由
  - プライバシーとデータの利用
  - 資産および権力としてのデータ
  - 産業革命を思い起こす
  - 法規制と自主規制
  - まとめ
- 用語集
- 索引

### 注記

注記: 第1版（全12章、第1章 "Reliable, Scalable, and Maintainable Applications"、"Partitioning"、Part I〜III あり）とは異なり、本目次は全14章で部（Part）の見出しがなく、Preface の後に第1〜14章、Glossary、Index という構成である。
注記: 目次 PDF から取り出したテキストでは節（section）と小節（subsection）のインデント差が失われるため、章配下の見出しはすべて章の1段下に並べた。節／小節の区別は未確認。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### まえがき

（未確認）

### 1. データシステムアーキテクチャにおけるトレードオフ

データシステムに万能の正解はなく、あるのはトレードオフだけである。正本と派生の区別、クラウド対自前、分散対単一ノードを選択と帰結で並べ、どのトレードオフを買ったかを言語化させる。

### 2. 非機能要件の定義

信頼性、スケーラビリティ、保守性は形容詞でなく、負荷、レイテンシのパーセンタイル、想定する障害で観測可能に定義し、保守性は運用のしやすさ、単純さ、変更のしやすさに分ける。

### 3. データモデルとクエリ言語

データモデルの選択は関係の形と読み書きの局所性で決める。イベントソーシングやDataFrameなど新しいモデルも、同じトレードオフで選ぶ対象である。

### 4. ストレージと取り出し

ストレージと索引は読み書きの形で選ぶ。B-tree、LSM-tree、列指向、ベクトル索引も例外ではなく、アクセスパターンに対する選択として扱う。

### 5. エンコーディングと進化

旧コードと新コード、保存済みデータが共存する前提で、形式に前方互換と後方互換を持たせる。データはコードより長生きするためであり、互換テストでその規律を固定する。

### 6. レプリケーション

複製方式は単一リーダー、マルチリーダー、リーダーレスから、競合解決と複製遅延のコスト込みで選ぶ。分散化は必要になってから採り、単一ノードで足りる段階では複雑性を買わない。

### 7. シャーディング

シャーディングは規模の要件が単一ノードを超えたときに、ホットキーや再配置のコスト込みで選ぶ。分散は新しい問題の購入でもあり、単一構成の限界を数値で示せない場合は分散化しない。

### 8. トランザクション

分離レベルはACIDのラベルでなく、どの異常を防ぐ必要があるかで選ぶ。スナップショット分離でもwrite skewは起きるため、異常の名前で議論する。

### 9. 分散システムの厄介さ

分散システムでは部分障害が起き、相手の生死はタイムアウトでは分からず、時計も信頼できない。その前提で設計し、想定を検証する道具も持ち、部分障害を前提にしない設計を戒める。

### 10. 整合性と合意

線形化可能性や合意などの強い保証は、レイテンシと可用性で払うトレードオフとして読む。整合性モデルは保証の強さとコストで選び、調整サービスの利用も含めて設計する。

### 11. バッチ処理

履歴の再処理にはバッチ処理を使う。処理方式は製品名ではなく、入力から出力へのデータフローの形で選ぶ対象であり、派生ビューの作り替えにも使う。

### 12. ストリーム処理

変化の伝播にはストリーム処理とCDCを使う。派生データを正本から作り直せる形に保つことで、特化したツールを組み合わせられ、検索や集計などの派生を自由に作り替えられる。

### 13. ストリーミングシステムの哲学

正本と派生の区別を設計論として展開する。適時性と完全性は別々に考え、派生状態を観測して正しさを目指し、データ統合と障害復旧の設計をこの区別で決める。

### 14. 正しいことを行う

法令、プライバシー、同意、自動判断の説明可能性は後付けでなく設計要件である。データ収集と保持の設計が、そのまま被害の範囲を決めるため、保持理由と保持期間を項目ごとに決める。

### 用語集

（未確認）

### 索引

（未確認）
