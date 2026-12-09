---
id: software-architecture-the-hard-parts
status: undecided
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Software Architecture: The Hard Parts: Modern Trade-Off Analyses for Distributed Architectures"
    authors: ["Neal Ford", "Mark Richards", "Pramod Sadalage", "Zhamak Dehghani"]
    publisher: "O'Reilly Media"
    year: 2021
    reference: true
    formats:
      - format: print
        isbn: "9781492086895"
      - format: ebook
        isbn: "9781492086840"
  - lang: ja
    edition: null
    based_on_edition: unknown
    title: "ソフトウェアアーキテクチャ・ハードパーツ ―分散アーキテクチャのためのトレードオフ分析"
    authors: ["Neal Ford", "Mark Richards", "Pramod Sadalage", "Zhamak Dehghani"]
    publisher: "オライリー・ジャパン"
    year: 2022
    reference: false
    formats:
      - format: print
        isbn: "9784814400065"
---

# Software Architecture: The Hard Parts

## 概要

分散システムやマイクロサービスへの移行を検討するアーキテクトが、 サービス境界、データ整合性、トランザクション、ワークフローなどの難しい設計判断について、 トレードオフを比較しながら解決する方法を学ぶ本。

## 判定

分散アーキテクチャの難しい判断の分析手法。サービス分割の検討段階で Building Microservices とどちらか一方を再判定するため保留した（2026-11-19 判定）。

## 書誌メモ

電子版はEPUBのISBNとした。電子版ISBNが複数あり形式対応は未確認：9781492086864、9781492086888。
日本語版は原書名の明記はあるが版番号の明記は未確認のため、翻訳元は unknown とした（英語版は第1版のみ確認）。
LCCN 2022439415。英語紙版のOCLC、Open Library IDは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.shroffpublishers.com/index.php?dispatch=attachments.getfile&attachment_id=1593
目次の出典: https://www.schweitzer-online.de/ebook/Ford/Software-Architecture-Hard-Parts/9781492086840/A62707246/
目次の出典: https://books.google.com/books?id=OX1EEAAAQBAJ&newbks=0

## 目次 (en)

英語版（O'Reilly Media, 2021）の目次。出典は出版社系販売店が配布する Table of Contents（印刷版目次の転載）等。

- Preface
  - Conventions Used in This Book
  - Using Code Examples
  - O'Reilly Online Learning
  - How to Contact Us
  - Acknowledgments
  - Acknowledgments from Mark Richards
  - Acknowledgments from Neal Ford
  - Acknowledgments from Pramod Sadalage
  - Acknowledgments from Zhamak Dehghani
- Chapter 1. What Happens When There Are No "Best Practices"?
  - Why "The Hard Parts"?
  - Giving Timeless Advice About Software Architecture
  - The Importance of Data in Architecture
  - Architectural Decision Records（アーキテクチャ決定記録
  - Architecture Fitness Functions（アーキテクチャ適応度関数
  - Using Fitness Functions
  - Architecture Versus Design: Keeping Definitions Simple
  - Introducing the Sysops Squad Saga
  - Nonticketing Workflow
  - Ticketing Workflow
  - A Bad Scenario
  - Sysops Squad Architectural Components
  - Sysops Squad Data Model
