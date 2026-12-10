---
id: learning-domain-driven-design
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Learning Domain-Driven Design: Aligning Software Architecture and Business Strategy"
    authors: ["Vlad Khononov"]
    publisher: "O'Reilly Media"
    year: 2021
    reference: true
    formats:
      - format: print
        isbn: "9781098100131"
      - format: ebook
        isbn: "9781098100087"
  - lang: ja
    edition: null
    based_on_edition: unknown
    title: "ドメイン駆動設計をはじめよう ―ソフトウェアの実装と事業戦略を結びつける実践技法"
    authors: ["Vlad Khononov"]
    publisher: "オライリー・ジャパン"
    year: 2024
    reference: false
    formats:
      - format: print
        isbn: "9784814400737"
---

# Learning Domain-Driven Design

## 概要

複雑なビジネス領域を扱うソフトウェアを設計する開発者が、 ドメイン分析、ユビキタス言語、境界づけられたコンテキスト、戦略的・戦術的設計などを通じて、 ビジネスモデルとソフトウェア構造を対応させる方法を学ぶ本。

## 判定

ユビキタス言語、境界づけられたコンテキスト、戦略的設計の実践入門として採用した（2026-11-19 判定）。

## 書誌メモ

電子版はVitalSourceが eTextbook ISBN として明示するものとした。電子版ISBNが複数あり形式対応は未確認：9781098100100、9781098100094、9781098100124。
日本語版は全訳であることは確認できたが、英語版の何版かの明示は未確認のため、翻訳元は unknown とした（日本語版刊行時点で英語版は第1版のみ）。
LCCN 2022-439526は二次情報のみで未確認。Open Library Work OL25321896W。OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.oreilly.com/library/view/learning-domain-driven-design/9781098100124/
目次の出典: https://www.shroffpublishers.com/index.php?dispatch=attachments.getfile&attachment_id=1579

## 目次 (en)

英語版第1版（O'Reilly、2021年）の目次。出典は Shroff Publishers（O'Reilly のインド版元／取次）配布の目次 PDF で、版は O'Reilly 書籍ページで確認した。

- Foreword
- Preface
- Introduction
- Part I. Strategic Design
  - 1. Analyzing Business Domains
    - What Is a Business Domain?
    - What Is a Subdomain?
    - Types of Subdomains
    - Comparing Subdomains
    - Identifying Subdomain Boundaries
    - Domain Analysis Examples
    - Gigmaster
    - BusVNext
    - Who Are the Domain Experts?
    - Conclusion
    - Exercises
  - 2. Discovering Domain Knowledge
    - Business Problems
    - Knowledge Discovery
    - Communication
    - What Is a Ubiquitous Language?
    - Language of the Business
    - Scenarios
    - Consistency
    - Model of the Business Domain
    - What Is a Model?
    - Effective Modeling
    - Modeling the Business Domain
    - Continuous Effort
    - Tools
    - Challenges
    - Conclusion
    - Exercises
  - 3. Managing Domain Complexity
    - Inconsistent Models
    - What Is a Bounded Context?
    - Model Boundaries
    - Ubiquitous Language Refined
    - Scope of a Bounded Context
    - Bounded Contexts Versus Subdomains
    - Subdomains
    - Bounded Contexts
    - The Interplay Between Subdomains and Bounded Contexts
    - Boundaries
    - Physical Boundaries
    - Ownership Boundaries
    - Bounded Contexts in Real Life
    - Semantic Domains
    - Science
    - Buying a Refrigerator
    - Conclusion
    - Exercises
  - 4. Integrating Bounded Contexts
    - Cooperation
    - Partnership
    - Shared Kernel
    - Customer–Supplier
    - Conformist
    - Anticorruption Layer
    - Open-Host Service
    - Separate Ways
    - Communication Issues
    - Generic Subdomains
    - Model Differences
    - Context Map
    - Maintenance
    - Limitations
    - Conclusion
    - Exercises
