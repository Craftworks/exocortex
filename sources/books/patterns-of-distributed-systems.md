---
id: patterns-of-distributed-systems
status: rejected
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Patterns of Distributed Systems"
    authors: ["Unmesh Joshi"]
    publisher: "Addison-Wesley Professional"
    year: 2023
    reference: true
    formats:
      - format: print
        isbn: "9780138221980"
      - format: ebook
        isbn: "9780138222116"
  - lang: ja
    edition: null
    based_on_edition: unknown
    title: "分散システムのためのデザインパターン"
    authors: ["Unmesh Joshi"]
    publisher: "丸善出版"
    year: 2025
    reference: false
    formats:
      - format: print
        isbn: "9784621311523"
---

# Patterns of Distributed Systems

## 概要

概要は未記入。

## 判定

パターン集で参照寄りであり、Designing Data-Intensive Applications と重なりが大きいため外した（2026-11-19 判定）。
理由区分：不要

## 書誌メモ

英語版は2023年発売、©2024。電子版はVitalSource eTextbook のISBNとした。電子版ISBNが複数あり形式対応は未確認：9780138222109、9780138222246。
日本語版に版表示があるかは未確認のため、翻訳元は unknown とした（英語版は第1版のみ確認）。
Open Library Work OL34961700W（版IDは未確認）。OCLC・LCCNは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.informIT.com/store/patterns-of-distributed-systems-9780138221980?w_ptgrevartcl=The+Promise+and+Perils+of+Distributed+Systems_3192428

## 目次 (en)

参照の正本である英語版第1版（2023年、Addison-Wesley Professional）の部・章・節見出し。出典は出版社 Pearson / InformIT の公式ページに全文掲載された Table of Contents。

- Foreword
- Preface
- Acknowledgments
- About the Author
- Part I: Narratives
  - Chapter 1: The Promise and Perils of Distributed Systems
    - The Limits of a Single Server
    - Separate Business Logic and Data Layer
    - Partitioning Data
    - A Look at Failures
    - Replication: Masking Failures
    - Defining the Term "Distributed Systems"
    - The Patterns Approach
  - Chapter 2: Overview of the Patterns
    - Keeping Data Resilient on a Single Server
    - Competing Updates
    - Dealing with the Leader Failing
    - Multiple Failures Need a Generation Clock（複数の障害には Generation Clock
    - Log Entries Cannot Be Committed until They Are Accepted by a Majority Quorum（ログエントリは Majority Quorum
    - Followers Commit Based on a High-Water Mark（フォロワーは High-Water Mark
    - Leaders Use a Series of Queues to Remain Responsive to Many Clients
    - Followers Can Handle Read Requests to Reduce Load on the Leader
    - A Large Amount of Data Can Be Partitioned over Multiple Nodes
    - Partitions Can Be Replicated for Resilience
    - A Minimum of Two Phases Are Needed to Maintain Consistency across Partitions
    - In Distributed Systems, Ordering Cannot Depend on System Timestamps
    - A Consistent Core Can Manage the Membership of a Data Cluster（Consistent Core
    - Gossip Dissemination for Decentralized Cluster Management（分散型クラスター管理のための Gossip Dissemination
- Part II: Patterns of Data Replication
  - Chapter 3: Write-Ahead Log（第3章：Write-Ahead Log
    - Problem
    - Solution
    - Examples
  - Chapter 4: Segmented Log（第4章：Segmented Log
    - Problem
    - Solution
    - Examples
  - Chapter 5: Low-Water Mark（第5章：Low-Water Mark
    - Problem
    - Solution
    - Examples
  - Chapter 6: Leader and Followers（第6章：Leader and Followers
    - Problem
    - Solution
    - Examples
  - Chapter 7: HeartBeat（第7章：HeartBeat
    - Problem
    - Solution
    - Examples
  - Chapter 8: Majority Quorum（第8章：Majority Quorum
    - Problem
    - Solution
    - Examples
  - Chapter 9: Generation Clock（第9章：Generation Clock
    - Problem
    - Solution
    - Examples
  - Chapter 10: High-Water Mark（第10章：High-Water Mark
    - Problem
    - Solution
    - Examples
  - Chapter 11: Paxos
    - Problem
    - Solution
    - Examples
  - Chapter 12: Replicated Log（第12章：Replicated Log
    - Problem
    - Solution
    - Examples
  - Chapter 13: Singular Update Queue（第13章：Singular Update Queue
    - Problem
    - Solution
    - Examples
  - Chapter 14: Request Waiting List（第14章：Request Waiting List
    - Problem
    - Solution
    - Examples
  - Chapter 15: Idempotent Receiver（第15章：Idempotent Receiver
    - Problem
    - Solution
    - Examples
  - Chapter 16: Follower Reads（第16章：Follower Reads
    - Problem
    - Solution
    - Examples
  - Chapter 17: Versioned Value（第17章：Versioned Value
    - Problem
    - Solution
    - Examples
  - Chapter 18: Version Vector（第18章：Version Vector
    - Problem
    - Solution
    - Examples
- Part III: Patterns of Data Partitioning
  - Chapter 19: Fixed Partitions（第19章：Fixed Partitions
    - Problem
    - Solution
    - Examples
  - Chapter 20: Key-Range Partitions（第20章：Key-Range Partitions
    - Problem
    - Solution
    - Examples
  - Chapter 21: Two-Phase Commit（第21章：Two-Phase Commit
    - Problem
    - Solution
    - Examples
- Part IV: Patterns of Distributed Time
  - Chapter 22: Lamport Clock（第22章：Lamport Clock
    - Problem
    - Solution
    - Examples
  - Chapter 23: Hybrid Clock（第23章：Hybrid Clock
    - Problem
    - Solution
    - Examples
  - Chapter 24: Clock-Bound Wait（第24章：Clock-Bound Wait
    - Problem
    - Solution
    - Examples
