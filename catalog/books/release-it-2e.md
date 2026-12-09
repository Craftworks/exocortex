---
id: release-it-2e
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 2
    title: "Release It!: Design and Deploy Production-Ready Software"
    authors: ["Michael T. Nygard"]
    publisher: "Pragmatic Bookshelf"
    year: 2018
    reference: true
    formats:
      - format: print
        isbn: "9781680502398"
      - format: ebook
        isbn: "9781680504552"
  - lang: ja
    edition: null
    based_on_edition: 1
    title: "Release It! 本番用ソフトウェア製品の設計とデプロイのために"
    authors: ["Michael T. Nygard"]
    publisher: "オーム社"
    year: 2009
    reference: false
    formats:
      - format: print
        isbn: "9784274067495"
---

# Release It!: Design and Deploy Production-Ready Software (2nd Edition)

## 概要

本番システムを運用するエンジニアが、障害の伝播、タイムアウト、リトライ、サーキットブレーカ、容量設計などを通じて、障害が起きても全体が止まらないシステムの設計と運用を学ぶ本。

## 判定

障害は起きる前提で、伝播遮断、容量、切り戻しを設計に組み込む本として採用した（2026-11-19 判定）。

## 書誌メモ

日本語版は英語第1版の翻訳で、第2版とは章構成が異なるため混同防止として載せた。
電子版ISBNが複数あり形式対応は未確認：9781680504521、9781680504538、9781680504545。formats の電子版はO'ReillyオンラインライブラリのISBNとした。
Open Library Work OL8848832W。第2版紙版のEdition ID、LCCN、OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.gbv.de/dms/ilmenau/toc/898405874.PDF
目次の出典: https://www.schweitzer-online.de/ebook/Nygard/Release-It/9781680504521/A44940856/
目次の出典: https://media.pragprog.com/titles/mnee2/intro.pdf

## 目次 (en)

英語第2版（Pragmatic Bookshelf, 2018）の目次。出典は印刷版目次のスキャンで、電子版目次と出版社公式抜粋PDFで照合した。

- Acknowledgments
- Preface
  - Who Should Read This Book
  - How This Book Is Organized
  - About the Case Studies
  - Online Resources
- 1. Living in Production
  - Aiming for the Right Target
  - The Scope of the Challenge
  - A Million Dollars Here, a Million Dollars There
  - Use the Force
  - Pragmatic Architecture
  - Wrapping Up
- Part I — Create Stability
  - 2. Case Study: The Exception That Grounded an Airline
    - The Change Window
    - The Outage
    - Consequences
    - Postmortem
    - Hunting for Clues
    - The Smoking Gun
    - An Ounce of Prevention?
  - 3. Stabilize Your System
    - Defining Stability
    - Extending Your Life Span
    - Failure Modes
    - Stopping Crack Propagation
    - Chain of Failure
    - Wrapping Up
  - 4. Stability Antipatterns
    - Integration Points
    - Chain Reactions
    - Cascading Failures
    - Users
    - Blocked Threads
    - Self-Denial Attacks
    - Scaling Effects
    - Unbalanced Capacities
    - Dogpile（一斉アクセス集中
    - Force Multiplier
    - Slow Responses
    - Unbounded Result Sets
    - Wrapping Up
  - 5. Stability Patterns
    - Timeouts
    - Circuit Breaker
    - Bulkheads
    - Steady State
    - Fail Fast
    - Let It Crash
    - Handshaking
    - Test Harnesses
    - Decoupling Middleware
    - Shed Load
    - Create Back Pressure
    - Governor（ガバナー
    - Wrapping Up
