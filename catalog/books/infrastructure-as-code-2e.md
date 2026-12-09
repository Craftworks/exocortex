---
id: infrastructure-as-code-2e
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 2
    title: "Infrastructure as Code: Dynamic Systems for the Cloud Age"
    authors: ["Kief Morris"]
    publisher: "O'Reilly Media"
    year: 2021
    reference: true
    formats:
      - format: print
        isbn: "9781098114671"
      - format: ebook
        isbn: "9781098114626"
  - lang: ja
    edition: null
    based_on_edition: 1
    title: "Infrastructure as Code ―クラウドにおけるサーバ管理の原則とプラクティス"
    authors: ["Kief Morris"]
    publisher: "オライリー・ジャパン"
    year: 2017
    reference: false
    formats:
      - format: print
        isbn: "9784873117966"
---

# Infrastructure as Code: Dynamic Systems for the Cloud Age (2nd Edition)

## 概要

インフラをコードで定義する際の原則とパターン（宣言的定義、冪等性、環境の再現性、変更の検証）を説く本。

## 判定

インフラをコードで定義する際の原則とパターンの本として採用した（2026-11-19 判定）。

## 書誌メモ

英語版は紙が2021年、オンライン公開は2020年。電子版はEPUBのISBNとした。電子版ISBNが複数あり形式対応は未確認：9781098114664。
日本語紙書籍は英語第1版の翻訳で、第2版とは内容が異なるため混同防止として載せた。第2版の日本語版はAI翻訳オンライン版『コードとしてのインフラ、第2版』（O'Reilly、2025年、ISBN 9798341635517）のみ確認できており、editions には載せていない。
Open Library OL29522844M、Work OL21697518W。LCCN・OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.oreilly.com/library/view/infrastructure-as-code/9781098114664/
目次の出典: https://www.shroffpublishers.com/index.php?dispatch=attachments.getfile&attachment_id=1328

## 目次 (en)

英語第2版（O'Reilly, 2021）の目次。出典は Table of Contents（Shroff Publishers 配布の目次PDF）で、章タイトルは O'Reilly 公式プレビューとも照合した。

- Preface
- Part I. Foundations
  - 1. What Is Infrastructure as Code?
    - From the Iron Age to the Cloud Age
    - Infrastructure as Code
    - Benefits of Infrastructure as Code
    - Use Infrastructure as Code to Optimize for Change
    - Objection: “We don’t make changes often enough to justify automating them”
    - Objection: “We should build first and automate later”
    - Objection: “We must choose between speed and quality”
    - The Four Key Metrics
    - Three Core Practices for Infrastructure as Code
    - Core Practice: Define Everything as Code
    - Core Practice: Continuously Test and Deliver All Work in Progress
    - Core Practice: Build Small, Simple Pieces That You Can Change Independently
    - Conclusion
  - 2. Principles of Cloud Age Infrastructure
    - Principle: Assume Systems Are Unreliable
    - Principle: Make Everything Reproducible
    - Pitfall: Snowflake Systems
    - Principle: Create Disposable Things
    - Principle: Minimize Variation
    - Configuration Drift
    - Principle: Ensure That You Can Repeat Any Process
    - Conclusion
  - 3. Infrastructure Platforms
    - The Parts of an Infrastructure System
    - Infrastructure Platforms
    - Infrastructure Resources
    - Compute Resources
    - Storage Resources
    - Network Resources
    - Conclusion
  - 4. Core Practice: Define Everything as Code
    - Why You Should Define Your Infrastructure as Code
    - What You Can Define as Code
    - Choose Tools with Externalized Configuration
    - Manage Your Code in a Version Control System
    - Infrastructure Coding Languages
    - Infrastructure Scripting
    - Declarative Infrastructure Languages
    - Programmable, Imperative Infrastructure Languages
    - Declarative Versus Imperative Languages for Infrastructure
    - Domain-Specific Infrastructure Languages
    - General-Purpose Languages Versus DSLs for Infrastructure
    - Implementation Principles for Defining Infrastructure as Code
    - Separate Declarative and Imperative Code
    - Treat Infrastructure Code Like Real Code
    - Conclusion