- Part II. Tactical Design
  - 5. Implementing Simple Business Logic
    - Transaction Script
    - Implementation
    - It’s Not That Easy!
    - When to Use Transaction Script
    - Active Record
    - Implementation
    - When to Use Active Record
    - Be Pragmatic
    - Conclusion
    - Exercises
  - 6. Tackling Complex Business Logic
    - History
    - Domain Model
    - Implementation
    - Building Blocks
    - Managing Complexity
    - Conclusion
    - Exercises
  - 7. Modeling the Dimension of Time
    - Event Sourcing
    - Search
    - Analysis
    - Source of Truth
    - Event Store
    - Event-Sourced Domain Model
    - Advantages
    - Disadvantages
    - Frequently Asked Questions
    - Performance
    - Deleting Data
    - Why Can’t I Just…?
    - Conclusion
    - Exercises
  - 8. Architectural Patterns
    - Business Logic Versus Architectural Patterns
    - Layered Architecture
    - Presentation Layer
    - Business Logic Layer
    - Data Access Layer
    - Communication Between Layers
    - Variation
    - When to Use Layered Architecture
    - Ports & Adapters
    - Terminology
    - Dependency Inversion Principle
    - Integration of Infrastructural Components
    - Variants
    - When to Use Ports & Adapters
    - Command-Query Responsibility Segregation
    - Polyglot Modeling
    - Implementation
    - Projecting Read Models
    - Challenges
    - Model Segregation
    - When to Use CQRS
    - Scope
    - Conclusion
    - Exercises
  - 9. Communication Patterns
    - Model Translation
    - Stateless Model Translation
    - Stateful Model Translation
    - Integrating Aggregates
    - Outbox
    - Saga
    - Process Manager
    - Conclusion
    - Exercises
- Part III. Applying Domain-Driven Design in Practice
  - 10. Design Heuristics
    - Heuristic
    - Bounded Contexts
    - Business Logic Implementation Patterns
    - Architectural Patterns
    - Testing Strategy
    - Testing Pyramid
    - Testing Diamond
    - Reversed Testing Pyramid
    - Tactical Design Decision Tree
    - Conclusion
    - Exercises
  - 11. Evolving Design Decisions
    - Changes in Domains
    - Core to Generic
    - Generic to Core
    - Supporting to Generic
    - Supporting to Core
    - Core to Supporting
    - Generic to Supporting
    - Strategic Design Concerns
    - Tactical Design Concerns
    - Transaction Script to Active Record
    - Active Record to Domain Model
    - Domain Model to Event-Sourced Domain Model
    - Generating Past Transitions
    - Modeling Migration Events
    - Organizational Changes
    - Partnership to Customer–Supplier
    - Customer–Supplier to Separate Ways
    - Domain Knowledge
    - Growth
    - Subdomains
    - Bounded Contexts
    - Aggregates
    - Conclusion
    - Exercises
  - 12. EventStorming
    - What Is EventStorming?
    - Who Should Participate in EventStorming?
    - What Do You Need for EventStorming?
    - The EventStorming Process
    - Step 1: Unstructured Exploration
    - Step 2: Timelines
    - Step 3: Pain Points
    - Step 4: Pivotal Events
    - Step 5: Commands
    - Step 6: Policies
    - Step 7: Read Models
    - Step 8: External Systems
    - Step 9: Aggregates
    - Step 10: Bounded Contexts
    - Variants
    - When to Use EventStorming
    - Facilitation Tips
    - Watch the Dynamics
    - Remote EventStorming
    - Conclusion
    - Exercises
  - 13. Domain-Driven Design in the Real World
    - Strategic Analysis
    - Understand the Business Domain
    - Explore the Current Design
    - Modernization Strategy
    - Strategic Modernization
    - Tactical Modernization
    - Cultivate a Ubiquitous Language
    - Pragmatic Domain-Driven Design
    - Selling Domain-Driven Design
    - Undercover Domain-Driven Design
    - Conclusion
    - Exercises
