---
id: site-reliability-engineering
status: undecided
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Site Reliability Engineering: How Google Runs Production Systems"
    authors: ["Betsy Beyer", "Chris Jones", "Jennifer Petoff", "Niall Richard Murphy"]
    publisher: "O'Reilly Media"
    year: 2016
    reference: true
    formats:
      - format: print
        isbn: "9781491929124"
      - format: ebook
        isbn: "9781491929117"
  - lang: ja
    edition: null
    based_on_edition: 1
    title: "SRE サイトリライアビリティエンジニアリング ―Googleの信頼性を支えるエンジニアリングチーム"
    authors: ["Betsy Beyer", "Chris Jones", "Jennifer Petoff", "Niall Richard Murphy"]
    publisher: "オライリー・ジャパン"
    year: 2017
    reference: false
    formats:
      - format: print
        isbn: "9784873117911"
---

# Site Reliability Engineering: How Google Runs Production Systems

## 概要

Google の Site Reliability Engineering（SRE）チームの主要メンバーが、大規模な本番システムをソフトウェアエンジニアリングの手法で運用する方法を、原則と実践の両面からまとめた書籍である。信頼性を100%に近づけるのではなく、リスク受容・サービスレベル目標・エラーバジェットで許容水準を定め、トイルの削減、監視、アラート、オンコール、インシデント管理、ポストモーテムといった日常運用と、負荷分散・過負荷対策・データ整合性などの大規模分散システムの設計・運用を扱う。あわせて、SRE チームの育成、割り込みへの対処、他チームとの連携といった管理面にも章を割いている。

## 判定

規模は大規模前提だが考え方は読み替え可能。SaaS 公開時に SLO とエラーバジェットの概念取り込みで再判定するため保留した（2026-11-19 判定）。目次を読んでから判断する（2026-12-08）。

## 書誌メモ

書誌情報は2026-12-08に出版社ページ等で確認した。英語版は First Edition（2016年、O'Reilly の書籍ページの Published は 2016-04-06）。日本語版は2017年刊で、監訳は澤田武男・関根達夫・細川一茂・矢吹大輔、訳は Sky株式会社 玉川竜司。日本語版の電子版ISBNは確認できていないため、formats は紙のみとした。
電子版ISBN 9781491929117 は O'Reilly のオンライン版（library）の書籍ページURLに含まれる主ISBNだが、形式名（EPUB／PDF等）を明示する一次情報は未確認のため、形式の内訳は書いていない。
日本語版の翻訳元が英語版 First Edition である旨の明記は、奥付・原書大扉では確認できていない。判定根拠は次のとおり：日本語版奥付は「株式会社オライリー・ジャパンが O'Reilly Media, Inc. との許諾に基づき翻訳したもの」とし、原書大扉に原書名 *Site Reliability Engineering* と編者4名を掲げる。図書館書誌（東京都立図書館・横浜市立図書館等）は原タイトルを *Site reliability engineering* と注記する。日本語版発行（2017年8月）時点で存在した英語版は2016年刊の First Edition のみであり、第2版は2026年刊である。版の特定は発行時期と原書名・編者の一致による判定である。
2026年刊行の第2版（2nd Edition）が O'Reilly に存在するが、本ファイルの対象は First Edition であり、第2版は対象外とした。
日本語版の発行日は奥付では2017年8月16日初版第1刷発行だが、O'Reilly オンライン版の Published 表記は 2017-08-10 で、奥付と6日ずれる。
前付け（Foreword、Preface）と付録（Appendix A〜F、Bibliography）は章止まりで、節見出しは未確認（付録・文献一覧は節構成を持たない前提だが、未確認として明記する）。
出典（O'Reilly 英語版オンライン版）: https://www.oreilly.com/library/view/site-reliability-engineering/9781491929117/
出典（Google Books 紙版書誌）: https://books.google.com/books?id=81UrjwEACAAJ
出典（O'Reilly 日本語版オンライン版・奥付）: https://www.oreilly.com/library/view/sre-saitoriraiabiriteienziniaringu-googlenoxin-lai-xing-wozhi-eruenziniaringutimu/9784873117911/colophon.xhtml
出典（O'Reilly 日本語版オンライン版・原書大扉）: https://www.oreilly.com/library/view/sre-saitoriraiabiriteienziniaringu-googlenoxin-lai-xing-wozhi-eruenziniaringutimu/9784873117911/front2.xhtml
出典（東京都立図書館 書誌）: https://catalog.library.metro.tokyo.lg.jp/winj/opac/switch-detail-iccap.do?bibid=1153046740
出典（横浜市立図書館 書誌）: https://opac.lib.city.yokohama.lg.jp/winj/opac/switch-detail-iccap.do?bibid=1113513242
目次の出典（sre.google Table of Contents、部・章構成。節見出しは sre.google の各章ページで確認した）: https://sre.google/sre-book/table-of-contents/