- Part II. Working with Infrastructure Stacks
  - 5. Building Infrastructure Stacks as Code
    - What Is an Infrastructure Stack?
    - Stack Code
    - Stack Instance
    - Configuring Servers in a Stack
    - Low-Level Infrastructure Languages
    - High-Level Infrastructure Languages
    - Patterns and Antipatterns for Structuring Stacks
    - Antipattern: Monolithic Stack
    - Pattern: Application Group Stack
    - Pattern: Service Stack
    - Pattern: Micro Stack
    - Conclusion
  - 6. Building Environments with Stacks
    - What Environments Are All About
    - Delivery Environments
    - Multiple Production Environments
    - Environments, Consistency, and Configuration
    - Patterns for Building Environments
    - Antipattern: Multiple-Environment Stack
    - Antipattern: Copy-Paste Environments
    - Pattern: Reusable Stack
    - Building Environments with Multiple Stacks
    - Conclusion
  - 7. Configuring Stack Instances
    - Using Stack Parameters to Create Unique Identifiers
    - Example Stack Parameters
    - Patterns for Configuring Stacks
    - Antipattern: Manual Stack Parameters
    - Pattern: Stack Environment Variables
    - Pattern: Scripted Parameters
    - Pattern: Stack Configuration Files
    - Pattern: Wrapper Stack
    - Pattern: Pipeline Stack Parameters
    - Pattern: Stack Parameter Registry
    - Configuration Registry
    - Implementing a Configuration Registry
    - Single or Multiple Configuration Registries
    - Handling Secrets as Parameters
    - Encrypting Secrets
    - Secretless Authorization
    - Injecting Secrets at Runtime
    - Disposable Secrets
    - Conclusion
  - 8. Core Practice: Continuously Test and Deliver
    - Why Continuously Test Infrastructure Code?
    - What Continuous Testing Means
    - What Should We Test with Infrastructure?
    - Challenges with Testing Infrastructure Code
    - Challenge: Tests for Declarative Code Often Have Low Value
    - Challenge: Testing Infrastructure Code Is Slow
    - Challenge: Dependencies Complicate Testing Infrastructure
    - Progressive Testing
    - Test Pyramid
    - Swiss Cheese Testing Model
    - Infrastructure Delivery Pipelines
    - Pipeline Stages
    - Scope of Components Tested in a Stage
    - Scope of Dependencies Used for a Stage
    - Platform Elements Needed for a Stage
    - Delivery Pipeline Software and Services
    - Testing in Production
    - What You Can’t Replicate Outside Production
    - Managing the Risks of Testing in Production
    - Conclusion
  - 9. Testing Infrastructure Stacks
    - Example Infrastructure
    - The Example Stack
    - Pipeline for the Example Stack
    - Offline Testing Stages for Stacks
    - Syntax Checking
    - Offline Static Code Analysis
    - Static Code Analysis with API
    - Testing with a Mock API
    - Online Testing Stages for Stacks
    - Preview: Seeing What Changes Will Be Made
    - Verification: Making Assertions About Infrastructure Resources
    - Outcomes: Proving Infrastructure Works Correctly
    - Using Test Fixtures to Handle Dependencies
    - Test Doubles for Upstream Dependencies
    - Test Fixtures for Downstream Dependencies
    - Refactor Components So They Can Be Isolated
    - Life Cycle Patterns for Test Instances of Stacks
    - Pattern: Persistent Test Stack
    - Pattern: Ephemeral Test Stack
    - Antipattern: Dual Persistent and Ephemeral Stack Stages
    - Pattern: Periodic Stack Rebuild
    - Pattern: Continuous Stack Reset
    - Test Orchestration
    - Support Local Testing
    - Avoid Tight Coupling with Pipeline Tools
    - Test Orchestration Tools
    - Conclusion