- Part I. Pulling Things Apart
  - Chapter 2. Discerning Coupling in Software Architecture
    - Architecture (Quantum | Quanta)（アーキテクチャ
    - Independently Deployable
    - High Functional Cohesion
    - High Static Coupling
    - Dynamic Quantum Coupling
    - Sysops Squad Saga: Understanding Quanta
  - Chapter 3. Architectural Modularity
    - Modularity Drivers
    - Maintainability
    - Testability
    - Deployability
    - Scalability
    - Availability/Fault Tolerance
    - Sysops Squad Saga: Creating a Business Case
  - Chapter 4. Architectural Decomposition
    - Is the Codebase Decomposable?
    - Afferent and Efferent Coupling（求心性結合と遠心性結合
    - Abstractness and Instability
    - Distance from the Main Sequence
    - Component-Based Decomposition
    - Tactical Forking（戦術的フォーク
    - Trade-Offs
    - Sysops Squad Saga: Choosing a Decomposition Approach
  - Chapter 5. Component-Based Decomposition Patterns
    - Identify and Size Components Pattern
    - Pattern Description
    - Fitness Functions for Governance
    - Sysops Squad Saga: Sizing Components
    - Gather Common Domain Components Pattern
    - Pattern Description
    - Fitness Functions for Governance
    - Sysops Squad Saga: Gathering Common Components
    - Flatten Components Pattern
    - Pattern Description
    - Fitness Functions for Governance
    - Sysops Squad Saga: Flattening Components
    - Determine Component Dependencies Pattern
    - Pattern Description
    - Fitness Functions for Governance
    - Sysops Squad Saga: Identifying Component Dependencies
    - Create Component Domains Pattern
    - Pattern Description
    - Fitness Functions for Governance
    - Sysops Squad Saga: Creating Component Domains
    - Create Domain Services Pattern
    - Pattern Description
    - Fitness Functions for Governance
    - Sysops Squad Saga: Creating Domain Services
    - Summary
  - Chapter 6. Pulling Apart Operational Data
    - Data Decomposition Drivers
    - Data Disintegrators（データを分ける要因
    - Data Integrators（データをまとめる要因
    - Sysops Squad Saga: Justifying Database Decomposition
    - Decomposing Monolithic Data
    - Step 1: Analyze Database and Create Data Domains
    - Step 2: Assign Tables to Data Domains
    - Step 3: Separate Database Connections to Data Domains
    - Step 4: Move Schemas to Separate Database Servers
    - Step 5: Switch Over to Independent Database Servers
    - Selecting a Database Type
    - Relational Databases
    - Key-Value Databases
    - Document Databases
    - Column Family Databases
    - Graph Databases
    - NewSQL Databases
    - Cloud Native Databases
    - Time-Series Databases
    - Sysops Squad Saga: Polyglot Databases
  - Chapter 7. Service Granularity
    - Granularity Disintegrators（粒度を細かくする要因
    - Service Scope and Function
    - Code Volatility
    - Scalability and Throughput
    - Fault Tolerance
    - Security
    - Extensibility
    - Granularity Integrators（粒度を粗くする要因
    - Database Transactions
    - Workflow and Choreography
    - Shared Code
    - Data Relationships
    - Finding the Right Balance
    - Sysops Squad Saga: Ticket Assignment Granularity
    - Sysops Squad Saga: Customer Registration Granularity