## 目次 (en)

英語版 First Edition（O'Reilly Media, 2016）の目次。出典は sre.google 公開版で、部・章構成は Table of Contents ページ、節見出しは各章ページの見出し（h2 相当）による（節の下位見出しは対象外）。

- Foreword
- Preface
- Part I. Introduction
  - 1. Introduction
    - The Sysadmin Approach to Service Management
    - Google’s Approach to Service Management: Site Reliability Engineering
    - Tenets of SRE
    - The End of the Beginning
  - 2. The Production Environment at Google, from the Viewpoint of an SRE
    - Hardware
    - System Software That "Organizes" the Hardware
    - Other System Software
    - Our Software Infrastructure
    - Our Development Environment
    - Shakespeare: A Sample Service
- Part II. Principles
  - 3. Embracing Risk
    - Managing Risk
    - Measuring Service Risk
    - Risk Tolerance of Services
    - Motivation for Error Budgets
  - 4. Service Level Objectives
    - Service Level Terminology
    - Indicators in Practice
    - Objectives in Practice
    - Agreements in Practice
  - 5. Eliminating Toil
    - Toil Defined
    - Why Less Toil Is Better
    - What Qualifies as Engineering?
    - Is Toil Always Bad?
    - Conclusion
  - 6. Monitoring Distributed Systems
    - Definitions
    - Why Monitor?
    - Setting Reasonable Expectations for Monitoring
    - Symptoms Versus Causes
    - Black-Box Versus White-Box
    - The Four Golden Signals
    - Worrying About Your Tail (or, Instrumentation and Performance)（尾部を気にする
    - Choosing an Appropriate Resolution for Measurements
    - As Simple as Possible, No Simpler
    - Tying These Principles Together
    - Monitoring for the Long Term
    - Conclusion
  - 7. The Evolution of Automation at Google
    - The Value of Automation
    - The Value for Google SRE
    - The Use Cases for Automation
    - Automate Yourself Out of a Job: Automate ALL the Things!
    - Soothing the Pain: Applying Automation to Cluster Turnups
    - Borg: Birth of the Warehouse-Scale Computer
    - Reliability Is the Fundamental Feature
    - Recommendations
  - 8. Release Engineering
    - Philosophy
    - Continuous Build and Deployment
    - Configuration Management
    - Conclusions
  - 9. Simplicity
    - System Stability Versus Agility
    - The Virtue of Boring
    - I Won’t Give Up My Code!
    - The "Negative Lines of Code" Metric
    - Minimal APIs
    - Modularity
    - Release Simplicity
    - A Simple Conclusion