- Part III. Working with Servers and Other Application Runtime Platforms
  - 10. Application Runtimes
    - Cloud Native and Application-Driven Infrastructure
    - Application Runtime Targets
    - Deployable Parts of an Application
    - Deployment Packages
    - Deploying Applications to Servers
    - Packaging Applications in Containers
    - Deploying Applications to Server Clusters
    - Deploying Applications to Application Clusters
    - Packages for Deploying Applications to Clusters
    - Deploying FaaS Serverless Applications
    - Application Data
    - Data Schemas and Structures
    - Cloud Native Application Storage Infrastructure
    - Application Connectivity
    - Service Discovery
    - Conclusion
  - 11. Building Servers as Code
    - What’s on a Server
    - Where Things Come From
    - Server Configuration Code
    - Server Configuration Code Modules
    - Designing Server Configuration Code Modules
    - Versioning and Promoting Server Code
    - Server Roles
    - Testing Server Code
    - Progressively Testing Server Code
    - What to Test with Server Code
    - How to Test Server Code
    - Creating a New Server Instance
    - Hand-Building a New Server Instance
    - Using a Script to Create a Server
    - Using a Stack Management Tool to Create a Server
    - Configuring the Platform to Automatically Create Servers
    - Using a Networked Provisioning Tool to Build a Server
    - Prebuilding Servers
    - Hot-Cloning a Server
    - Using a Server Snapshot
    - Creating a Clean Server Image
    - Configuring a New Server Instance
    - Frying a Server Instance
    - Baking Server Images
    - Combining Baking and Frying
    - Applying Server Configuration When Creating a Server
    - Conclusion
  - 12. Managing Changes to Servers
    - Change Management Patterns: When to Apply Changes
    - Antipattern: Apply On Change
    - Pattern: Continuous Configuration Synchronization
    - Pattern: Immutable Server
    - How to Apply Server Configuration Code
    - Pattern: Push Server Configuration
    - Pattern: Pull Server Configuration
    - Other Server Life Cycle Events
    - Stopping and Restarting a Server Instance
    - Replacing a Server Instance
    - Recovering a Failed Server
    - Conclusion
  - 13. Server Images as Code
    - Building a Server Image
    - Why Build a Server Image?
    - How to Build a Server Image
    - Tools for Building Server Images
    - Online Image Building Process
    - Offline Image Building Process
    - Origin Content for a Server Image
    - Building from a Stock Server Image
    - Building a Server Image from Scratch
    - Provenance of a Server Image and its Content
    - Changing a Server Image
    - Reheating or Baking a Fresh Image
    - Versioning a Server Image
    - Updating Server Instances When an Image Changes
    - Providing and Using a Server Image Across Teams
    - Handling Major Changes to an Image
    - Using a Pipeline to Test and Deliver a Server Image
    - Build Stage for a Server Image
    - Test Stage for a Server Image
    - Delivery Stages for a Server Image
    - Using Multiple Server Images
    - Server Images for Different Infrastructure Platforms
    - Server Images for Different Operating Systems
    - Server Images for Different Hardware Architectures
    - Server Images for Different Roles
    - Layering Server Images
    - Sharing Code Across Server Images
    - Conclusion
  - 14. Building Clusters as Code
    - Application Cluster Solutions
    - Cluster as a Service
    - Packaged Cluster Distribution
    - Stack Topologies for Application Clusters
    - Monolithic Stack Using Cluster as a Service
    - Monolithic Stack for a Packaged Cluster Solution
    - Pipeline for a Monolithic Application Cluster Stack
    - Example of Multiple Stacks for a Cluster
    - Sharing Strategies for Application Clusters
    - One Big Cluster for Everything
    - Separate Clusters for Delivery Stages
    - Clusters for Governance
    - Clusters for Teams
    - Service Mesh
    - Infrastructure for FaaS Serverless
    - Conclusion
