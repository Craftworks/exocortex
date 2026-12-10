---
id: observability-engineering
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Observability Engineering: Achieving Production Excellence"
    authors: ["Charity Majors", "Liz Fong-Jones", "George Miranda"]
    publisher: "O'Reilly Media"
    year: 2022
    reference: true
    formats:
      - format: print
        isbn: "9781492076445"
      - format: ebook
        isbn: "9781492076391"
  - lang: ja
    edition: null
    based_on_edition: 1
    title: "オブザーバビリティ・エンジニアリング"
    authors: ["Charity Majors", "Liz Fong-Jones", "George Miranda"]
    publisher: "オライリー・ジャパン"
    year: 2023
    reference: false
    formats:
      - format: print
        isbn: "9784814400126"
---

# Observability Engineering: Achieving Production Excellence

## 概要

「監視」と「可観測性」を区別し、未知の障害を後追いで切り分けられる記録の設計を説く本。

## 判定

監視と可観測性を区別し、未知の障害を後追いで切り分けられる記録の設計を説く本として採用した（2026-11-19 判定。取り込みは選択読みとジャストインタイム）。

## 書誌メモ

電子版はVitalSourceが eTextbook として提示するISBNとした。電子版ISBNが複数あり形式対応は未確認：9781492076438、9781492076414、9781492076407。
英語版第2版（2026年、紙ISBN 9781098179922）が既に刊行されている。対象は2022年の第1版である。
OCLC 1315555871（英語版第1版）、on1375006338（日本語版）。LCCN・Open Library IDは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.oreilly.com/library/view/observability-engineering/9781492076438/
目次の出典: https://www.shroffpublishers.com/books/9789355422996/
目次の出典: https://books.google.com/books/about/Observability_Engineering.html?id=KGZuEAAAQBAJ
目次の出典: https://www.gabormelli.com/RKB/2022_ObservabilityEngineering

## 目次 (en)

英語版第1版（O'Reilly、2022年）の目次。出典は O'Reilly 書籍ページ、Shroff Publishers 商品ページ、Google Books、および目次全文の転記で、節見出しは目次の転記と O'Reilly の章ページ見出しで照合した。

- Foreword
- Preface
- Part I. The Path to Observability
  - 1. What Is Observability?
    - The Mathematical Definition of Observability
    - Applying Observability to Software Systems
    - Mischaracterizations About Observability for Software
    - Why Observability Matters Now
    - Is This Really the Best Way?
    - Why Are Metrics and Monitoring Not Enough?
    - Debugging with Metrics Versus Observability
    - The Role of Cardinality
    - The Role of Dimensionality
    - Debugging with Observability
    - Observability Is for Modern Systems
    - Conclusion
  - 2. How Debugging Practices Differ Between Observability and Monitoring
    - How Monitoring Data Is Used for Debugging
    - Troubleshooting Behaviors When Using Dashboards
    - The Limitations of Troubleshooting by Intuition
    - Traditional Monitoring Is Fundamentally Reactive
    - How Observability Enables Better Debugging
    - Conclusion
  - 3. Lessons from Scaling Without Observability
    - An Introduction to Parse
    - Scaling at Parse
    - The Evolution Toward Modern Systems
    - The Evolution Toward Modern Practices
    - Shifting Practices at Parse
    - Conclusion
  - 4. How Observability Relates to DevOps, SRE, and Cloud Native
    - Cloud Native, DevOps, and SRE in a Nutshell
    - Observability: Debugging Then Versus Now
    - Observability Empowers DevOps and SRE Practices
    - Conclusion
- Part II. Fundamentals of Observability
  - 5. Structured Events Are the Building Blocks of Observability
    - Debugging with Structured Events
    - The Limitations of Metrics as a Building Block
    - The Limitations of Traditional Logs as a Building Block
    - Unstructured Logs
    - Structured Logs
    - Properties of Events That Are Useful in Debugging
    - Conclusion
  - 6. Stitching Events into Traces
    - Distributed Tracing and Why It Matters Now
    - The Components of Tracing
    - Instrumenting a Trace the Hard Way
    - Adding Custom Fields into Trace Spans
    - Stitching Events into Traces
    - Conclusion
  - 7. Instrumentation with OpenTelemetry
    - A Brief Introduction to Instrumentation
    - Open Instrumentation Standards
    - Instrumentation Using Code-Based Examples
    - Start with Automatic Instrumentation
    - Add Custom Instrumentation
    - Send Instrumentation Data to a Backend System
    - Conclusion
  - 8. Analyzing Events to Achieve Observability
    - Debugging from Known Conditions
    - Debugging from First Principles
    - Using the Core Analysis Loop
    - Automating the Brute-Force Portion of the Core Analysis Loop
    - This Misleading Promise of AIOps
    - Conclusion
  - 9. How Observability and Monitoring Come Together
    - Where Monitoring Fits
    - Where Observability Fits
    - System Versus Software Considerations
    - Assessing Your Organizational Needs
    - Exceptions: Infrastructure Monitoring That Can’t Be Ignored
    - Real-World Examples
    - Conclusion