- Part V: Patterns of Cluster Management
  - Chapter 25: Consistent Core（第25章：Consistent Core
    - Problem
    - Solution
    - Examples
  - Chapter 26: Lease（第26章：Lease
    - Problem
    - Solution
    - Examples
  - Chapter 27: State Watch（第27章：State Watch
    - Problem
    - Solution
    - Examples
  - Chapter 28: Gossip Dissemination（第28章：Gossip Dissemination
    - Problem
    - Solution
    - Examples
  - Chapter 29: Emergent Leader（第29章：Emergent Leader
    - Problem
    - Solution
    - Examples
- Part VI: Patterns of Communication between Nodes
  - Chapter 30: Single-Socket Channel（第30章：Single-Socket Channel
    - Problem
    - Solution
    - Examples
  - Chapter 31: Request Batch（第31章：Request Batch
    - Problem
    - Solution
    - Examples
  - Chapter 32: Request Pipeline（第32章：Request Pipeline
    - Problem
    - Solution
    - Examples
- References
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 序文
- まえがき
- 謝辞
- 著者紹介
- 第I部：物語
  - 第1章：分散システムの可能性と危険
    - 単一サーバーの限界
    - ビジネスロジックとデータ層を分離する
    - データのパーティショニング
    - 障害の概観
    - レプリケーション：障害を隠す
    - 「分散システム」という用語を定義する
    - パターンによるアプローチ
  - 第2章：パターンの概要
    - 単一サーバー上でデータの耐障害性を保つ
    - 競合する更新
    - リーダーの障害に対処する
    - 世代クロック）が必要
    - 多数派クォーラム）に受け入れられるまでコミットできない
    - ハイウォーターマーク）に基づいてコミットする
    - リーダーは一連のキューを使って多数のクライアントへの応答性を保つ
    - フォロワーは読み取りリクエストを処理してリーダーの負荷を減らせる
    - 大量のデータは複数のノードにパーティショニングできる
    - パーティションは耐障害性のためにレプリケーションできる
    - パーティション間の整合性を保つには最低2つのフェーズが必要
    - 分散システムでは、順序付けをシステムのタイムスタンプに依存できない
    - 整合性のあるコア）はデータクラスターのメンバーシップを管理できる
    - ゴシップ伝播）
- 第II部：データレプリケーションのパターン
  - 先行書き込みログ）
    - 問題
    - 解決策
    - 例
  - セグメント化ログ）
    - 問題
    - 解決策
    - 例
  - ロウォーターマーク）
    - 問題
    - 解決策
    - 例
  - リーダーとフォロワー）
    - 問題
    - 解決策
    - 例
  - ハートビート）
    - 問題
    - 解決策
    - 例
  - 多数派クォーラム）
    - 問題
    - 解決策
    - 例
  - 世代クロック）
    - 問題
    - 解決策
    - 例
  - ハイウォーターマーク）
    - 問題
    - 解決策
    - 例
  - 第11章：Paxos
    - 問題
    - 解決策
    - 例
  - 複製ログ）
    - 問題
    - 解決策
    - 例
  - 単一の更新キュー）
    - 問題
    - 解決策
    - 例
  - リクエスト待機リスト）
    - 問題
    - 解決策
    - 例
  - 冪等なレシーバー）
    - 問題
    - 解決策
    - 例
  - フォロワーによる読み取り）
    - 問題
    - 解決策
    - 例
  - バージョン付きの値）
    - 問題
    - 解決策
    - 例
  - バージョンベクトル）
    - 問題
    - 解決策
    - 例
- 第III部：データパーティショニングのパターン
  - 固定パーティション）
    - 問題
    - 解決策
    - 例
  - キーレンジパーティション）
    - 問題
    - 解決策
    - 例
  - 2フェーズコミット）
    - 問題
    - 解決策
    - 例
- 第IV部：分散時間のパターン
  - Lamport クロック）
    - 問題
    - 解決策
    - 例
  - ハイブリッドクロック）
    - 問題
    - 解決策
    - 例
  - クロック上限に基づく待機）
    - 問題
    - 解決策
    - 例
- 第V部：クラスター管理のパターン
  - 整合性のあるコア）
    - 問題
    - 解決策
    - 例
  - リース）
    - 問題
    - 解決策
    - 例
  - 状態の監視）
    - 問題
    - 解決策
    - 例
  - ゴシップ伝播）
    - 問題
    - 解決策
    - 例
  - 創発的リーダー）
    - 問題
    - 解決策
    - 例
- 第VI部：ノード間通信のパターン
  - 単一ソケットチャネル）
    - 問題
    - 解決策
    - 例
  - リクエストバッチ）
    - 問題
    - 解決策
    - 例
  - リクエストパイプライン）
    - 問題
    - 解決策
    - 例
- 参考文献
- 索引

### 注記

注記: 公式目次では Chapter 1 の "Replication: Masking Failures" 配下の小見出し等は目次に載っていないため、ここにも載せていない。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。


### 序文

（未確認）

### まえがき

（未確認）

### 謝辞

（未確認）

### 著者紹介

（未確認）

### 第I部：物語

（未確認）

### 第II部：データレプリケーションのパターン

（未確認）

### 第III部：データパーティショニングのパターン

（未確認）

### 第IV部：分散時間のパターン

（未確認）

### 第V部：クラスター管理のパターン

（未確認）

### 第VI部：ノード間通信のパターン

（未確認）

### 参考文献

（未確認）

### 索引

（未確認）