- Part III. Practices
  - 10. Practical Alerting
    - The Rise of Borgmon
    - Instrumentation of Applications
    - Collection of Exported Data
    - Storage in the Time-Series Arena
    - Labels and Vectors
    - Rule Evaluation
    - Sharding the Monitoring Topology
    - Black-Box Monitoring
    - Maintaining the Configuration
    - Ten Years On…
  - 11. Being On-Call
    - Introduction
    - Life of an On-Call Engineer
    - Balanced On-Call
    - Feeling Safe
    - Avoiding Inappropriate Operational Load
    - Conclusions
  - 12. Effective Troubleshooting
    - Theory
    - In Practice
    - Negative Results Are Magic
    - Case Study
    - Making Troubleshooting Easier
    - Conclusion
  - 13. Emergency Response
    - What to Do When Systems Break
    - Test-Induced Emergency
    - Change-Induced Emergency
    - Process-Induced Emergency
    - All Problems Have Solutions
    - Learn from the Past. Don’t Repeat It.
    - Conclusion
  - 14. Managing Incidents
    - Unmanaged Incidents
    - The Anatomy of an Unmanaged Incident
    - Elements of Incident Management Process
    - A Recognized Command Post
    - Clear, Live Handoff
    - A Managed Incident
    - When to Declare an Incident
    - In Summary
  - 15. Postmortem Culture: Learning from Failure
    - Google’s Postmortem Philosophy
    - Introducing a Postmortem Culture
    - Conclusion and Ongoing Improvements
  - 16. Tracking Outages
    - Escalator
  - 17. Testing for Reliability
    - Types of Software Testing
    - Creating a Test and Build Environment
    - Testing at Scale
    - Conclusion
  - 18. Software Engineering in SRE
    - Why Is Software Engineering Within SRE Important?
    - Auxon Case Study: Project Background and Problem Space
    - Intent-Based Capacity Planning
    - Requirements and Implementation: Successes and Lessons Learned
    - Raising Awareness and Driving Adoption
    - Fostering Software Engineering in SRE
    - Successfully Building a Software Engineering Culture in SRE: Staffing and Development Time
    - Conclusions
  - 19. Load Balancing at the Frontend
    - Power Isn’t the Answer
    - Load Balancing at the Virtual IP Address
  - 20. Load Balancing in the Datacenter
    - The Ideal Case
    - Identifying Bad Tasks: Flow Control and Lame Ducks
    - Limiting the Connections Pool with Subsetting
    - Load Balancing Policies
  - 21. Handling Overload
    - The Pitfalls of "Queries per Second"
    - Per-Customer Limits
    - Criticality
    - Utilization Signals
    - Handling Overload Errors
    - Load from Connections
    - Conclusions
  - 22. Addressing Cascading Failures
    - Causes of Cascading Failures and Designing to Avoid Them
    - Preventing Server Overload
    - Latency and Deadlines
    - Slow Startup and Cold Caching
    - Triggering Conditions for Cascading Failures
    - Testing for Cascading Failures
    - Test Until Failure and Beyond
  - 23. Managing Critical State: Distributed Consensus for Reliability
    - Motivating the Use of Consensus: Distributed Systems Coordination Failure
    - How Distributed Consensus Works
    - System Architecture Patterns for Distributed Consensus
    - Reliable Replicated Datastores and Configuration Stores
    - Distributed Coordination and Locking Services
    - Reliable Distributed Queuing and Messaging
    - Distributed Consensus Performance
    - Distributed Consensus Performance and Network Latency
    - Deploying Distributed Consensus-Based Systems
    - Capacity and Load Balancing
    - Monitoring Distributed Consensus Systems
    - Conclusion
  - 24. Distributed Periodic Scheduling with Cron
    - Cron
    - Cron Jobs and Idempotency
    - Cron at Large Scale
    - Building Cron at Google
    - The Roles of the Leader and the Follower
    - Summary
  - 25. Data Processing Pipelines
    - Origin of the Pipeline Design Pattern
    - Initial Effect of Big Data on the Simple Pipeline Pattern
    - Challenges with the Periodic Pipeline Pattern
    - Trouble Caused By Uneven Work Distribution
    - Drawbacks of Periodic Pipelines in Distributed Environments
    - Introduction to Google Workflow
    - Stages of Execution in Workflow
    - Ensuring Business Continuity
    - Summary and Concluding Remarks
  - 26. Data Integrity: What You Read Is What You Wrote
    - Data Integrity’s Strict Requirements
    - Google SRE Objectives in Maintaining Data Integrity and Availability
    - How Google SRE Faces the Challenges of Data Integrity
    - Case Studies
    - General Principles of SRE as Applied to Data Integrity
    - Conclusion
  - 27. Reliable Product Launches at Scale
    - Launch Coordination Engineering
    - Setting Up a Launch Process
    - Developing a Launch Checklist
    - Selected Techniques for Reliable Launches
    - Development of LCE
    - Conclusion
