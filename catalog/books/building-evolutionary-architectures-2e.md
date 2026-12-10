---
id: building-evolutionary-architectures-2e
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 2
    title: "Building Evolutionary Architectures: Automated Software Governance"
    authors: ["Neal Ford", "Rebecca Parsons", "Patrick Kua", "Pramod Sadalage"]
    publisher: "O'Reilly Media"
    year: 2022
    reference: true
    formats:
      - format: print
        isbn: "9781492097549"
      - format: ebook
        isbn: "9781492097501"
  - lang: ja
    edition: null
    based_on_edition: 1
    title: "進化的アーキテクチャ ―絶え間ない変化を支える"
    authors: ["Neal Ford", "Rebecca Parsons", "Patrick Kua"]
    publisher: "オライリー・ジャパン"
    year: 2018
    reference: false
    formats:
      - format: print
        isbn: "9784873118567"
---

# Building Evolutionary Architectures: Support Constant Change (2nd Edition)

## 概要

アーキテクチャを進化可能に保つ設計と、守りたい特性を自動検査するフィットネス関数の考え方を説く本。

## 判定

フィットネス関数を判断基準として正面から採用するため、推奨の深掘り候補から変更して採用した（2026-11-19 判定）。

## 書誌メモ

英語版第2版の副題は Automated Software Governance（Support Constant Change は第1版の副題）。発売は2022年、©2023のため目録では2023年刊と記録されることもある。
電子版ISBNが複数あり形式対応は未確認：9781492097518、9781492097532。
日本語紙書籍は英語第1版の翻訳（著者は3名）で、第2版とは内容が異なるため混同防止として載せた。第2版の日本語版はAI翻訳プラットフォーム版『進化的アーキテクチャの構築 第2版』（O'Reilly、2025年、ISBN 9798341626256）のみ確認できており、人手翻訳の紙版は未確認。
Open Library Work OL19541931W（初版からのWork）。LCCN・OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/
目次の出典: https://www.shroffpublishers.com/index.php?dispatch=attachments.getfile&attachment_id=1970
目次の出典: https://www.ahml.info/catalog/record/4380586

## 目次 (en)

英語版第2版（O'Reilly、2022年）の目次。出典は Shroff Publishers 配布の目次 PDF で、版は O'Reilly 書籍ページで確認した。

- Foreword to the First Edition
- Foreword to the Second Edition
- Preface
- Part I. Mechanics
  - 1. Evolving Software Architecture
    - The Challenges of Evolving Software
    - Evolutionary Architecture
    - Guided Change
    - Incremental Change
    - Multiple Architectural Dimensions
    - How Is Long-Term Planning Possible When Everything Changes All the Time?
    - Once I’ve Built an Architecture, How Can I Prevent It from Degrading Over Time?
    - Why Evolutionary?
    - Summary
  - 2. Fitness Functions
    - What Is a Fitness Function?
    - Categories
    - Scope: Atomic Versus Holistic
    - Cadence: Triggered Versus Continual Versus Temporal
    - Case Study: Triggered or Continuous?
    - Result: Static Versus Dynamic
    - Invocation: Automated Versus Manual
    - Proactivity: Intentional Versus Emergent
    - Coverage: Domain-Specific Fitness Functions?
    - Who Writes Fitness Functions?
    - Where Is My Fitness Function Testing Framework?
    - Outcomes Versus Implementations
    - Summary
  - 3. Engineering Incremental Change
    - Incremental Change
    - Deployment Pipelines
    - Case Study: Adding Fitness Functions to PenultimateWidgets’ Invoicing Service
    - Case Study: Validating API Consistency in an Automated Build
    - Summary
  - 4. Automating Architectural Governance
    - Fitness Functions as Architectural Governance
    - Code-Based Fitness Functions
    - Afferent and Efferent Coupling
    - Abstractness, Instability, and Distance from the Main Sequence
    - Directionality of Imports
    - Cyclomatic Complexity and “Herding” Governance
    - Turnkey Tools
    - Legality of Open Source Libraries
    - A11y and Other Supported Architecture Characteristics
    - ArchUnit
    - Linters for Code Governance
    - Case Study: Availability Fitness Function
    - Case Study: Load-Testing Along with Canary Releases
    - Case Study: What to Port?
    - Fitness Functions You’re Already Using
    - Integration Architecture
    - Communication Governance in Microservices
    - Case Study: Choosing How to Implement a Fitness Function
    - DevOps
    - Enterprise Architecture
    - Case Study: Architectural Restructuring While Deploying 60 Times per Day
    - Fidelity Fitness Functions
    - Fitness Functions as a Checklist, Not a Stick
    - Documenting Fitness Functions
    - Summary