- Part IV. Relationships to Other Methodologies and Patterns
  - 14. Microservices
    - What Is a Service?
    - What Is a Microservice?
    - Method as a Service: Perfect Microservices?
    - Design Goal
    - System Complexity
    - Microservices as Deep Services
    - Microservices as Deep Modules
    - Domain-Driven Design and Microservices’ Boundaries
    - Bounded Contexts
    - Aggregates
    - Subdomains
    - Compressing Microservices’ Public Interfaces
    - Open-Host Service
    - Anticorruption Layer
    - Conclusion
    - Exercises
  - 15. Event-Driven Architecture
    - Event-Driven Architecture
    - Events
    - Events, Commands, and Messages
    - Structure
    - Types of Events
    - Designing Event-Driven Integration
    - Distributed Big Ball of Mud
    - Temporal Coupling
    - Functional Coupling
    - Implementation Coupling
    - Refactoring the Event-Driven Integration
    - Event-Driven Design Heuristics
    - Conclusion
    - Exercises
  - 16. Data Mesh
    - Analytical Data Model Versus Transactional Data Model
    - Fact Table
    - Dimension Table
    - Analytical Models
    - Analytical Data Management Platforms
    - Data Warehouse
    - Data Lake
    - Challenges of Data Warehouse and Data Lake Architectures
    - Data Mesh
    - Decompose Data Around Domains
    - Data as a Product
    - Enable Autonomy
    - Build an Ecosystem
    - Combining Data Mesh and Domain-Driven Design
    - Conclusion
    - Exercises
- Closing Words
- A. Applying DDD: A Case Study
- B. Answers to Exercise Questions
- References
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 推薦の言葉
- まえがき
- はじめに
- 第I部：戦略的設計
  - 第1章：ビジネスドメインを分析する
    - ビジネスドメインとは何か
    - サブドメインとは何か
    - サブドメインの種類
    - サブドメインを比較する
    - サブドメインの境界を特定する
    - ドメイン分析の例
    - Gigmaster
    - BusVNext
    - ドメインエキスパートとは誰か
    - まとめ
    - 演習問題
  - 第2章：ドメイン知識を発見する
    - ビジネスの課題
    - 知識の発見
    - コミュニケーション
    - ユビキタス言語とは何か
    - ビジネスの言語
    - シナリオ
    - 一貫性
    - ビジネスドメインのモデル
    - モデルとは何か
    - 効果的なモデリング
    - ビジネスドメインをモデリングする
    - 継続的な取り組み
    - ツール
    - 課題
    - まとめ
    - 演習問題
  - 第3章：ドメインの複雑さに対処する
    - 一貫性のないモデル
    - 境界づけられたコンテキストとは何か
    - モデルの境界
    - 洗練されたユビキタス言語
    - 境界づけられたコンテキストの範囲
    - 境界づけられたコンテキストとサブドメインの対比
    - サブドメイン
    - 境界づけられたコンテキスト
    - サブドメインと境界づけられたコンテキストの相互作用
    - 境界
    - 物理的な境界
    - 所有権の境界
    - 現実における境界づけられたコンテキスト
    - 意味的なドメイン
    - 科学
    - 冷蔵庫を買うこと
    - まとめ
    - 演習問題
  - 第4章：境界づけられたコンテキストを統合する
    - 協力
    - パートナーシップ
    - 共有カーネル
    - 顧客／供給者
    - 順応者
    - 腐敗防止層
    - 公開ホストサービス
    - 別々の道
    - コミュニケーション上の問題
    - 汎用サブドメイン
    - モデルの違い
    - コンテキストマップ
    - 保守
    - 制約
    - まとめ
    - 演習問題