- Part III. Observability for Teams
  - 10. Applying Observability Practices in Your Team
    - Join a Community Group
    - Start with the Biggest Pain Points
    - Buy Instead of Build
    - Flesh Out Your Instrumentation Iteratively
    - Look for Opportunities to Leverage Existing Efforts
    - Prepare for the Hardest Last Push
    - Conclusion
  - 11. Observability-Driven Development
    - Test-Driven Development
    - Observability in the Development Cycle
    - Determining Where to Debug
    - Debugging in the Time of Microservices
    - How Instrumentation Drives Observability
    - Shifting Observability Left
    - Using Observability to Speed Up Software Delivery
    - Conclusion
  - 12. Using Service-Level Objectives for Reliability
    - Traditional Monitoring Approaches Create Dangerous Alert Fatigue
    - Threshold Alerting Is for Known-Unknowns Only
    - User Experience Is a North Star
    - What Is a Service-Level Objective?
    - Reliable Alerting with SLOs
    - Changing Culture Toward SLO-Based Alerts: A Case Study
    - Conclusion
  - 13. Acting on and Debugging SLO-Based Alerts
    - Alerting Before Your Error Budget Is Empty
    - Framing Time as a Sliding Window
    - Forecasting to Create a Predictive Burn Alert
    - The Lookahead Window
    - The Baseline Window
    - Acting on SLO Burn Alerts
    - Using Observability Data for SLOs Versus Time-Series Data
    - Conclusion
  - 14. Observability and the Software Supply Chain
    - Why Slack Needed Observability
    - Instrumentation: Shared Client Libraries and Dimensions
    - Case Studies: Operationalizing the Supply Chain
    - Understanding Context Through Tooling
    - Embedding Actionable Alerting
    - Understanding What Changed
    - Conclusion
- Part IV. Observability at Scale
  - 15. Build Versus Buy and Return on Investment
    - How to Analyze the ROI of Observability
    - The Real Costs of Building Your Own
    - The Hidden Costs of Using “Free” Software
    - The Benefits of Building Your Own
    - The Risks of Building Your Own
    - The Real Costs of Buying Software
    - The Hidden Financial Costs of Commercial Software
    - The Hidden Nonfinancial Costs of Commercial Software
    - The Benefits of Buying Commercial Software
    - The Risks of Buying Commercial Software
    - Buy Versus Build Is Not a Binary Choice
    - Conclusion
  - 16. Efficient Data Storage
    - The Functional Requirements for Observability
    - Time-Series Databases Are Inadequate for Observability
    - Other Possible Data Stores
    - Data Storage Strategies
    - Case Study: The Implementation of Honeycomb’s Retriever
    - Partitioning Data by Time
    - Storing Data by Column Within Segments
    - Performing Query Workloads
    - Querying for Traces
    - Querying Data in Real Time
    - Making It Affordable with Tiering
    - Making It Fast with Parallelism
    - Dealing with High Cardinality
    - Scaling and Durability Strategies
    - Notes on Building Your Own Efficient Data Store
    - Conclusion
  - 17. Cheap and Accurate Enough: Sampling
    - Sampling to Refine Your Data Collection
    - Using Different Approaches to Sampling
    - Constant-Probability Sampling
    - Sampling on Recent Traffic Volume
    - Sampling Based on Event Content (Keys)
    - Combining per Key and Historical Methods
    - Choosing Dynamic Sampling Options
    - When to Make a Sampling Decision for Traces
    - Translating Sampling Strategies into Code
    - The Base Case
    - Fixed-Rate Sampling
    - Recording the Sample Rate
    - Consistent Sampling
    - Target Rate Sampling
    - Having More Than One Static Sample Rate
    - Sampling by Key and Target Rate
    - Sampling with Dynamic Rates on Arbitrarily Many Keys
    - Putting It All Together: Head and Tail per Key Target Rate Sampling
    - Conclusion
  - 18. Telemetry Management with Pipelines
    - Attributes of Telemetry Pipelines
    - Routing
    - Security and Compliance
    - Workload Isolation
    - Data Buffering
    - Capacity Management
    - Data Filtering and Augmentation
    - Data Transformation
    - Ensuring Data Quality and Consistency
    - Managing a Telemetry Pipeline: Anatomy
    - Challenges When Managing a Telemetry Pipeline
    - Performance
    - Correctness
    - Availability
    - Reliability
    - Isolation
    - Data Freshness
    - Use Case: Telemetry Management at Slack
    - Metrics Aggregation
    - Logs and Trace Events
    - Open Source Alternatives
    - Managing a Telemetry Pipeline: Build Versus Buy
    - Conclusion