- Part IV. Management
  - 28. Accelerating SREs to On-Call and Beyond
    - You’ve Hired Your Next SRE(s), Now What?
    - Initial Learning Experiences: The Case for Structure Over Chaos
    - Creating Stellar Reverse Engineers and Improvisational Thinkers
    - Five Practices for Aspiring On-Callers
    - On-Call and Beyond: Rites of Passage, and Practicing Continuing Education
    - Closing Thoughts
  - 29. Dealing with Interrupts
    - Managing Operational Load
    - Factors in Determining How Interrupts Are Handled
    - Imperfect Machines
  - 30. Embedding an SRE to Recover from Operational Overload
    - Phase 1: Learn the Service and Get Context
    - Phase 2: Sharing Context
    - Phase 3: Driving Change
    - Conclusion
  - 31. Communication and Collaboration in SRE
    - Communications: Production Meetings
    - Collaboration within SRE
    - Case Study of Collaboration in SRE: Viceroy
    - Collaboration Outside SRE
    - Case Study: Migrating DFP to F1
    - Conclusion
  - 32. The Evolving SRE Engagement Model
    - SRE Engagement: What, How, and Why
    - The PRR Model
    - The SRE Engagement Model
    - Production Readiness Reviews: Simple PRR Model
    - Evolving the Simple PRR Model: Early Engagement
    - Evolving Services Development: Frameworks and SRE Platform
    - Conclusion
- Part V. Conclusions
  - 33. Lessons Learned from Other Industries
    - Meet Our Industry Veterans
    - Preparedness and Disaster Testing
    - Postmortem Culture
    - Automating Away Repetitive Work and Operational Overhead
    - Structured and Rational Decision Making
    - Conclusions
  - 34. Conclusion
- Appendix A. Availability Table
- Appendix B. A Collection of Best Practices for Production Services
- Appendix C. Example Incident State Document
- Appendix D. Example Postmortem
- Appendix E. Launch Coordination Checklist
- Appendix F. Example Production Meeting Minutes
- Bibliography

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 序文
- まえがき
- 第I部. 導入
  - 1. 導入
    - システム管理者によるサービス管理のアプローチ
    - Googleのサービス管理へのアプローチ：Site Reliability Engineering
    - SREの原則
    - 始まりの終わり
  - 2. SREの視点から見たGoogleの本番環境
    - ハードウェア
    - ハードウェアを「組織化」するシステムソフトウェア
    - その他のシステムソフトウェア
    - 私たちのソフトウェアインフラストラクチャ
    - 私たちの開発環境
    - Shakespeare：サンプルサービス
- 第II部. 原則
  - 3. リスクを受け入れる
    - リスクの管理
    - サービスリスクの測定
    - サービスのリスク許容度
    - エラーバジェットの動機
  - 4. サービスレベル目標
    - サービスレベルの用語
    - 実践における指標
    - 実践における目標
    - 実践における合意
  - 5. トイルの排除
    - トイルの定義
    - トイルが少ない方がよい理由
    - 何がエンジニアリングに当たるか？
    - トイルは常に悪いのか？
    - 結論
  - 6. 分散システムの監視
    - 定義
    - なぜ監視するのか？
    - 監視に対する妥当な期待の設定
    - 症状と原因
    - ブラックボックスとホワイトボックス
    - 4つのゴールデンシグナル
    - あるいは計装と性能）
    - 測定に適切な解像度の選択
    - 可能な限り単純に、それ以上単純にしない
    - これらの原則を結び付ける
    - 長期的な監視
    - 結論
  - 7. Googleにおける自動化の進化
    - 自動化の価値
    - Google SREにとっての価値
    - 自動化のユースケース
    - 自分の仕事を自動化でなくす：すべてを自動化せよ！
    - 痛みを和らげる：クラスタ立ち上げへの自動化の適用
    - Borg：ウェアハウススケールコンピュータの誕生
    - 信頼性は基本機能である
    - 推奨事項
  - 8. リリースエンジニアリング
    - 哲学
    - 継続的ビルドとデプロイ
    - 設定管理
    - 結論
  - 9. 単純さ
    - システムの安定性と機敏性
    - 退屈であることの美徳
    - 自分のコードは手放さない！
    - 「負のコード行数」指標
    - 最小限のAPI
    - モジュール性
    - リリースの単純さ
    - 単純な結論