- Part IV. Designing Infrastructure
  - 15. Core Practice: Small, Simple Pieces
    - Designing for Modularity
    - Characteristics of Well-Designed Components
    - Rules for Designing Components
    - Use Testing to Drive Design Decisions
    - Modularizing Infrastructure
    - Stack Components Versus Stacks as Components
    - Using a Server in a Stack
    - Drawing Boundaries Between Components
    - Align Boundaries with Natural Change Patterns
    - Align Boundaries with Component Life Cycles
    - Align Boundaries with Organizational Structures
    - Create Boundaries That Support Resilience
    - Create Boundaries That Support Scaling
    - Align Boundaries to Security and Governance Concerns
    - Conclusion
  - 16. Building Stacks from Components
    - Infrastructure Languages for Stack Components
    - Reuse Declarative Code with Modules
    - Dynamically Create Stack Elements with Libraries
    - Patterns for Stack Components
    - Pattern: Facade Module
    - Antipattern: Obfuscation Module
    - Antipattern: Unshared Module
    - Pattern: Bundle Module
    - Antipattern: Spaghetti Module
    - Pattern: Infrastructure Domain Entity
    - Building an Abstraction Layer
    - Conclusion
  - 17. Using Stacks as Components
    - Discovering Dependencies Across Stacks
    - Pattern: Resource Matching
    - Pattern: Stack Data Lookup
    - Pattern: Integration Registry Lookup
    - Dependency Injection
    - Conclusion
- Part V. Delivering Infrastructure
  - 18. Organizing Infrastructure Code
    - Organizing Projects and Repositories
    - One Repository, or Many?
    - One Repository for Everything
    - A Separate Repository for Each Project (Microrepo)
    - Multiple Repositories with Multiple Projects
    - Organizing Different Types of Code
    - Project Support Files
    - Cross-Project Tests
    - Dedicated Integration Test Projects
    - Organize Code by Domain Concept
    - Organizing Configuration Value Files
    - Managing Infrastructure and Application Code
    - Delivering Infrastructure and Applications
    - Testing Applications with Infrastructure
    - Testing Infrastructure Before Integrating
    - Using Infrastructure Code to Deploy Applications
    - Conclusion
  - 19. Delivering Infrastructure Code
    - Delivering Infrastructure Code
    - Building an Infrastructure Project
    - Packaging Infrastructure Code as an Artifact
    - Using a Repository to Deliver Infrastructure Code
    - Integrating Projects
    - Pattern: Build-Time Project Integration
    - Pattern: Delivery-Time Project Integration
    - Pattern: Apply-Time Project Integration
    - Using Scripts to Wrap Infrastructure Tools
    - Assembling Configuration Values
    - Simplifying Wrapper Scripts
    - Conclusion
  - 20. Team Workflows
    - The People
    - Who Writes Infrastructure Code?
    - Applying Code to Infrastructure
    - Applying Code from Your Local Workstation
    - Applying Code from a Centralized Service
    - Personal Infrastructure Instances
    - Source Code Branches in Workflows
    - Preventing Configuration Drift
    - Minimize Automation Lag
    - Avoid Ad Hoc Apply
    - Apply Code Continuously
    - Immutable Infrastructure
    - Governance in a Pipeline-based Workflow
    - Reshuffling Responsibilities
    - Shift Left
    - An Example Process for Infrastructure as Code with Governance
    - Conclusion
  - 21. Safely Changing Infrastructure
    - Reduce the Scope of Change
    - Small Changes
    - Example of Refactoring
    - Pushing Incomplete Changes to Production
    - Parallel Instances
    - Backward Compatible Transformations
    - Feature Toggles
    - Changing Live Infrastructure
    - Infrastructure Surgery
    - Expand and Contract
    - Zero Downtime Changes
    - Continuity
    - Continuity by Preventing Errors
    - Continuity by Fast Recovery
    - Continuous Disaster Recovery
    - Chaos Engineering
    - Planning for Failure
    - Data Continuity in a Changing System
    - Lock
    - Segregate
    - Replicate
    - Reload
    - Mixing Data Continuity Approaches
    - Conclusion

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- まえがき
- 第I部：基礎
  - 第1章：コードとしてのインフラとは何か
    - 鉄器時代からクラウド時代へ
    - コードとしてのインフラ
    - コードとしてのインフラの利点
    - 変更に最適化するためにコードとしてのインフラを使う
    - 反論：「変更がそれほど頻繁ではないので、自動化する価値がない」
    - 反論：「まず構築し、自動化は後回しにすべきだ」
    - 反論：「速度か品質かを選ばなければならない」
    - 4つの主要指標
    - コードとしてのインフラのための3つの中核プラクティス
    - 中核プラクティス：すべてをコードとして定義する
    - 中核プラクティス：進行中のすべての作業を継続的にテストし、デリバリーする
    - 中核プラクティス：独立して変更できる、小さく単純な部品を作る
    - まとめ
  - 第2章：クラウド時代のインフラの原則
    - 原則：システムは信頼できないものと想定する
    - 原則：すべてを再現可能にする
    - 落とし穴：スノーフレークシステム
    - 原則：使い捨てできるものを作る
    - 原則：ばらつきを最小限にする
    - 構成ドリフト
    - 原則：あらゆるプロセスを繰り返せるようにする
    - まとめ
  - 第3章：インフラプラットフォーム
    - インフラシステムの構成要素
    - インフラプラットフォーム
    - インフラリソース
    - コンピュートリソース
    - ストレージリソース
    - ネットワークリソース
    - まとめ
  - 第4章：中核プラクティス：すべてをコードとして定義する
    - インフラをコードとして定義すべき理由
    - コードとして定義できるもの
    - 設定を外部化できるツールを選ぶ
    - バージョン管理システムでコードを管理する
    - インフラを記述する言語
    - インフラのスクリプティング
    - 宣言型インフラ言語
    - プログラマブルな命令型インフラ言語
    - インフラにおける宣言型言語と命令型言語
    - ドメイン固有のインフラ言語
    - インフラにおける汎用言語とDSL
    - インフラをコードとして定義するための実装原則
    - 宣言型コードと命令型コードを分離する
    - インフラコードを本物のコードとして扱う
    - まとめ