- Part V. Spreading Observability Culture
  - 19. The Business Case for Observability
    - The Reactive Approach to Introducing Change
    - The Return on Investment of Observability
    - The Proactive Approach to Introducing Change
    - Introducing Observability as a Practice
    - Using the Appropriate Tools
    - Instrumentation
    - Data Storage and Analytics
    - Rolling Out Tools to Your Teams
    - Knowing When You Have Enough Observability
    - Conclusion
  - 20. Observability’s Stakeholders and Allies
    - Recognizing Nonengineering Observability Needs
    - Creating Observability Allies in Practice
    - Customer Support Teams
    - Customer Success and Product Teams
    - Sales and Executive Teams
    - Using Observability Versus Business Intelligence Tools
    - Query Execution Time
    - Accuracy
    - Recency
    - Structure
    - Time Windows
    - Ephemerality
    - Using Observability and BI Tools Together in Practice
    - Conclusion
  - 21. An Observability Maturity Model
    - A Note About Maturity Models
    - Why Observability Needs a Maturity Model
    - About the Observability Maturity Model
    - Capabilities Referenced in the OMM
    - Respond to System Failure with Resilience
    - Deliver High-Quality Code
    - Manage Complexity and Technical Debt
    - Release on a Predictable Cadence
    - Understand User Behavior
    - Using the OMM for Your Organization
    - Conclusion
  - 22. Where to Go from Here
    - Observability, Then Versus Now
    - Additional Resources
    - Predictions for Where Observability Is Going
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 推薦の言葉
- まえがき
- 第I部 オブザーバビリティへの道
  - 1. オブザーバビリティとは何か
    - オブザーバビリティの数学的定義
    - オブザーバビリティをソフトウェアシステムに適用する
    - ソフトウェアにおけるオブザーバビリティについての誤った特徴づけ
    - なぜ今オブザーバビリティが重要なのか
    - これは本当に最善の方法か
    - なぜメトリクスとモニタリングでは不十分なのか
    - メトリクスによるデバッグとオブザーバビリティによるデバッグの対比
    - カーディナリティの役割
    - ディメンショナリティ［次元性］の役割
    - オブザーバビリティによるデバッグ
    - オブザーバビリティはモダンなシステムのためのもの
    - まとめ
  - 2. オブザーバビリティとモニタリングでデバッグの実践はどう違うか
    - モニタリングデータはデバッグにどう使われるか
    - ダッシュボード使用時のトラブルシューティングの振る舞い
    - 直感によるトラブルシューティングの限界
    - 従来型モニタリングは本質的に事後対応型である
    - オブザーバビリティがより良いデバッグをどう可能にするか
    - まとめ
  - 3. オブザーバビリティなしでスケールしたことからの教訓
    - Parse の紹介
    - Parse におけるスケーリング
    - モダンなシステムへの進化
    - モダンな実践への進化
    - Parse における実践の転換
    - まとめ
  - 4. オブザーバビリティは DevOps、SRE、Cloud Native とどう関係するか
    - Cloud Native、DevOps、SRE の要点
    - オブザーバビリティ：かつてのデバッグと現在のデバッグの対比
    - オブザーバビリティが DevOps と SRE の実践を強化する
    - まとめ
- 第II部 オブザーバビリティの基礎
  - 5. 構造化イベントはオブザーバビリティの構成要素である
    - 構造化イベントによるデバッグ
    - 構成要素としてのメトリクスの限界
    - 構成要素としての従来型ログの限界
    - 非構造化ログ
    - 構造化ログ
    - デバッグに有用なイベントの性質
    - まとめ
  - 6. イベントをつなぎ合わせてトレースにする
    - 分散トレーシングと、なぜ今それが重要なのか
    - トレーシングの構成要素
    - 苦労してトレースを計装する
    - トレーススパンにカスタムフィールドを追加する
    - イベントをつなぎ合わせてトレースにする
    - まとめ
  - 7. OpenTelemetry による計装
    - 計装の簡単な紹介
    - オープンな計装標準
    - コードベースの例を使った計装
    - 自動計装から始める
    - カスタム計装を追加する
    - 計装データをバックエンドシステムに送る
    - まとめ
  - 8. イベントを分析してオブザーバビリティを実現する
    - 既知の条件からのデバッグ
    - 第一原理からのデバッグ
    - コア分析ループを使う
    - コア分析ループの総当たり部分を自動化する
    - AIOps のこの誤解を招く約束
    - まとめ
  - 9. オブザーバビリティとモニタリングはどう組み合わさるか
    - モニタリングが適する場面
    - オブザーバビリティが適する場面
    - システムとソフトウェアの対比における考慮事項
    - 自組織のニーズを評価する
    - 例外：無視できないインフラストラクチャモニタリング
    - 実世界の例
    - まとめ