- 第III部. 実践
  - 10. 実践的なアラート
    - Borgmonの台頭
    - アプリケーションの計装
    - エクスポートされたデータの収集
    - 時系列アリーナにおける保存
    - ラベルとベクトル
    - ルールの評価
    - 監視トポロジのシャーディング
    - ブラックボックス監視
    - 設定の維持
    - 10年後…
  - 11. オンコールであること
    - 導入
    - オンコールエンジニアの生活
    - バランスの取れたオンコール
    - 安全だと感じること
    - 不適切な運用負荷の回避
    - 結論
  - 12. 効果的なトラブルシューティング
    - 理論
    - 実践において
    - 否定的な結果は魔法である
    - 事例研究
    - トラブルシューティングを容易にする
    - 結論
  - 13. 緊急対応
    - システムが壊れたときにすべきこと
    - テスト起因の緊急事態
    - 変更起因の緊急事態
    - プロセス起因の緊急事態
    - すべての問題には解決策がある
    - 過去から学ぶ。繰り返さない。
    - 結論
  - 14. インシデントの管理
    - 管理されていないインシデント
    - 管理されていないインシデントの解剖
    - インシデント管理プロセスの要素
    - 認識された指揮所
    - 明確でリアルタイムの引き継ぎ
    - 管理されたインシデント
    - インシデントを宣言すべきとき
    - まとめ
  - 15. ポストモーテム文化：失敗から学ぶ
    - Googleのポストモーテム哲学
    - ポストモーテム文化の導入
    - 結論と継続的改善
  - 16. 障害の追跡
    - Escalator
  - 17. 信頼性のためのテスト
    - ソフトウェアテストの種類
    - テスト・ビルド環境の作成
    - 大規模なテスト
    - 結論
  - 18. SREにおけるソフトウェアエンジニアリング
    - SRE内部のソフトウェアエンジニアリングが重要な理由
    - Auxon事例研究：プロジェクトの背景と問題空間
    - 意図ベースのキャパシティプランニング
    - 要件と実装：成功と得られた教訓
    - 認知を高め採用を推進する
    - SREにおけるソフトウェアエンジニアリングの育成
    - SREにおけるソフトウェアエンジニアリング文化の構築成功：人員配置と開発時間
    - 結論
  - 19. フロントエンドにおける負荷分散
    - 電力が答えではない
    - 仮想IPアドレスにおける負荷分散
  - 20. データセンターにおける負荷分散
    - 理想的なケース
    - 不良タスクの特定：フロー制御とLame Duck
    - サブセット化による接続プールの制限
    - 負荷分散ポリシー
  - 21. 過負荷への対処
    - 「クエリ/秒」の落とし穴
    - 顧客ごとの制限
    - 重要度
    - 使用率シグナル
    - 過負荷エラーの処理
    - 接続からの負荷
    - 結論
  - 22. カスケード障害への対処
    - カスケード障害の原因と回避するための設計
    - サーバー過負荷の防止
    - レイテンシとデッドライン
    - 遅い起動とコールドキャッシュ
    - カスケード障害の引き金となる条件
    - カスケード障害のテスト
    - 障害が起きるまで、そしてその先までテストする
  - 23. 重要な状態の管理：信頼性のための分散合意
    - 合意の利用を動機付ける：分散システムの調整障害
    - 分散合意の仕組み
    - 分散合意のためのシステムアーキテクチャパターン
    - 信頼できる複製データストアと設定ストア
    - 分散調整・ロックサービス
    - 信頼できる分散キューイングとメッセージング
    - 分散合意の性能
    - 分散合意の性能とネットワークレイテンシ
    - 分散合意ベースのシステムのデプロイ
    - キャパシティと負荷分散
    - 分散合意システムの監視
    - 結論
  - 24. Cronによる分散定期スケジューリング
    - Cron
    - Cronジョブと冪等性
    - 大規模なCron
    - GoogleにおけるCronの構築
    - リーダーとフォロワーの役割
    - まとめ
  - 25. データ処理パイプライン
    - パイプラインデザインパターンの起源
    - 単純なパイプラインパターンに対するビッグデータの初期の影響
    - 定期パイプラインパターンの課題
    - 不均一な作業配分によって引き起こされる問題
    - 分散環境における定期パイプラインの欠点
    - Google Workflowの紹介
    - Workflowにおける実行の段階
    - 事業継続性の確保
    - まとめと結びの言葉
  - 26. データ整合性：読んだものは書いたものである
    - データ整合性の厳格な要件
    - データ整合性と可用性の維持におけるGoogle SREの目標
    - Google SREがデータ整合性の課題にどう向き合うか
    - 事例研究
    - データ整合性に適用されるSREの一般原則
    - 結論
  - 27. 大規模な信頼できる製品ローンチ
    - ローンチ調整エンジニアリング
    - ローンチプロセスの設定
    - ローンチチェックリストの作成
    - 信頼できるローンチのための選ばれた技法
    - LCEの開発
    - 結論