- Part II. Structure
  - 5. Evolutionary Architecture Topologies
    - Evolvable Architecture Structure
    - Connascence（コナーセンス
    - Connascence Intersection with Bounded Context
    - Architectural Quanta and Granularity
    - Independently Deployable
    - High Functional Cohesion
    - High Static Coupling
    - Dynamic Quantum Coupling
    - Contracts
    - Case Study: Microservices as an Evolutionary Architecture
    - Reuse Patterns
    - Effective Reuse = Abstraction + Low Volatility
    - Sidecars and Service Mesh: Orthogonal Operational Coupling
    - Data Mesh: Orthogonal Data Coupling
    - Summary
  - 6. Evolutionary Data
    - Evolutionary Database Design
    - Evolving Schemas
    - Shared Database Integration
    - Inappropriate Data Entanglement
    - Two-Phase Commit Transactions
    - Age and Quality of Data
    - Case Study: Evolving PenultimateWidgets’ Routing
    - From Native to Fitness Function
    - Referential Integrity
    - Data Duplication
    - Replacing Triggers and Stored Procedures
    - Case Study: Evolving from Relational to Nonrelational
    - Summary
- Part III. Impact
  - 7. Building Evolvable Architectures
    - Principles of Evolutionary Architecture
    - Last Responsible Moment
    - Architect and Develop for Evolvability
    - Postel’s Law
    - Architect for Testability
    - Conway’s Law
    - Mechanics
    - Step 1: Identify Dimensions Affected by Evolution
    - Step 2: Define Fitness Function(s) for Each Dimension
    - Step 3: Use Deployment Pipelines to Automate Fitness Functions
    - Greenfield Projects
    - Retrofitting Existing Architectures
    - Appropriate Coupling and Cohesion
    - COTS Implications
    - Migrating Architectures
    - Migration Steps
    - Evolving Module Interactions
    - Guidelines for Building Evolutionary Architectures
    - Remove Needless Variability
    - Make Decisions Reversible
    - Prefer Evolvable over Predictable
    - Build Anticorruption Layers
    - Build Sacrificial Architectures
    - Mitigate External Change
    - Updating Libraries Versus Frameworks
    - Version Services Internally
    - Case Study: Evolving PenultimateWidgets’ Ratings
    - Fitness Function-Driven Architecture
    - Summary
  - 8. Evolutionary Architecture Pitfalls and Antipatterns
    - Technical Architecture
    - Antipattern: Last 10% Trap and Low Code/No Code
    - Case Study: Reuse at PenultimateWidgets
    - Antipattern: Vendor King
    - Pitfall: Leaky Abstractions
    - Pitfall: Resume-Driven Development
    - Incremental Change
    - Antipattern: Inappropriate Governance
    - Case Study: “Just Enough” Governance at PenultimateWidgets
    - Pitfall: Lack of Speed to Release
    - Business Concerns
    - Pitfall: Product Customization
    - Antipattern: Reporting Atop the System of Record
    - Pitfall: Excessively Long Planning Horizons
    - Summary
  - 9. Putting Evolutionary Architecture into Practice
    - Organizational Factors
    - Don’t Fight Conway’s Law
    - Culture
    - Culture of Experimentation
    - CFO and Budgeting
    - The Business Case
    - Hypothesis- and Data-Driven Development
    - Fitness Functions as Experimental Media
    - Building Enterprise Fitness Functions
    - Case Study: Zero-Day Security Vulnerability
    - Carving Out Bounded Contexts Within Existing Integration Architecture
    - Where Do You Start?
    - Low-Hanging Fruit
    - Highest Value First
    - Testing
    - Infrastructure
    - Case Study: Enterprise Architecture at PenultimateWidgets
    - Future State?
    - Fitness Functions Using AI
    - Generative Testing
    - Why (or Why Not)?（なぜ
    - Why Should a Company Decide to Build an Evolutionary Architecture?
    - Why Would a Company Choose Not to Build an Evolutionary Architecture?
    - Summary
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 第1版への序文
- 第2版への序文
- 序文
- 第I部：仕組み
  - 第1章：進化するソフトウェアアーキテクチャ
    - ソフトウェアを進化させる難しさ
    - 進化的アーキテクチャ
    - 導かれた変更
    - 漸進的な変更
    - 複数のアーキテクチャ次元
    - すべてが常に変わる中で長期計画はどう可能か
    - アーキテクチャを構築した後、時間とともに劣化するのをどう防ぐか
    - なぜ進化的なのか
    - まとめ
  - 第2章：フィットネス関数
    - フィットネス関数とは何か
    - 分類
    - スコープ：アトミック対ホリスティック
    - 頻度：トリガー型対継続型対時間型
    - 事例研究：トリガー型か継続型か
    - 結果：静的対動的
    - 呼び出し：自動対手動
    - 能動性：意図的対創発的
    - カバレッジ：ドメイン固有のフィットネス関数か
    - フィットネス関数は誰が書くのか
    - フィットネス関数のテストフレームワークはどこにあるのか
    - 成果対実装
    - まとめ
  - 第3章：漸進的変更のエンジニアリング
    - 漸進的な変更
    - デプロイメントパイプライン
    - 事例研究：PenultimateWidgets の請求サービスにフィットネス関数を追加する
    - 事例研究：自動ビルドで API の一貫性を検証する
    - まとめ
  - 第4章：アーキテクチャガバナンスの自動化
    - アーキテクチャガバナンスとしてのフィットネス関数
    - コードベースのフィットネス関数
    - 求心性結合と遠心性結合
    - 抽象度、不安定度、主系列からの距離
    - インポートの方向性
    - 循環的複雑度と「誘導」ガバナンス
    - ターンキーツール
    - オープンソースライブラリの合法性
    - A11y とその他の対応アーキテクチャ特性
    - ArchUnit
    - コードガバナンスのためのリンター
    - 事例研究：可用性のフィットネス関数
    - 事例研究：カナリアリリースと併せた負荷テスト
    - 事例研究：何を移植するか
    - すでに使っているフィットネス関数
    - 統合アーキテクチャ
    - マイクロサービスにおける通信ガバナンス
    - 事例研究：フィットネス関数の実装方法を選ぶ
    - DevOps
    - エンタープライズアーキテクチャ
    - 事例研究：1日60回デプロイしながらのアーキテクチャ再構築
    - 忠実度のフィットネス関数
    - フィットネス関数は鞭ではなくチェックリスト
    - フィットネス関数を文書化する
    - まとめ