- 第III部 チームのためのオブザーバビリティ
  - 10. 自チームにオブザーバビリティの実践を適用する
    - コミュニティグループに参加する
    - 最大のペインポイントから始める
    - 作るのではなく買う
    - 計装を反復的に充実させる
    - 既存の取り組みを活かす機会を探す
    - 最も困難な最後のひと押しに備える
    - まとめ
  - 11. オブザーバビリティ駆動開発
    - テスト駆動開発
    - 開発サイクルにおけるオブザーバビリティ
    - どこをデバッグするか決める
    - マイクロサービスの時代のデバッグ
    - 計装がオブザーバビリティをどう駆動するか
    - オブザーバビリティを左にシフトする
    - オブザーバビリティを使ってソフトウェアデリバリーを速める
    - まとめ
  - 12. 信頼性のためにサービスレベル目標を使う
    - 従来型モニタリングのアプローチは危険なアラート疲れを生む
    - 閾値アラートは既知の未知［known-unknowns］専用である
    - ユーザー体験は北極星である
    - サービスレベル目標とは何か
    - SLO による信頼できるアラート
    - SLO ベースのアラートへ文化を変える：ケーススタディ
    - まとめ
  - 13. SLO ベースのアラートに対処し、デバッグする
    - エラーバジェットが尽きる前にアラートする
    - 時間をスライディングウィンドウとして捉える
    - 予測して予測型バーンアラートを作る
    - 先読みウィンドウ［lookahead window］
    - ベースラインウィンドウ
    - SLO バーンアラートに対処する
    - SLO に対するオブザーバビリティデータの使用と時系列データの対比
    - まとめ
  - 14. オブザーバビリティとソフトウェアサプライチェーン
    - なぜ Slack はオブザーバビリティを必要としたか
    - 計装：共有クライアントライブラリとディメンション
    - ケーススタディ：サプライチェーンを運用可能にする
    - ツールを通じてコンテキストを理解する
    - 行動につながるアラートを組み込む
    - 何が変わったかを理解する
    - まとめ
- 第IV部 スケールにおけるオブザーバビリティ
  - 15. 作るか買うかと投資収益率
    - オブザーバビリティの ROI をどう分析するか
    - 自前で作ることの真のコスト
    - 「無料」ソフトウェアを使うことの隠れたコスト
    - 自前で作ることの利点
    - 自前で作ることのリスク
    - ソフトウェアを買うことの真のコスト
    - 商用ソフトウェアの隠れた金銭的コスト
    - 商用ソフトウェアの隠れた非金銭的コスト
    - 商用ソフトウェアを買うことの利点
    - 商用ソフトウェアを買うことのリスク
    - 買うか作るかは二択ではない
    - まとめ
  - 16. 効率的なデータストレージ
    - オブザーバビリティの機能要件
    - 時系列データベースはオブザーバビリティには不十分である
    - その他の可能なデータストア
    - データストレージ戦略
    - ケーススタディ：Honeycomb の Retriever の実装
    - 時間でデータをパーティショニングする
    - セグメント内でカラムごとにデータを保存する
    - クエリワークロードを実行する
    - トレースをクエリする
    - リアルタイムでデータをクエリする
    - 階層化［tiering］で手頃な価格にする
    - 並列化で高速にする
    - 高カーディナリティに対処する
    - スケーリングと耐久性の戦略
    - 自前の効率的なデータストアを作ることについてのノート
    - まとめ
  - 17. 安くて十分に正確：サンプリング
    - データ収集を洗練するためのサンプリング
    - サンプリングへの異なるアプローチを使う
    - 定確率サンプリング
    - 直近のトラフィック量に基づくサンプリング
    - イベント内容［キー］に基づくサンプリング
    - キーごとの手法と履歴に基づく手法を組み合わせる
    - 動的サンプリングのオプションを選ぶ
    - トレースのサンプリング判断をいつ行うか
    - サンプリング戦略をコードに落とし込む
    - ベースケース
    - 固定レートサンプリング
    - サンプルレートを記録する
    - 一貫性のあるサンプリング［consistent sampling］
    - 目標レートサンプリング
    - 静的サンプルレートを複数持つ
    - キーと目標レートによるサンプリング
    - 任意の数のキーに対する動的レートでのサンプリング
    - すべてを組み合わせる：キーごとの目標レートによるヘッド／テールサンプリング
    - まとめ
  - 18. パイプラインによるテレメトリ管理
    - テレメトリパイプラインの属性
    - ルーティング
    - セキュリティとコンプライアンス
    - ワークロード分離
    - データバッファリング
    - キャパシティ管理
    - データのフィルタリングと拡張
    - データ変換
    - データ品質と一貫性を確保する
    - テレメトリパイプラインの管理：構造
    - テレメトリパイプラインを管理する際の課題
    - 性能
    - 正しさ
    - 可用性
    - 信頼性
    - 分離
    - データの鮮度
    - ユースケース：Slack におけるテレメトリ管理
    - メトリクスの集約
    - ログとトレースイベント
    - オープンソースの代替選択肢
    - テレメトリパイプラインの管理：作るか買うか
    - まとめ
