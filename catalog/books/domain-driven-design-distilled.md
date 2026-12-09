---
id: domain-driven-design-distilled
status: rejected
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Domain-Driven Design Distilled"
    authors: ["Vaughn Vernon"]
    publisher: "Addison-Wesley Professional"
    year: 2016
    reference: true
    formats:
      - format: print
        isbn: "9780134434421"
      - format: ebook
        isbn: "9780134434995"
---

# Domain-Driven Design Distilled

## 概要

概要は未記入。

## 判定

Learning Domain-Driven Design と重複するため外した（2026-11-19 判定）。
理由区分：不要

## 書誌メモ

電子版はEPUBのISBNとした。電子版ISBNが複数あり形式対応は未確認：9780134434964。
日本語版は確認できていない。『実践ドメイン駆動設計』は Implementing Domain-Driven Design の日本語版で、本書の訳ではない。
LCCN 2016936587、OCLC 949908669・935986578、Open Library 紙版 OL26836801M、Work OL19546213W。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.informit.com/store/domain-driven-design-distilled-9780134434421
目次の出典: https://www.pearson.com/en-us/subject-catalog/p/domain-driven-design-distilled/P200000009615/9780134434421
目次の出典: https://content.schweitzer-online.de/static/catalog_manager/live/media_files/representation/B248744/27047614_content_1.pdf?version=1764266926000
目次の出典: https://www.betterworldbooks.com/product/detail/domain-driven-design-distilled-9780134434421

## 目次 (en)

参照の正本である英語版第1版（2016年、Addison-Wesley Professional）の章・節見出し（部はなく、目次にインデントで示された小節もその階層のまま収録した）。出典は出版社 Pearson / InformIT の Table of Contents と Pearson の書籍ページ、不足する節・小節の補完に使った実物の目次プレビュー PDF と Ingram 提供の Table of Contents 転載。

- Chapter 1: DDD for Me
  - Will DDD Hurt?
  - Good, Bad, and Effective Design
  - Strategic Design
  - Tactical Design
  - The Learning Process and Refining Knowledge
  - Let’s Get Started!
- Chapter 2: Strategic Design with Bounded Contexts and the Ubiquitous Language
  - Domain Experts and Business Drivers
  - Case Study
  - Fundamental Strategic Design Needed
  - Challenge and Unify
  - Developing a Ubiquitous Language
  - Putting Scenarios to Work
  - What about the Long Haul?
  - Architecture
  - Summary
- Chapter 3: Strategic Design with Subdomains
  - What Is a Subdomain?
  - Types of Subdomains
  - Dealing with Complexity
  - Summary
- Chapter 4: Strategic Design with Context Mapping
  - Kinds of Mappings
    - Partnership
    - Shared Kernel
    - Customer-Supplier
    - Conformist
    - Anticorruption Layer
    - Open Host Service
    - Published Language
    - Separate Ways
    - Big Ball of Mud
  - Making Good Use of Context Mapping
    - RPC with SOAP
    - RESTful HTTP
    - Messaging
  - An Example in Context Mapping
  - Summary
- Chapter 5: Tactical Design with Aggregates
  - Why Used
  - Aggregate Rules of Thumb
    - Rule 1: Protect Business Invariants inside Aggregate Boundaries
    - Rule 2: Design Small Aggregates
    - Rule 3: Reference Other Aggregates by Identity Only
    - Rule 4: Update Other Aggregates Using Eventual Consistency
  - Modeling Aggregates
    - Choose Your Abstractions Carefully
    - Right-Sizing Aggregates
    - Testable Units
  - Summary
- Chapter 6: Tactical Design with Domain Events
  - Designing, Implementing, and Using Domain Events
  - Event Sourcing
  - Summary
- Chapter 7: Acceleration and Management Tools
  - Event Storming
  - Other Tools
  - Managing DDD on an Agile Project
    - First Things First
    - Use SWOT Analysis
    - Modeling Spikes and Modeling Debt
    - Identifying Tasks and Estimating Effort
  - Timeboxed Modeling
    - How to Implement
    - Interacting with Domain Experts
  - Summary

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 第1章：私にとってのDDD
  - DDDは害になるのか？
  - 良い設計、悪い設計、効果的な設計
  - 戦略的設計
  - 戦術的設計
  - 学習プロセスと知識の洗練
  - 始めよう！
- 第2章：Bounded Contextsとユビキタス言語による戦略的設計
  - ドメインエキスパートとビジネスドライバー
  - ケーススタディ
  - 必要な基本的な戦略的設計
  - 挑戦と統一
  - ユビキタス言語を育てる
  - シナリオを活用する
  - 長期にわたる場合はどうするか？
  - アーキテクチャ
  - まとめ
- 第3章：サブドメインによる戦略的設計
  - サブドメインとは何か？
  - サブドメインの種類
  - 複雑さへの対処
  - まとめ
- 第4章：コンテキストマッピングによる戦略的設計
  - マッピングの種類
    - パートナーシップ
    - 共有カーネル
    - 顧客／供給者
    - 順応者
    - 腐敗防止層
    - 公開ホストサービス
    - 公表された言語
    - 別々の道
    - 大きな泥団子
  - コンテキストマッピングをうまく活用する
    - SOAPを用いたRPC
    - RESTfulなHTTP
    - メッセージング
  - コンテキストマッピングの例
  - まとめ
- 第5章：集約による戦術的設計
  - なぜ使うのか
  - 集約の経験則
    - ルール1：集約境界の内側でビジネス不変条件を守る
    - ルール2：小さな集約を設計する
    - ルール3：他の集約はアイデンティティのみで参照する
    - ルール4：結果整合性を使って他の集約を更新する
  - 集約のモデリング
    - 抽象化を慎重に選ぶ
    - 集約を適切な大きさにする
    - テスト可能な単位
  - まとめ
- 第6章：ドメインイベントによる戦術的設計
  - ドメインイベントの設計、実装、使用
  - イベントソーシング
  - まとめ
- 第7章：加速と管理のツール
  - イベントストーミング
  - その他のツール
  - アジャイルプロジェクトにおけるDDDの管理
    - まず最初にすべきこと
    - SWOT分析を使う
    - モデリングスパイクとモデリング負債
    - タスクの特定と工数の見積もり
  - タイムボックス化されたモデリング
    - 実装方法
    - ドメインエキスパートとのやり取り
  - まとめ

### 注記

注記: 出版社ページ（InformIT / Pearson）の Table of Contents は省略形で、たとえば Chapter 2 の "Putting Scenarios to Work" と "What about the Long Haul?"、Chapter 4 の小節群、Chapter 5 の Rule 1〜4、Chapter 7 の "Other Tools" などが載っていない。上の階層は実物の目次プレビューで補完した完全形である。
注記: 前付け（Preface / Acknowledgments / About the Author）と後付け（References / Index）は、章・節ではないため入れていない。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。


### 第1章：私にとってのDDD

（未確認）

### 第2章：Bounded Contextsとユビキタス言語による戦略的設計

（未確認）

### 第3章：サブドメインによる戦略的設計

（未確認）

### 第4章：コンテキストマッピングによる戦略的設計

（未確認）

### 第5章：集約による戦術的設計

（未確認）

### 第6章：ドメインイベントによる戦術的設計

（未確認）

### 第7章：加速と管理のツール

（未確認）