- Part II. Putting Things Back Together
  - Chapter 8. Reuse Patterns
    - Code Replication
    - When to Use
    - Shared Library
    - Dependency Management and Change Control
    - Versioning Strategies
    - When To Use
    - Shared Service
    - Change Risk
    - Performance
    - Scalability
    - Fault Tolerance
    - When to Use
    - Sidecars and Service Mesh
    - When to Use
    - Sysops Squad Saga: Common Infrastructure Logic
    - Code Reuse: When Does It Add Value?
    - Reuse via Platforms
    - Sysops Squad Saga: Shared Domain Functionality
  - Chapter 9. Data Ownership and Distributed Transactions
    - Assigning Data Ownership
    - Single Ownership Scenario
    - Common Ownership Scenario
    - Joint Ownership Scenario
    - Table Split Technique
    - Data Domain Technique
    - Delegate Technique（委譲テクニック
    - Service Consolidation Technique
    - Data Ownership Summary
    - Distributed Transactions
    - Eventual Consistency Patterns
    - Background Synchronization Pattern
    - Orchestrated Request-Based Pattern
    - Event-Based Pattern
    - Sysops Squad Saga: Data Ownership for Ticket Processing
  - Chapter 10. Distributed Data Access
    - Interservice Communication Pattern
    - Column Schema Replication Pattern
    - Replicated Caching Pattern（複製キャッシュパターン
    - Data Domain Pattern
    - Sysops Squad Saga: Data Access for Ticket Assignment
  - Chapter 11. Managing Distributed Workflows
    - Orchestration Communication Style
    - Choreography Communication Style
    - Workflow State Management
    - Trade-Offs Between Orchestration and Choreography
    - State Owner and Coupling
    - Sysops Squad Saga: Managing Workflows
  - Chapter 12. Transactional Sagas（第12章：トランザクションSaga
    - Transactional Saga Patterns
    - Epic Saga(sao) Pattern
    - Phone Tag Saga(sac) Pattern
    - Fairy Tale Saga(seo) Pattern
    - Time Travel Saga(sec) Pattern
    - Fantasy Fiction Saga(aao) Pattern
    - Horror Story(aac) Pattern
    - Parallel Saga(aeo) Pattern
    - Anthology Saga(aec) Pattern
    - State Management and Eventual Consistency
    - Saga State Machines
    - Techniques for Managing Sagas
    - Sysops Squad Saga: Atomic Transactions and Compensating Updates
  - Chapter 13. Contracts
    - Strict Versus Loose Contracts
    - Trade-Offs Between Strict and Loose Contracts
    - Contracts in Microservices
    - Stamp Coupling（スタンプ結合
    - Over-Coupling via Stamp Coupling
    - Bandwidth
    - Stamp Coupling for Workflow Management
    - Sysops Squad Saga: Managing Ticketing Contracts
  - Chapter 14. Managing Analytical Data
    - Previous Approaches
    - The Data Warehouse
    - The Data Lake
    - The Data Mesh
    - Definition of Data Mesh
    - Data Product Quantum
    - Data Mesh, Coupling, and Architecture Quantum
    - When to Use Data Mesh
    - Sysops Squad Saga: Data Mesh
  - Chapter 15. Build Your Own Trade-Off Analysis
    - Finding Entangled Dimensions
    - Coupling
    - Analyze Coupling Points
    - Assess Trade-Offs
    - Trade-Off Techniques
    - Qualitative Versus Quantative Analysis
    - MECE Lists
    - The "Out-of-Context" Trap
    - Model Relevant Domain Cases
    - Prefer Bottom Line over Overwhelming Evidence
    - Avoiding Snake Oil and Evangelism（インチキ商法
    - Sysops Squad Saga: Epilogue
- Appendix A. Concept and Term References
- Appendix B. Architecture Decision Record References
- Appendix C. Trade-Off References
- Index
- About the Authors
- Colophon

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 前書き
  - 本書で使う表記規則
  - コード例の使い方
  - O'Reilly Online Learning
  - 連絡方法
  - 謝辞
  - Mark Richardsからの謝辞
  - Neal Fordからの謝辞
  - Pramod Sadalageからの謝辞
  - Zhamak Dehghaniからの謝辞
- 第1章：「ベストプラクティス」がないとき何が起きるか
  - なぜ「ハードパーツ」なのか
  - ソフトウェアアーキテクチャについて時代を超えた助言をする
  - アーキテクチャにおけるデータの重要性
  - Architectural Decision Records）
  - Architecture Fitness Functions）
  - 適応度関数の使い方
  - アーキテクチャと設計：定義をシンプルに保つ
  - Sysops Squad Sagaの紹介
  - チケットを扱わないワークフロー
  - チケットを扱うワークフロー
  - 悪いシナリオ
  - Sysops Squadのアーキテクチャコンポーネント
  - Sysops Squadのデータモデル