- 第II部：インフラスタックの活用
  - 第5章：インフラスタックをコードとして構築する
    - インフラスタックとは何か
    - スタックコード
    - スタックインスタンス
    - スタック内のサーバーを構成する
    - 低レベルのインフラ言語
    - 高レベルのインフラ言語
    - スタックを構造化するためのパターンとアンチパターン
    - アンチパターン：モノリシックスタック
    - パターン：アプリケーション群スタック
    - パターン：サービススタック
    - パターン：マイクロスタック
    - まとめ
  - 第6章：スタックで環境を構築する
    - 環境とは何か
    - デリバリー環境
    - 複数の本番環境
    - 環境、一貫性、構成
    - 環境を構築するためのパターン
    - アンチパターン：複数環境スタック
    - アンチパターン：コピー＆ペースト環境
    - パターン：再利用可能なスタック
    - 複数のスタックで環境を構築する
    - まとめ
  - 第7章：スタックインスタンスを構成する
    - スタックパラメーターを使って一意な識別子を作る
    - スタックパラメーターの例
    - スタックを構成するためのパターン
    - アンチパターン：手作業のスタックパラメーター
    - パターン：スタック環境変数
    - パターン：スクリプト化されたパラメーター
    - パターン：スタック構成ファイル
    - パターン：ラッパースタック
    - パターン：パイプラインのスタックパラメーター
    - パターン：スタックパラメーターのレジストリ
    - 構成レジストリ
    - 構成レジストリを実装する
    - 単一の構成レジストリか、複数の構成レジストリか
    - シークレットをパラメーターとして扱う
    - シークレットを暗号化する
    - シークレットレス認可
    - 実行時にシークレットを注入する
    - 使い捨てのシークレット
    - まとめ
  - 第8章：中核プラクティス：継続的にテストし、デリバリーする
    - インフラコードを継続的にテストする理由
    - 継続的テストとは何を意味するか
    - インフラでは何をテストすべきか
    - インフラコードのテストにおける課題
    - 課題：宣言型コードのテストは価値が低いことが多い
    - 課題：インフラコードのテストは遅い
    - 課題：依存関係がインフラのテストを複雑にする
    - 段階的テスト
    - テストピラミッド
    - スイスチーズテストモデル
    - インフラデリバリーパイプライン
    - パイプラインのステージ
    - ステージでテストされるコンポーネントの範囲
    - ステージで使われる依存関係の範囲
    - ステージに必要なプラットフォーム要素
    - デリバリーパイプラインのソフトウェアとサービス
    - 本番環境でのテスト
    - 本番環境の外では再現できないもの
    - 本番環境でのテストのリスクを管理する
    - まとめ
  - 第9章：インフラスタックをテストする
    - 例となるインフラ
    - 例となるスタック
    - 例となるスタックのパイプライン
    - スタックのオフラインテストステージ
    - 構文チェック
    - オフラインの静的コード解析
    - APIを用いた静的コード解析
    - モックAPIを用いたテスト
    - スタックのオンラインテストステージ
    - プレビュー：どのような変更が行われるかを見る
    - 検証：インフラリソースについてアサーションする
    - 結果：インフラが正しく動作することを証明する
    - テストフィクスチャを使って依存関係を扱う
    - 上流の依存関係に対するテストダブル
    - 下流の依存関係に対するテストフィクスチャ
    - 分離できるようにコンポーネントをリファクタリングする
    - スタックのテストインスタンスのライフサイクルパターン
    - パターン：永続的なテストスタック
    - パターン：一時的なテストスタック
    - アンチパターン：永続的ステージと一時的ステージの二重化
    - パターン：定期的なスタック再構築
    - パターン：継続的なスタックリセット
    - テストオーケストレーション
    - ローカルテストを支援する
    - パイプラインツールとの密結合を避ける
    - テストオーケストレーションツール
    - まとめ