- 第IV部. 管理
  - 28. SREをオンコールとその先へ加速させる
    - 次のSREを採用した、次は何か？
    - 初期の学習体験：混沌より構造を支持する論拠
    - 優れたリバースエンジニアと即興的思考者の育成
    - オンコール志望者のための5つの実践
    - オンコールとその先：通過儀礼と継続教育の実践
    - 結びの考え
  - 29. 割り込みへの対処
    - 運用負荷の管理
    - 割り込みの扱い方を決める要因
    - 不完全なマシン
  - 30. 運用過負荷から回復するためのSREの組み込み
    - フェーズ1：サービスを学び文脈を得る
    - フェーズ2：文脈の共有
    - フェーズ3：変化の推進
    - 結論
  - 31. SREにおけるコミュニケーションと協働
    - コミュニケーション：本番会議
    - SRE内部での協働
    - SREにおける協働の事例研究：Viceroy
    - SRE外部との協働
    - 事例研究：DFPからF1への移行
    - 結論
  - 32. 進化するSRE関与モデル
    - SREの関与：何を、どのように、なぜ
    - PRRモデル
    - SRE関与モデル
    - 本番準備レビュー：単純なPRRモデル
    - 単純なPRRモデルの進化：早期関与
    - サービス開発の進化：フレームワークとSREプラットフォーム
    - 結論
- 第V部. 結論
  - 33. 他業界から得られた教訓
    - 私たちの業界ベテランに会う
    - 備えと災害テスト
    - ポストモーテム文化
    - 反復作業と運用オーバーヘッドの自動化による排除
    - 構造化された合理的な意思決定
    - 結論
  - 34. 結論
- 付録A. 可用性表
- 付録B. 本番サービスのためのベストプラクティス集
- 付録C. インシデント状態文書の例
- 付録D. ポストモーテムの例
- 付録E. ローンチ調整チェックリスト
- 付録F. 本番会議議事録の例
- 参考文献

### 注記

注記: 第10章は章ページの見出しが "Practical Alerting from Time-Series Data" で、Table of Contents ページの章名 "Practical Alerting" と異なる。第34章は章ページの h2 が章名 "Conclusion" のみで、節見出しは確認されなかった（章止まり）。前付け（Foreword、Preface）と付録（Appendix A〜F、Bibliography）も章止まりで、節見出しは未確認。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。


### 序文

（未確認）

### まえがき

（未確認）

### 第I部. 導入

（未確認）

### 第II部. 原則

（未確認）

### 第III部. 実践

（未確認）

### 第IV部. 管理

（未確認）

### 第V部. 結論

（未確認）

### 付録A. 可用性表

（未確認）

### 付録B. 本番サービスのためのベストプラクティス集

（未確認）

### 付録C. インシデント状態文書の例

（未確認）

### 付録D. ポストモーテムの例

（未確認）

### 付録E. ローンチ調整チェックリスト

（未確認）

### 付録F. 本番会議議事録の例

（未確認）

### 参考文献

（未確認）