- 第II部：戦術的設計
  - 第5章：単純なビジネスロジックを実装する
    - トランザクションスクリプト
    - 実装
    - そう簡単ではない！
    - トランザクションスクリプトを使うべきとき
    - アクティブレコード (Active Record)
    - 実装
    - アクティブレコード (Active Record)を使うべきとき
    - 実践的であれ
    - まとめ
    - 演習問題
  - 第6章：複雑なビジネスロジックに取り組む
    - 歴史
    - ドメインモデル
    - 実装
    - 構成要素
    - 複雑さに対処する
    - まとめ
    - 演習問題
  - 第7章：時間の次元をモデリングする
    - イベントソーシング (Event Sourcing)
    - 検索
    - 分析
    - 信頼できる情報源 (Source of Truth)
    - イベントストア (Event Store)
    - イベントソーシングによるドメインモデル
    - 利点
    - 欠点
    - よくある質問
    - 性能
    - データの削除
    - なぜ単に……できないのか？
    - まとめ
    - 演習問題
  - 第8章：アーキテクチャパターン
    - ビジネスロジックとアーキテクチャパターンの対比
    - レイヤードアーキテクチャ
    - プレゼンテーション層
    - ビジネスロジック層
    - データアクセス層
    - 層間のコミュニケーション
    - バリエーション
    - レイヤードアーキテクチャを使うべきとき
    - ポートとアダプター (Ports & Adapters)
    - 用語
    - 依存性逆転の原則
    - インフラストラクチャコンポーネントの統合
    - 派生形
    - ポートとアダプター (Ports & Adapters)を使うべきとき
    - コマンド・クエリ責務分離 (Command-Query Responsibility Segregation)
    - ポリグロットモデリング (Polyglot Modeling)
    - 実装
    - リードモデルの射影
    - 課題
    - モデルの分離
    - CQRSを使うべきとき
    - 範囲
    - まとめ
    - 演習問題
  - 第9章：コミュニケーションパターン
    - モデルの変換
    - ステートレスなモデルの変換
    - ステートフルなモデルの変換
    - 集約の統合
    - アウトボックス (Outbox)
    - サーガ (Saga)
    - プロセスマネージャー (Process Manager)
    - まとめ
    - 演習問題
- 第III部：実践におけるドメイン駆動設計の適用
  - 第10章：設計のヒューリスティクス
    - ヒューリスティクス
    - 境界づけられたコンテキスト
    - ビジネスロジックの実装パターン
    - アーキテクチャパターン
    - テスト戦略
    - テストピラミッド
    - テストダイヤモンド (Testing Diamond)
    - 逆転したテストピラミッド
    - 戦術的設計の決定木
    - まとめ
    - 演習問題
  - 第11章：設計判断を進化させる
    - ドメインにおける変化
    - 中核から汎用へ
    - 汎用から中核へ
    - 支援から汎用へ
    - 支援から中核へ
    - 中核から支援へ
    - 汎用から支援へ
    - 戦略的設計に関する関心事
    - 戦術的設計に関する関心事
    - トランザクションスクリプトからアクティブレコード (Active Record)へ
    - アクティブレコード (Active Record)からドメインモデルへ
    - ドメインモデルからイベントソーシングによるドメインモデルへ
    - 過去の遷移を生成する
    - 移行イベントのモデリング
    - 組織の変化
    - パートナーシップから顧客／供給者へ
    - 顧客／供給者から別々の道へ
    - ドメイン知識
    - 成長
    - サブドメイン
    - 境界づけられたコンテキスト
    - 集約
    - まとめ
    - 演習問題
  - 第12章：EventStorming
    - EventStormingとは何か
    - EventStormingには誰が参加すべきか
    - EventStormingには何が必要か
    - EventStormingのプロセス
    - ステップ1：構造化されていない探索
    - ステップ2：タイムライン
    - ステップ3：ペインポイント
    - ステップ4：転換点となるイベント
    - ステップ5：コマンド
    - ステップ6：ポリシー
    - ステップ7：リードモデル
    - ステップ8：外部システム
    - ステップ9：集約
    - ステップ10：境界づけられたコンテキスト
    - 派生形
    - EventStormingを使うべきとき
    - ファシリテーションのコツ
    - ダイナミクスに注意する
    - リモートでのEventStorming
    - まとめ
    - 演習問題
  - 第13章：現実世界におけるドメイン駆動設計
    - 戦略的分析
    - ビジネスドメインを理解する
    - 現在の設計を調査する
    - 近代化戦略
    - 戦略的な近代化
    - 戦術的な近代化
    - ユビキタス言語を育てる
    - 実践的なドメイン駆動設計
    - ドメイン駆動設計を売り込む
    - こっそり行うドメイン駆動設計
    - まとめ
    - 演習問題