- 第III部：サーバーやその他のアプリケーション実行プラットフォームの活用
  - 第10章：アプリケーションランタイム
    - クラウドネイティブでアプリケーション駆動のインフラ
    - アプリケーションランタイムの対象
    - アプリケーションのデプロイ可能な部分
    - デプロイメントパッケージ
    - アプリケーションをサーバーにデプロイする
    - アプリケーションをコンテナにパッケージ化する
    - アプリケーションをサーバークラスターにデプロイする
    - アプリケーションをアプリケーションクラスターにデプロイする
    - アプリケーションをクラスターにデプロイするためのパッケージ
    - FaaSサーバーレスアプリケーションをデプロイする
    - アプリケーションデータ
    - データスキーマと構造
    - クラウドネイティブアプリケーションのストレージインフラ
    - アプリケーションの接続性
    - サービスディスカバリー
    - まとめ
  - 第11章：サーバーをコードとして構築する
    - サーバーには何が載っているか
    - ものはどこから来るか
    - サーバー構成コード
    - サーバー構成コードのモジュール
    - サーバー構成コードのモジュールを設計する
    - サーバーコードのバージョン管理とプロモーション
    - サーバーロール
    - サーバーコードをテストする
    - サーバーコードを段階的にテストする
    - サーバーコードで何をテストするか
    - サーバーコードをどうテストするか
    - 新しいサーバーインスタンスを作成する
    - 新しいサーバーインスタンスを手作業で構築する
    - スクリプトを使ってサーバーを作成する
    - スタック管理ツールを使ってサーバーを作成する
    - サーバーを自動的に作成するようプラットフォームを構成する
    - ネットワーク経由のプロビジョニングツールを使ってサーバーを構築する
    - サーバーを事前に構築する
    - サーバーをホットクローニングする
    - サーバースナップショットを使う
    - クリーンなサーバーイメージを作成する
    - 新しいサーバーインスタンスを構成する
    - サーバーインスタンスをフライする
    - サーバーイメージをベイクする
    - ベイクとフライを組み合わせる
    - サーバー作成時にサーバー構成を適用する
    - まとめ
  - 第12章：サーバーへの変更を管理する
    - 変更管理パターン：いつ変更を適用するか
    - アンチパターン：変更時に適用する
    - パターン：構成の継続的同期
    - パターン：イミュータブルサーバー
    - サーバー構成コードをどう適用するか
    - パターン：サーバー構成をプッシュする
    - パターン：サーバー構成をプルする
    - その他のサーバーライフサイクルイベント
    - サーバーインスタンスを停止し、再起動する
    - サーバーインスタンスを置き換える
    - 障害が発生したサーバーを復旧する
    - まとめ
  - 第13章：コードとしてのサーバーイメージ
    - サーバーイメージを構築する
    - なぜサーバーイメージを構築するのか
    - サーバーイメージをどう構築するか
    - サーバーイメージを構築するためのツール
    - オンラインのイメージ構築プロセス
    - オフラインのイメージ構築プロセス
    - サーバーイメージの元になるコンテンツ
    - 既製のサーバーイメージから構築する
    - サーバーイメージをゼロから構築する
    - サーバーイメージとそのコンテンツの来歴
    - サーバーイメージを変更する
    - 温め直すか、新しいイメージをベイクするか
    - サーバーイメージのバージョン管理
    - イメージが変わったときにサーバーインスタンスを更新する
    - チームをまたいでサーバーイメージを提供し、使う
    - イメージへの大きな変更を扱う
    - パイプラインを使ってサーバーイメージをテストし、デリバリーする
    - サーバーイメージのビルドステージ
    - サーバーイメージのテストステージ
    - サーバーイメージのデリバリーステージ
    - 複数のサーバーイメージを使う
    - 異なるインフラプラットフォーム向けのサーバーイメージ
    - 異なるオペレーティングシステム向けのサーバーイメージ
    - 異なるハードウェアアーキテクチャ向けのサーバーイメージ
    - 異なるロール向けのサーバーイメージ
    - サーバーイメージをレイヤー化する
    - サーバーイメージ間でコードを共有する
    - まとめ
  - 第14章：クラスターをコードとして構築する
    - アプリケーションクラスターのソリューション
    - サービスとしてのクラスター
    - パッケージ化されたクラスターディストリビューション
    - アプリケーションクラスター向けのスタックトポロジー
    - サービスとしてのクラスターを使うモノリシックスタック
    - パッケージ化されたクラスターソリューション向けのモノリシックスタック
    - モノリシックなアプリケーションクラスタースタックのパイプライン
    - クラスター向けの複数スタックの例
    - アプリケーションクラスターの共有戦略
    - すべてを1つの大きなクラスターにまとめる
    - デリバリーステージごとにクラスターを分ける
    - ガバナンスのためのクラスター
    - チームのためのクラスター
    - サービスメッシュ
    - FaaSサーバーレスのためのインフラ
    - まとめ