- 第I部：ものを引き離す
  - 第2章：ソフトウェアアーキテクチャにおける結合を見分ける
    - Quantum | Quanta）
    - 独立してデプロイ可能であること
    - 高い機能的凝集度
    - 高い静的結合
    - 動的なQuantum結合
    - Sysops Squad Saga：Quantaを理解する
  - 第3章：アーキテクチャのモジュール性
    - モジュール化の推進要因
    - 保守性
    - テスト容易性
    - デプロイ容易性
    - スケーラビリティ
    - 可用性／障害耐性
    - Sysops Squad Saga：ビジネスケースを作る
  - 第4章：アーキテクチャの分解
    - コードベースは分解可能か
    - Afferent and Efferent Coupling）
    - 抽象度と不安定度
    - メインシーケンスからの距離
    - コンポーネントベースの分解
    - Tactical Forking）
    - トレードオフ
    - Sysops Squad Saga：分解アプローチを選ぶ
  - 第5章：コンポーネントベース分解パターン
    - コンポーネントを特定しサイズを決めるパターン
    - パターンの説明
    - ガバナンスのための適応度関数
    - Sysops Squad Saga：コンポーネントのサイズを決める
    - 共通のドメインコンポーネントを集めるパターン
    - パターンの説明
    - ガバナンスのための適応度関数
    - Sysops Squad Saga：共通コンポーネントを集める
    - コンポーネントを平坦化するパターン
    - パターンの説明
    - ガバナンスのための適応度関数
    - Sysops Squad Saga：コンポーネントを平坦化する
    - コンポーネント間の依存関係を決めるパターン
    - パターンの説明
    - ガバナンスのための適応度関数
    - Sysops Squad Saga：コンポーネント間の依存関係を特定する
    - コンポーネントドメインを作るパターン
    - パターンの説明
    - ガバナンスのための適応度関数
    - Sysops Squad Saga：コンポーネントドメインを作る
    - ドメインサービスを作るパターン
    - パターンの説明
    - ガバナンスのための適応度関数
    - Sysops Squad Saga：ドメインサービスを作る
    - まとめ
  - 第6章：運用データを引き離す
    - データ分解の推進要因
    - Data Disintegrators）
    - Data Integrators）
    - Sysops Squad Saga：データベース分解を正当化する
    - モノリシックなデータを分解する
    - ステップ1：データベースを分析しデータドメインを作る
    - ステップ2：テーブルをデータドメインに割り当てる
    - ステップ3：データドメインへのデータベース接続を分離する
    - ステップ4：スキーマを別々のデータベースサーバーへ移す
    - ステップ5：独立したデータベースサーバーへ切り替える
    - データベースの種類を選ぶ
    - リレーショナルデータベース
    - キーバリューデータベース
    - ドキュメントデータベース
    - カラムファミリーデータベース
    - グラフデータベース
    - NewSQLデータベース
    - クラウドネイティブデータベース
    - 時系列データベース
    - Sysops Squad Saga：ポリグロットデータベース
  - 第7章：サービス粒度
    - Granularity Disintegrators）
    - サービスの範囲と機能
    - コードの変動性
    - スケーラビリティとスループット
    - 障害耐性
    - セキュリティ
    - 拡張性
    - Granularity Integrators）
    - データベーストランザクション
    - ワークフローとコレオグラフィ
    - 共有コード
    - データの関係
    - 適切なバランスを見つける
    - Sysops Squad Saga：チケット割り当ての粒度
    - Sysops Squad Saga：顧客登録の粒度