- 第IV部：他の方法論やパターンとの関係
  - 第14章：マイクロサービス
    - サービスとは何か
    - マイクロサービスとは何か
    - サービスとしてのメソッド：完璧なマイクロサービスか？
    - 設計目標
    - システムの複雑さ
    - 深いサービスとしてのマイクロサービス
    - 深いモジュールとしてのマイクロサービス
    - ドメイン駆動設計とマイクロサービスの境界
    - 境界づけられたコンテキスト
    - 集約
    - サブドメイン
    - マイクロサービスの公開インターフェースを圧縮する
    - 公開ホストサービス
    - 腐敗防止層
    - まとめ
    - 演習問題
  - 第15章：イベント駆動アーキテクチャ
    - イベント駆動アーキテクチャ
    - イベント
    - イベント、コマンド、メッセージ
    - 構造
    - イベントの種類
    - イベント駆動の統合を設計する
    - 分散した大きな泥団子 (Distributed Big Ball of Mud)
    - 時間的な結合
    - 機能的な結合
    - 実装上の結合
    - イベント駆動の統合をリファクタリングする
    - イベント駆動設計のヒューリスティクス
    - まとめ
    - 演習問題
  - 第16章：データメッシュ (Data Mesh)
    - 分析用データモデルとトランザクション用データモデルの対比
    - ファクトテーブル
    - ディメンションテーブル
    - 分析用モデル
    - 分析用データ管理プラットフォーム
    - データウェアハウス
    - データレイク
    - データウェアハウスとデータレイクのアーキテクチャの課題
    - データメッシュ (Data Mesh)
    - ドメインを中心にデータを分解する
    - プロダクトとしてのデータ
    - 自律性を可能にする
    - エコシステムを構築する
    - データメッシュ (Data Mesh)とドメイン駆動設計を組み合わせる
    - まとめ
    - 演習問題
- 結びの言葉
- 付録A：DDDの適用：ケーススタディ
- 付録B：演習問題の解答
- 参考文献
- 索引

### 注記

注記: 目次 PDF から取り出したテキストでは節（section）と小節（subsection）のインデント差が失われるため、章配下の見出しはすべて章の1段下に並べた。節／小節の区別は未確認。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。


### 推薦の言葉

（未確認）

### まえがき

（未確認）

### はじめに

（未確認）

### 第I部：戦略的設計

サブドメインを中核・汎用・支援に分類して投資を配分し、ユビキタス言語で知識を共有する。サブドメインは発見し境界は設計して、統合は関係パターンで明示する。

### 第II部：戦術的設計

業務ロジックを複雑さに応じて4段階のパターンから選び、集約は強い整合性が要る範囲に絞る。アーキテクチャパターンも複雑さに合わせて使い分ける。

### 第III部：実践におけるドメイン駆動設計の適用

判断をヒューリスティクスとデシジョンツリーに寄せ、分類と境界は遷移するものとして扱う。EventStormingで発見し、既存環境へは段階的に導入する。

### 第IV部：他の方法論やパターンとの関係

（未確認）

### 結びの言葉

（未確認）

### 付録A：DDDの適用：ケーススタディ

（未確認）

### 付録B：演習問題の解答

（未確認）

### 参考文献

（未確認）

### 索引

（未確認）