- Part II — Design for Production
  - 6. Case Study: Phenomenal Cosmic Powers, Itty-Bitty Living Space
    - Baby's First Christmas
    - Taking the Pulse
    - Thanksgiving Day
    - Black Friday
    - Vital Signs
    - Diagnostic Tests
    - Call In a Specialist
    - Compare Treatment Options
    - Does the Condition Respond to Treatment?
    - Winding Down
  - 7. Foundations
    - Networking in the Data Center and the Cloud
    - Physical Hosts, Virtual Machines, and Containers
    - Wrapping Up
  - 8. Processes on Machines
    - Code
    - Configuration
    - Transparency
    - Wrapping Up
  - 9. Interconnect
    - Solutions at Different Scales
    - DNS
    - Load Balancing
    - Demand Control
    - Network Routing
    - Discovering Services
    - Migratory Virtual IP Addresses
    - Wrapping Up
  - 10. Control Plane
    - How Much Is Right for You?
    - Mechanical Advantage
    - Platform and Ecosystem
    - Development Is Production
    - System-Wide Transparency
    - Configuration Services
    - Provisioning and Deployment Services
    - Command and Control
    - The Platform Players
    - The Shopping List
    - Wrapping Up
  - 11. Security
    - The OWASP Top 10
    - The Principle of Least Privilege
    - Configured Passwords
    - Security as an Ongoing Process
    - Wrapping Up
- Part III — Deliver Your System
  - 12. Case Study: Waiting for Godot
  - 13. Design for Deployment
    - So Many Machines
    - The Fallacy of Planned Downtime
    - Automated Deployments
    - Continuous Deployment
    - Phases of Deployment
    - Deploy Like the Pros
    - Wrapping Up
  - 14. Handling Versions
    - Help Others Handle Your Versions
    - Handle Others' Versions
    - Wrapping Up
- Part IV — Solve Systemic Problems
  - 15. Case Study: Trampled by Your Own Customers
    - Countdown and Launch
    - Aiming for Quality Assurance
    - Load Testing
    - Murder by the Masses
    - The Testing Gap
    - Aftermath
  - 16. Adaptation
    - Convex Returns（凸のリターン
    - Process and Organization
    - System Architecture
    - Information Architecture
    - Wrapping Up
  - 17. Chaos Engineering
    - Breaking Things to Make Them Better
    - Antecedents of Chaos Engineering
    - The Simian Army（サルの軍団
    - Adopting Your Own Monkey
    - Disaster Simulations
    - Wrapping Up
- Bibliography
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 謝辞
- まえがき
  - 本書を読むべき人
  - 本書の構成
  - 事例研究について
  - オンラインリソース
- 1. 本番環境で生きる
  - 正しい目標を狙う
  - 課題の範囲
  - ここで100万ドル、あそこで100万ドル
  - フォースを使え
  - 実践的なアーキテクチャ
  - まとめ
- 第I部 — 安定性を生み出す
  - 2. 事例研究：航空会社を運航停止に追い込んだ例外
    - 変更ウィンドウ
    - 障害
    - 影響
    - 事後検証
    - 手がかり探し
    - 決定的証拠
    - 少量の予防で十分か？
  - 3. システムを安定させる
    - 安定性の定義
    - 寿命を延ばす
    - 故障モード
    - ひび割れの伝播を止める
    - 故障の連鎖
    - まとめ
  - 4. 安定性のアンチパターン
    - 統合ポイント
    - 連鎖反応
    - カスケード障害
    - ユーザー
    - ブロックされたスレッド
    - 自己誘発型のサービス拒否攻撃
    - スケーリングの影響
    - 容量の不均衡
    - Dogpile）
    - 力の増幅要因
    - 遅い応答
    - 上限のない結果セット
    - まとめ
  - 5. 安定性のパターン
    - タイムアウト
    - サーキットブレーカ
    - 隔壁
    - 定常状態
    - フェイルファスト
    - クラッシュさせる
    - ハンドシェイク
    - テストハーネス
    - ミドルウェアによる分離
    - 負荷を落とす
    - バックプレッシャーを作る
    - 調速機）
    - まとめ