- 第V部 オブザーバビリティ文化を広げる
  - 19. オブザーバビリティのビジネスケース
    - 変化を導入する事後対応型アプローチ
    - オブザーバビリティの投資収益率
    - 変化を導入する能動的アプローチ
    - 実践としてオブザーバビリティを導入する
    - 適切なツールを使う
    - 計装
    - データストレージと分析
    - チームにツールを展開する
    - オブザーバビリティが十分になった時点を知る
    - まとめ
  - 20. オブザーバビリティのステークホルダーと味方
    - エンジニアリング以外のオブザーバビリティのニーズを認識する
    - 実践の中でオブザーバビリティの味方を作る
    - カスタマーサポートチーム
    - カスタマーサクセスチームとプロダクトチーム
    - 営業チームと経営陣
    - オブザーバビリティの使用とビジネスインテリジェンスツールの対比
    - クエリ実行時間
    - 正確さ
    - 新しさ［recency］
    - 構造
    - 時間ウィンドウ
    - 一時性［ephemerality］
    - 実践の中でオブザーバビリティと BI ツールを併用する
    - まとめ
  - 21. オブザーバビリティ成熟度モデル
    - 成熟度モデルについてのノート
    - なぜオブザーバビリティに成熟度モデルが必要か
    - オブザーバビリティ成熟度モデルについて
    - OMM で参照される能力
    - レジリエンスをもってシステム障害に対応する
    - 高品質なコードを届ける
    - 複雑さと技術的負債を管理する
    - 予測可能な周期でリリースする
    - ユーザー行動を理解する
    - 自組織のために OMM を使う
    - まとめ
  - 22. ここからどこへ向かうか
    - オブザーバビリティ、かつてと現在の対比
    - 追加リソース
    - オブザーバビリティがどこへ向かうかの予測
- 索引

### 注記

注記: 第2版（2026年、with Austin Parker、Part I. Introduction to Observability から始まる28章構成）とは別物であり、本目次は第1版の Part I. The Path to Observability から始まる22章構成である。
注記: 目次 PDF から取り出したテキストでは節（section）と小節（subsection）のインデント差が失われるため、章配下の見出しはすべて章の1段下に並べた。節／小節の区別は未確認。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。


### 推薦の言葉

（未確認）

### まえがき

（未確認）

### 第I部 オブザーバビリティへの道

可観測性は未知の状態へ後から任意の問いを立てられる性質であり、監視とは分ける。事前集計だけでは未知の障害の共通項を見つけられないと説く部である。

### 第II部 オブザーバビリティの基礎

任意に広い構造化イベントを土台にトレースへつなぎ、計装し、コア分析ループで仮説駆動に調べる。監視と可観測性は分けて使い、両方を持つことが基礎になる。

### 第III部 チームのためのオブザーバビリティ

計装は開発の一部として書き、最大の痛点から反復的に肉付けする。アラートはSLOとエラーバジェットの燃焼に結びつけ、サプライチェーンへも広げる。

### 第IV部 スケールにおけるオブザーバビリティ

高カーディナリティなデータを支える保存とコスト設計を扱い、サンプリングとテレメトリパイプラインで調査可能性を保ちながらコストを制御する部である。

### 第V部 オブザーバビリティ文化を広げる

投資をビジネスケースとして説明し、非エンジニアリング関係者へも広げ、成熟度モデルで進捗を測る。可観測性を組織の文化として定着させる部である。

### 索引

（未確認）