- 第II部：構造
  - 第5章：進化的アーキテクチャのトポロジー
    - 進化可能なアーキテクチャ構造
    - connascence）
    - コナーセンスと境界づけられたコンテキストの交わり
    - アーキテクチャ量子と粒度
    - 独立してデプロイ可能
    - 高い機能的凝集度
    - 高い静的結合
    - 動的な量子結合
    - 契約
    - 事例研究：進化的アーキテクチャとしてのマイクロサービス
    - 再利用パターン
    - 効果的な再利用＝抽象化＋低い揮発性
    - サイドカーとサービスメッシュ：直交する運用上の結合
    - データメッシュ：直交するデータ結合
    - まとめ
  - 第6章：進化するデータ
    - 進化的なデータベース設計
    - スキーマを進化させる
    - 共有データベースによる統合
    - 不適切なデータの絡み合い
    - 2フェーズコミットトランザクション
    - データの古さと品質
    - 事例研究：PenultimateWidgets のルーティングを進化させる
    - ネイティブからフィットネス関数へ
    - 参照整合性
    - データの重複
    - トリガーとストアドプロシージャを置き換える
    - 事例研究：リレーショナルから非リレーショナルへ進化させる
    - まとめ
- 第III部：影響
  - 第7章：進化可能なアーキテクチャを構築する
    - 進化的アーキテクチャの原則
    - 最後の責任ある瞬間
    - 進化可能性のために設計し開発する
    - Postel の法則
    - テスト可能性のために設計する
    - Conway の法則
    - 仕組み
    - 手順1：進化の影響を受ける次元を特定する
    - 手順2：次元ごとにフィットネス関数を定義する
    - 手順3：デプロイメントパイプラインでフィットネス関数を自動化する
    - グリーンフィールドプロジェクト
    - 既存アーキテクチャへの後付け
    - 適切な結合と凝集
    - COTS の含意
    - アーキテクチャの移行
    - 移行の手順
    - モジュール間相互作用を進化させる
    - 進化的アーキテクチャ構築のガイドライン
    - 不要な変動を取り除く
    - 決定を可逆にする
    - 予測可能より進化可能を優先する
    - 腐敗防止層を構築する
    - 犠牲的アーキテクチャを構築する
    - 外部の変更を緩和する
    - ライブラリの更新対フレームワークの更新
    - サービスを内部でバージョン管理する
    - 事例研究：PenultimateWidgets の評価を進化させる
    - フィットネス関数駆動アーキテクチャ
    - まとめ
  - 第8章：進化的アーキテクチャの落とし穴とアンチパターン
    - 技術アーキテクチャ
    - アンチパターン：最後の10%の罠とローコード／ノーコード
    - 事例研究：PenultimateWidgets での再利用
    - アンチパターン：ベンダーが王様
    - 落とし穴：漏れる抽象化
    - 落とし穴：履歴書駆動開発
    - 漸進的な変更
    - アンチパターン：不適切なガバナンス
    - 事例研究：PenultimateWidgets での「ちょうどよい」ガバナンス
    - 落とし穴：リリース速度の不足
    - ビジネスの関心事
    - 落とし穴：プロダクトのカスタマイズ
    - アンチパターン：記録システムの上でのレポーティング
    - 落とし穴：長すぎる計画期間
    - まとめ
  - 第9章：進化的アーキテクチャを実践する
    - 組織的要因
    - Conway の法則に逆らうな
    - 文化
    - 実験の文化
    - CFO と予算編成
    - ビジネスケース
    - 仮説駆動・データ駆動開発
    - 実験の媒体としてのフィットネス関数
    - エンタープライズのフィットネス関数を構築する
    - 事例研究：ゼロデイセキュリティ脆弱性
    - 既存の統合アーキテクチャの中に境界づけられたコンテキストを切り出す
    - どこから始めるか
    - 取りやすい成果
    - 最も価値の高いものから
    - テスト
    - インフラストラクチャ
    - 事例研究：PenultimateWidgets のエンタープライズアーキテクチャ
    - 将来の状態は
    - AI を使ったフィットネス関数
    - 生成テスト
    - あるいは、なぜしないのか）
    - 企業はなぜ進化的アーキテクチャを構築すべきか
    - 企業はなぜ進化的アーキテクチャを構築しない選択をするのか
    - まとめ
- 索引

### 注記

注記: 第2版の副題は Automated Software Governance（第1版の副題 Support Constant Change とは異なる）。第1版（2017年、部なし8章）とは構成が異なり、本目次は3部9章構成である。
注記: 目次 PDF から取り出したテキストでは節（section）と小節（subsection）のインデント差が失われるため、章配下の見出しはすべて章の1段下に並べた。節／小節の区別は未確認。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### 第1版への序文

（未確認）

### 第2版への序文

（未確認）

### 序文

（未確認）

### 第I部：仕組み

進化的アーキテクチャの仕組みを扱う。定義は複数次元にわたる誘導された漸進的変更であり、誘導はフィットネス関数による自動ガバナンスが担い、変更は漸進的に検証しながら行う。

### 第II部：構造

進化しやすさは結合の構造で決まる。量子とコナッセンスで結合を測って適切な水準に置き、データも漸進変更の対象として設計し、共有データベースによる絡み合いを断つ。

### 第III部：影響

進化を運用に落とす原則と実践を扱う。決定は責任を持てる最後の瞬間まで遅らせて可逆に保ち、実験の文化と組織側の条件を揃えることで、変更を意見ではなくデータで評価できるようにする。

### 索引

（未確認）