- 第II部 — 本番環境のための設計
  - 6. 事例研究：驚異的な宇宙の力、ちっぽけな生活空間
    - 赤ちゃんの初めてのクリスマス
    - 脈を測る
    - 感謝祭の日
    - ブラックフライデー
    - バイタルサイン
    - 診断テスト
    - 専門家を呼ぶ
    - 治療法の選択肢を比較する
    - 症状は治療に反応するか？
    - 収束に向かう
  - 7. 基礎
    - データセンターとクラウドにおけるネットワーク
    - 物理ホスト、仮想マシン、コンテナ
    - まとめ
  - 8. マシン上のプロセス
    - コード
    - 設定
    - 透明性
    - まとめ
  - 9. 相互接続
    - 異なる規模での解決策
    - DNS
    - 負荷分散
    - 需要制御
    - ネットワークルーティング
    - サービスの発見
    - 移動する仮想IPアドレス
    - まとめ
  - 10. コントロールプレーン
    - どれくらいがあなたに適切か？
    - てこの原理による優位性
    - プラットフォームとエコシステム
    - 開発は本番である
    - システム全体の透明性
    - 設定サービス
    - プロビジョニングとデプロイのサービス
    - 指揮統制
    - プラットフォームの担い手
    - 買い物リスト
    - まとめ
  - 11. セキュリティ
    - OWASP Top 10
    - 最小権限の原則
    - 設定されたパスワード
    - 継続的なプロセスとしてのセキュリティ
    - まとめ
- 第III部 — システムを届ける
  - 12. 事例研究：ゴドーを待ちながら
  - 13. デプロイのための設計
    - これほど多くのマシン
    - 計画停止の誤謬
    - 自動化されたデプロイ
    - 継続的デプロイ
    - デプロイの段階
    - プロのようにデプロイする
    - まとめ
  - 14. バージョンの扱い
    - 他者があなたのバージョンを扱えるよう助ける
    - 他者のバージョンを扱う
    - まとめ
- 第IV部 — システム的な問題を解く
  - 15. 事例研究：自社の顧客に踏みつけられて
    - カウントダウンとローンチ
    - 品質保証を狙う
    - 負荷テスト
    - 大衆による殺人
    - テストの空白
    - その後
  - 16. 適応
    - Convex Returns）
    - プロセスと組織
    - システムアーキテクチャ
    - 情報アーキテクチャ
    - まとめ
  - 17. カオスエンジニアリング
    - 良くするために壊す
    - カオスエンジニアリングの前史
    - Simian Army）
    - 自分のサルを迎える
    - 災害シミュレーション
    - まとめ
- 参考文献
- 索引

### 注記

注記: 第1章は Part I の前に置かれている。第12章には目次上の節見出しがない。Preface の小見出し4件は電子版目次にのみ現れ、印刷版目次スキャンでは Preface までしか載っていない。部見出しの区切りは印刷版目次の表記に合わせた（電子版目次ではハイフン表記）。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。


### 謝辞

（未確認）

### まえがき

（未確認）

### 1. 本番環境で生きる

QA合格は本番準備完了ではない。本番での数年間の運用を設計目標にし、ダウンタイムや障害対応の累積コストまで含めて設計判断を評価すべきだと説く。

### 第I部 — 安定性を生み出す

障害は連鎖として捉え、統合点を最大の発生源とみなす。タイムアウト、サーキットブレーカー、バルクヘッド等を組み合わせ、連鎖を局所に閉じ込める。

### 第II部 — 本番環境のための設計

ネットワーク、プロセス、相互接続、コントロールプレーン、セキュリティを層として設計し、監視や設定などの運用操作自体をシステムの一部として扱う。

### 第III部 — システムを届ける

デプロイとバージョン互換を運用の工夫ではなくソフトウェアの機能として設計する。段階的な投入と戻し、スキーマの拡張と収縮、混在期間の前提を組み込む。

### 第IV部 — システム的な問題を解く

フィードバックの速さに合わせて適応できる構造を保ち、カオスエンジニアリングの意図的な障害注入で、想定の穴と連鎖の未知の経路を事前に見つける。

### 参考文献

（未確認）

### 索引

（未確認）