- 第IV部：インフラを設計する
  - 第15章：中核プラクティス：小さく単純な部品
    - モジュール性を目指して設計する
    - よく設計されたコンポーネントの特徴
    - コンポーネントを設計するためのルール
    - テストを使って設計判断を駆動する
    - インフラをモジュール化する
    - スタックコンポーネントと、コンポーネントとしてのスタック
    - スタック内でサーバーを使う
    - コンポーネント間に境界を引く
    - 境界を自然な変更パターンに合わせる
    - 境界をコンポーネントのライフサイクルに合わせる
    - 境界を組織構造に合わせる
    - レジリエンスを支える境界を作る
    - スケーリングを支える境界を作る
    - 境界をセキュリティとガバナンスの関心事に合わせる
    - まとめ
  - 第16章：コンポーネントからスタックを構築する
    - スタックコンポーネント向けのインフラ言語
    - モジュールで宣言型コードを再利用する
    - ライブラリでスタック要素を動的に作成する
    - スタックコンポーネントのパターン
    - パターン：ファサードモジュール
    - アンチパターン：難読化モジュール
    - アンチパターン：共有されないモジュール
    - パターン：バンドルモジュール
    - アンチパターン：スパゲッティモジュール
    - パターン：インフラドメインエンティティ
    - 抽象化レイヤーを構築する
    - まとめ
  - 第17章：スタックをコンポーネントとして使う
    - スタックをまたぐ依存関係を発見する
    - パターン：リソースマッチング
    - パターン：スタックデータのルックアップ
    - パターン：統合レジストリのルックアップ
    - 依存性注入
    - まとめ