- 第II部：ものを再び組み合わせる
  - 第8章：再利用パターン
    - コード複製
    - 使うべきとき
    - 共有ライブラリ
    - 依存関係管理と変更管理
    - バージョニング戦略
    - 使うべきとき
    - 共有サービス
    - 変更リスク
    - パフォーマンス
    - スケーラビリティ
    - 障害耐性
    - 使うべきとき
    - サイドカーとサービスメッシュ
    - 使うべきとき
    - Sysops Squad Saga：共通のインフラストラクチャロジック
    - コード再利用：いつ価値をもたらすか
    - プラットフォームによる再利用
    - Sysops Squad Saga：共有されるドメイン機能
  - 第9章：データ所有権と分散トランザクション
    - データ所有権を割り当てる
    - 単独所有シナリオ
    - 共通所有シナリオ
    - 共同所有シナリオ
    - テーブル分割テクニック
    - データドメインテクニック
    - Delegate Technique）
    - サービス統合テクニック
    - データ所有権のまとめ
    - 分散トランザクション
    - 結果整合性パターン
    - バックグラウンド同期パターン
    - オーケストレーションされたリクエストベースのパターン
    - イベントベースのパターン
    - Sysops Squad Saga：チケット処理のためのデータ所有権
  - 第10章：分散データアクセス
    - サービス間通信パターン
    - カラムスキーマ複製パターン
    - Replicated Caching Pattern）
    - データドメインパターン
    - Sysops Squad Saga：チケット割り当てのためのデータアクセス
  - 第11章：分散ワークフローの管理
    - オーケストレーション通信スタイル
    - コレオグラフィ通信スタイル
    - ワークフロー状態管理
    - オーケストレーションとコレオグラフィのトレードオフ
    - 状態の所有者と結合
    - Sysops Squad Saga：ワークフローを管理する
  - Transactional Sagas）
    - トランザクションSagaパターン
    - Epic Saga(sao)パターン
    - Phone Tag Saga(sac)パターン
    - Fairy Tale Saga(seo)パターン
    - Time Travel Saga(sec)パターン
    - Fantasy Fiction Saga(aao)パターン
    - Horror Story(aac)パターン
    - Parallel Saga(aeo)パターン
    - Anthology Saga(aec)パターン
    - 状態管理と結果整合性
    - Sagaステートマシン
    - Sagaを管理するテクニック
    - Sysops Squad Saga：アトミックトランザクションと補償更新
  - 第13章：契約
    - 厳格な契約と緩やかな契約
    - 厳格な契約と緩やかな契約のトレードオフ
    - マイクロサービスにおける契約
    - Stamp Coupling）
    - スタンプ結合による過剰な結合
    - 帯域幅
    - ワークフロー管理のためのスタンプ結合
    - Sysops Squad Saga：チケット処理の契約を管理する
  - 第14章：分析データの管理
    - 従来のアプローチ
    - データウェアハウス
    - データレイク
    - データメッシュ
    - データメッシュの定義
    - データプロダクトQuantum
    - データメッシュ、結合、アーキテクチャQuantum
    - データメッシュを使うべきとき
    - Sysops Squad Saga：データメッシュ
  - 第15章：自分でトレードオフ分析を作る
    - 絡み合った次元を見つける
    - 結合
    - 結合ポイントを分析する
    - トレードオフを評価する
    - トレードオフのテクニック
    - 定性分析と定量分析
    - MECEリスト
    - 「文脈外」の罠
    - 関連するドメインケースをモデル化する
    - 圧倒的な証拠より結論を優先する
    - Snake Oil）と布教を避ける
    - Sysops Squad Saga：エピローグ
- 付録A：概念と用語の参照先
- 付録B：アーキテクチャ決定記録の参照先
- 付録C：トレードオフの参照先
- 索引
- 著者について
- 奥付

### 注記

注記: 印刷版の Table of Contents では節の下位区分（小節）のインデントは区別されていないため、節見出しを章の直下に平らに並べた。Preface 配下の小見出しと巻末の About the Authors / Colophon は電子書籍版の目次による。見出し中の "Quantative" は原文の表記のままである。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### 前書き

（未確認）

### 第1章：「ベストプラクティス」がないとき何が起きるか

（未確認）

### 第I部：ものを引き離す

（未確認）

### 第II部：ものを再び組み合わせる

（未確認）

### 付録A：概念と用語の参照先

（未確認）

### 付録B：アーキテクチャ決定記録の参照先

（未確認）

### 付録C：トレードオフの参照先

（未確認）

### 索引

（未確認）

### 著者について

（未確認）

### 奥付

（未確認）