- 第V部：インフラをデリバリーする
  - 第18章：インフラコードを整理する
    - プロジェクトとリポジトリを整理する
    - リポジトリは1つか、複数か
    - すべてを1つのリポジトリに入れる
    - プロジェクトごとに別々のリポジトリ、すなわちMicrorepo
    - 複数のプロジェクトを持つ複数のリポジトリ
    - 異なる種類のコードを整理する
    - プロジェクトのサポートファイル
    - プロジェクトをまたぐテスト
    - 専用の統合テストプロジェクト
    - ドメイン概念ごとにコードを整理する
    - 構成値ファイルを整理する
    - インフラコードとアプリケーションコードを管理する
    - インフラとアプリケーションをデリバリーする
    - インフラとともにアプリケーションをテストする
    - 統合する前にインフラをテストする
    - インフラコードを使ってアプリケーションをデプロイする
    - まとめ
  - 第19章：インフラコードをデリバリーする
    - インフラコードをデリバリーする
    - インフラプロジェクトをビルドする
    - インフラコードをアーティファクトとしてパッケージ化する
    - リポジトリを使ってインフラコードをデリバリーする
    - プロジェクトを統合する
    - パターン：ビルド時のプロジェクト統合
    - パターン：デリバリー時のプロジェクト統合
    - パターン：適用時のプロジェクト統合
    - スクリプトでインフラツールをラップする
    - 構成値を組み立てる
    - ラッパースクリプトを単純化する
    - まとめ
  - 第20章：チームのワークフロー
    - 人々
    - 誰がインフラコードを書くのか
    - コードをインフラに適用する
    - ローカルのワークステーションからコードを適用する
    - 中央集権的なサービスからコードを適用する
    - 個人用のインフラインスタンス
    - ワークフローにおけるソースコードブランチ
    - 構成ドリフトを防ぐ
    - 自動化の遅れを最小限にする
    - その場しのぎの適用を避ける
    - コードを継続的に適用する
    - イミュータブルインフラ
    - パイプライン中心のワークフローにおけるガバナンス
    - 責任を組み替える
    - シフトレフト
    - ガバナンスを伴うコードとしてのインフラのプロセス例
    - まとめ
  - 第21章：インフラを安全に変更する
    - 変更の範囲を小さくする
    - 小さな変更
    - リファクタリングの例
    - 未完成の変更を本番環境にプッシュする
    - 並行インスタンス
    - 後方互換性のある変換
    - フィーチャートグル
    - 稼働中のインフラを変更する
    - インフラの外科手術
    - 拡張と収縮
    - ダウンタイムのない変更
    - 継続性
    - エラーを防ぐことによる継続性
    - 高速な復旧による継続性
    - 継続的な災害復旧
    - カオスエンジニアリング
    - 障害に備えて計画する
    - 変化するシステムにおけるデータの継続性
    - ロックする
    - 分離する
    - 複製する
    - 再読み込みする
    - データ継続性のアプローチを組み合わせる
    - まとめ

### 注記

注記: O'Reilly 公式ページ自体には目次一覧が表示されなかったため、節見出しは上記 Table of Contents で確認した。Early Access 版・第3版の目次とは章構成が異なるため使っていない。目次上の小節の字下げ区別は再現していない。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。


### まえがき

（未確認）

### 第I部：基礎

インフラは絶えず変わる動的システムであり、すべてをコードで定義し、不可靠を前提に再現可能で使い捨て可能にし、ばらつきとドリフトを最小化する。

### 第II部：インフラスタックの活用

スタックを変更の単位に合わせて小さく割り、環境は同一定義と環境別設定で表す。パラメータは手入力せず設定として管理し、継続的にテストして届ける。

### 第III部：サーバーやその他のアプリケーション実行プラットフォームの活用

サーバは育てるペットではなくイメージと構成コードから作り直せる部品とし、クラスタやサーバレスを含む実行基盤はプラットフォームとして提供する。

### 第IV部：インフラを設計する

独立に変更できる小さく単純な部品を作り、分割で生じる依存は契約の明示性を意識してつなぐ。統合方式は契約の明示性と変更影響のトレードオフで選ぶ。

### 第V部：インフラをデリバリーする

（未確認）
