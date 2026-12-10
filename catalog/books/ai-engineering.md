---
id: ai-engineering
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "AI Engineering: Building Applications with Foundation Models"
    authors: ["Chip Huyen"]
    publisher: "O'Reilly Media"
    year: 2024
    reference: true
    formats:
      - format: print
        isbn: "9781098166304"
      - format: ebook
        isbn: "9781098166267"
  - lang: ja
    edition: null
    based_on_edition: unknown
    title: "AIエンジニアリング ―基盤モデルを用いたAIアプリケーション開発の基礎と実践"
    authors: ["Chip Huyen"]
    publisher: "オライリー・ジャパン"
    year: 2025
    reference: false
    formats:
      - format: print
        isbn: "9784814401383"
---

# AI Engineering: Building Applications with Foundation Models

## 概要

大規模言語モデルなどの基盤モデルを利用したアプリケーションを開発するエンジニアが、 モデル選択、プロンプト、検索拡張生成、ファインチューニング、評価、運用などの技術と システム設計上の判断方法を学ぶ本。

## 判定

今後作るプロダクトは全て AI を組み込むため、推奨の深掘り候補から変更して採用した。AI の rules として採用できる章は少ない見込みという留保付き（2026-11-19 判定）。

## 書誌メモ

英語版は2024年12月に初公開、紙版発売は2025年1月、©2025。出版年は初公開の2024年とした。電子版はEPUBのISBNとした。電子版ISBNが複数あり形式対応は未確認：9781098166274、9781098166298。
日本語版の翻訳元の版数の明記は未確認のため、翻訳元は unknown とした（英語版は第1版のみ確認）。
Open Library Work OL39671094W、Edition OL54058212M。LCCN・OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.shroffpublishers.com/index.php?dispatch=attachments.getfile&attachment_id=3072
目次の出典: https://openlibrary.org/works/OL39671094W/AI_Engineering
目次の出典: https://www.oreilly.com/library/view/ai-engineering/9781098166298/ix01.html

## 目次 (en)

英語版（O'Reilly、2024年公開、著作権表示は2025年）の目次。出典は Shroff Publishers 配布の目次 PDF、Open Library の目次全文、O'Reilly 公式 Index ページ。

- Preface
  - What This Book Is About
  - What This Book Is Not
  - Who This Book Is For
  - Navigating This Book
  - Conventions Used in This Book
  - Using Code Examples
  - O'Reilly Online Learning
  - How to Contact Us
  - Acknowledgments
- 1. Introduction to Building AI Applications with Foundation Models
  - The Rise of AI Engineering
  - From Language Models to Large Language Models
  - From Large Language Models to Foundation Models
  - From Foundation Models to AI Engineering
  - Foundation Model Use Cases
  - Coding
  - Image and Video Production
  - Writing
  - Education
  - Conversational Bots
  - Information Aggregation
  - Data Organization
  - Workflow Automation
  - Planning AI Applications
  - Use Case Evaluation
  - Setting Expectations
  - Milestone Planning
  - Maintenance
  - The AI Engineering Stack
  - Three Layers of the AI Stack
  - AI Engineering Versus ML Engineering
  - AI Engineering Versus Full-Stack Engineering
  - Summary
- 2. Understanding Foundation Models
  - Training Data
  - Multilingual Models
  - Domain-Specific Models
  - Modeling
  - Model Architecture
  - Model Size
  - Post-Training
  - Supervised Finetuning
  - Preference Finetuning
  - Sampling
  - Sampling Fundamentals
  - Sampling Strategies
  - Test Time Compute
  - Structured Outputs
  - The Probabilistic Nature of AI
  - Summary
- 3. Evaluation Methodology
  - Challenges of Evaluating Foundation Models
  - Understanding Language Modeling Metrics
  - Entropy
  - Cross Entropy
  - Bits-per-Character and Bits-per-Byte
  - Perplexity
  - Perplexity Interpretation and Use Cases
  - Exact Evaluation
  - Functional Correctness
  - Similarity Measurements Against Reference Data
  - Introduction to Embedding（埋め込み
  - AI as a Judge
  - Why AI as a Judge?
  - How to Use AI as a Judge
  - Limitations of AI as a Judge
  - What Models Can Act as Judges?
  - Ranking Models with Comparative Evaluation
  - Challenges of Comparative Evaluation
  - The Future of Comparative Evaluation
  - Summary
- 4. Evaluate AI Systems
  - Evaluation Criteria
  - Domain-Specific Capability
  - Generation Capability
  - Instruction-Following Capability
  - Cost and Latency
  - Model Selection
  - Model Selection Workflow
  - Model Build Versus Buy
  - Navigate Public Benchmarks
  - Design Your Evaluation Pipeline
  - Step 1. Evaluate All Components in a System
  - Step 2. Create an Evaluation Guideline
  - Step 3. Define Evaluation Methods and Data
  - Summary
- 5. Prompt Engineering
  - Introduction to Prompting
  - In-Context Learning: Zero-Shot and Few-Shot
  - System Prompt and User Prompt
  - Context Length and Context Efficiency
  - Prompt Engineering Best Practices
  - Write Clear and Explicit Instructions
  - Provide Sufficient Context
  - Break Complex Tasks into Simpler Subtasks
  - Give the Model Time to Think
  - Iterate on Your Prompts
  - Evaluate Prompt Engineering Tools
  - Organize and Version Prompts
  - Defensive Prompt Engineering
  - Proprietary Prompts and Reverse Prompt Engineering
  - Jailbreaking and Prompt Injection
  - Information Extraction
  - Defenses Against Prompt Attacks
  - Summary
- 6. RAG and Agents
  - RAG
  - RAG Architecture
  - Retrieval Algorithms
  - Retrieval Optimization
  - RAG Beyond Texts
  - Agents
  - Agent Overview
  - Tools
  - Planning
  - Agent Failure Modes and Evaluation
  - Memory
  - Summary
- 7. Finetuning
  - Finetuning Overview
  - When to Finetune
  - Reasons to Finetune
  - Reasons Not to Finetune
  - Finetuning and RAG
  - Memory Bottlenecks
  - Backpropagation and Trainable Parameters
  - Memory Math
  - Numerical Representations
  - Quantization
  - Finetuning Techniques
  - Parameter-Efficient Finetuning
  - Model Merging and Multi-Task Finetuning
  - Finetuning Tactics
  - Summary
- 8. Dataset Engineering
  - Data Curation
  - Data Quality
  - Data Coverage
  - Data Quantity
  - Data Acquisition and Annotation
  - Data Augmentation and Synthesis
  - Why Data Synthesis
  - Traditional Data Synthesis Techniques
  - AI-Powered Data Synthesis
  - Model Distillation
  - Data Processing
  - Inspect Data
  - Deduplicate Data
  - Clean and Filter Data
  - Format Data
  - Summary
- 9. Inference Optimization
  - Understanding Inference Optimization
  - Inference Overview
  - Inference Performance Metrics
  - AI Accelerators
  - Inference Optimization
  - Model Optimization
  - Inference Service Optimization
  - Summary
- 10. AI Engineering Architecture and User Feedback
  - AI Engineering Architecture
  - Step 1. Enhance Context
  - Step 2. Put in Guardrails
  - Step 3. Add Model Router and Gateway
  - Step 4. Reduce Latency with Caches
  - Step 5. Add Agent Patterns
  - Monitoring and Observability
  - AI Pipeline Orchestration
  - User Feedback
  - Extracting Conversational Feedback
  - Feedback Design
  - Feedback Limitations
  - Summary
- Epilogue
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 序文
  - 本書が扱うこと
  - 本書が扱わないこと
  - 本書の対象読者
  - 本書の読み方
  - 本書の表記規約
  - コード例の使い方
  - O'Reilly Online Learning
  - 問い合わせ先
  - 謝辞
- 第1章：基盤モデルで AI アプリケーションを作ることへの入門
  - AI エンジニアリングの台頭
  - 言語モデルから大規模言語モデルへ
  - 大規模言語モデルから基盤モデルへ
  - 基盤モデルから AI エンジニアリングへ
  - 基盤モデルのユースケース
  - コーディング
  - 画像・動画の生成
  - 文章作成
  - 教育
  - 対話ボット
  - 情報の集約
  - データの整理
  - ワークフローの自動化
  - AI アプリケーションの計画
  - ユースケースの評価
  - 期待値の設定
  - マイルストーンの計画
  - 保守
  - AI エンジニアリングスタック
  - AI スタックの3層
  - AI エンジニアリングと ML エンジニアリングの違い
  - AI エンジニアリングとフルスタックエンジニアリングの違い
  - まとめ
- 第2章：基盤モデルを理解する
  - 学習データ
  - 多言語モデル
  - ドメイン特化モデル
  - モデリング
  - モデルアーキテクチャ
  - モデルサイズ
  - 事後学習
  - 教師ありファインチューニング
  - 選好ファインチューニング
  - サンプリング
  - サンプリングの基礎
  - サンプリング戦略
  - テスト時計算
  - 構造化出力
  - AI の確率的な性質
  - まとめ
- 第3章：評価の方法論
  - 基盤モデル評価の難しさ
  - 言語モデリング指標を理解する
  - エントロピー
  - クロスエントロピー
  - 文字あたり・バイトあたりのビット数
  - パープレキシティ
  - パープレキシティの解釈とユースケース
  - 厳密な評価
  - 機能的正しさ
  - 参照データとの類似度測定
  - embedding）入門
  - 判定者としての AI
  - なぜ判定者に AI を使うのか
  - 判定者としての AI の使い方
  - 判定者としての AI の限界
  - どのモデルが判定者になれるか
  - 比較評価によるモデルの順位付け
  - 比較評価の難しさ
  - 比較評価の将来
  - まとめ
- 第4章：AI システムを評価する
  - 評価基準
  - ドメイン固有の能力
  - 生成能力
  - 指示追従能力
  - コストとレイテンシ
  - モデルの選定
  - モデル選定のワークフロー
  - モデルを作るか買うか
  - 公開ベンチマークの読み方
  - 評価パイプラインを設計する
  - 手順1：システムの全コンポーネントを評価する
  - 手順2：評価ガイドラインを作る
  - 手順3：評価手法とデータを定義する
  - まとめ
- 第5章：プロンプトエンジニアリング
  - プロンプティング入門
  - 文脈内学習：ゼロショットとフューショット
  - システムプロンプトとユーザープロンプト
  - コンテキスト長とコンテキスト効率
  - プロンプトエンジニアリングのベストプラクティス
  - 明確で明示的な指示を書く
  - 十分なコンテキストを与える
  - 複雑なタスクを単純なサブタスクに分ける
  - モデルに考える時間を与える
  - プロンプトを反復改善する
  - プロンプトエンジニアリングツールを評価する
  - プロンプトを整理しバージョン管理する
  - 防御的プロンプトエンジニアリング
  - 独自プロンプトとリバースプロンプトエンジニアリング
  - ジェイルブレイクとプロンプトインジェクション
  - 情報の抽出
  - プロンプト攻撃への防御
  - まとめ
- 第6章：RAG とエージェント
  - RAG
  - RAG アーキテクチャ
  - 検索アルゴリズム
  - 検索の最適化
  - テキストを超えた RAG
  - エージェント
  - エージェントの概要
  - ツール
  - 計画
  - エージェントの失敗モードと評価
  - メモリ
  - まとめ
- 第7章：ファインチューニング
  - ファインチューニングの概要
  - いつファインチューニングするか
  - ファインチューニングする理由
  - ファインチューニングしない理由
  - ファインチューニングと RAG
  - メモリのボトルネック
  - 誤差逆伝播と学習可能パラメータ
  - メモリの計算
  - 数値表現
  - 量子化
  - ファインチューニングの技法
  - パラメータ効率の良いファインチューニング
  - モデルのマージとマルチタスクファインチューニング
  - ファインチューニングの戦術
  - まとめ
- 第8章：データセットエンジニアリング
  - データキュレーション
  - データ品質
  - データのカバレッジ
  - データの量
  - データの取得とアノテーション
  - データ拡張と合成
  - なぜデータを合成するのか
  - 従来のデータ合成技法
  - AI によるデータ合成
  - モデル蒸留
  - データ処理
  - データを調べる
  - データの重複を除く
  - データのクリーニングとフィルタリング
  - データを整形する
  - まとめ
- 第9章：推論の最適化
  - 推論最適化を理解する
  - 推論の概要
  - 推論性能の指標
  - AI アクセラレータ
  - 推論の最適化
  - モデルの最適化
  - 推論サービスの最適化
  - まとめ
- 第10章：AI エンジニアリングアーキテクチャとユーザーフィードバック
  - AI エンジニアリングアーキテクチャ
  - 手順1：コンテキストを強化する
  - 手順2：ガードレールを入れる
  - 手順3：モデルルーターとゲートウェイを追加する
  - 手順4：キャッシュでレイテンシを下げる
  - 手順5：エージェントパターンを追加する
  - モニタリングと可観測性
  - AI パイプラインのオーケストレーション
  - ユーザーフィードバック
  - 会話からのフィードバック抽出
  - フィードバックの設計
  - フィードバックの限界
  - まとめ
- エピローグ
- 索引

### 注記

注記: 部（Part）はなく、Preface の後に第1〜10章、Epilogue、Index という構成。Preface 配下の見出しは Open Library で確認した。
注記: 目次 PDF から取り出したテキストでは節（section）と小節（subsection）のインデント差が失われるため、章配下の見出しはすべて章の1段下に並べた。節／小節の区別は未確認。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### 序文

（未確認）

### 第1章：基盤モデルで AI アプリケーションを作ることへの入門

基盤モデルで作る前に、そもそも作るべきか、AIで解くべき問題か、成功を何で測るかを決める。工学の中心は学習ではなく既製モデルの適応と評価に移る。

### 第2章：基盤モデルを理解する

基盤モデルは事前学習と事後学習で作られ、サンプリングにより確率的に振る舞う。創造性と引き換えに一貫性の欠如とハルシネーションが生まれるため、温度などの設定も品質設計の一部になる。

### 第3章：評価の方法論

評価の測り方は機能的正しさ、類似度、AI-as-a-judgeなどを、安くて信頼できる方法から選ぶ。公開ベンチマークは混入と飽和で自領域の最良を選べない。

### 第4章：AI システムを評価する

業務基準に紐づく自前の評価パイプラインと評価データを作る。信頼できる評価が無いことが、AI導入の最大のボトルネックであると位置づけ、評価駆動の開発を促す。

### 第5章：プロンプトエンジニアリング

プロンプトは指示、例、検索結果の並べ方という文脈構築として設計する。プロンプト注入などへの防御も含めるが、完全な防御は存在しないため、多層化と被害の限定が前提になる。

### 第6章：RAG とエージェント

知識不足はRAGで補い、ツールを使うエージェントは段ごとの成功率の積で全体が決まる。自動化が進むほど失敗の破局度と攻撃面も増えるため、段数と失敗モードを設計してから導入する。

### 第7章：ファインチューニング

ファインチューニングは形式や振る舞いを安定させる手段で、事実の失敗を直すものではない。学習自体より、学習用データの取得が難しく、安い適応から一段ずつ上げる順序が要る。

### 第8章：データセットエンジニアリング

データは品質、網羅、量の3基準で設計し、注釈ガイドラインと検証を独立工程として扱う。何のデータが欲しいかを考える部分は自動化できず、合成データも品質評価とセットで扱う必要がある。

### 第9章：推論の最適化

推論の遅延はTTFTとTPOTに分解し、計算律速かメモリ帯域律速かを診断してから最適化を選ぶ。費用と遅延は本番の設計条件として扱い、平均ではなく分布で見ることも求められる。

### 第10章：AI エンジニアリングアーキテクチャとユーザーフィードバック

本番にはガードレール、ルーター、キャッシュ、観測可能性を組み込み、ユーザーフィードバックを次のデータと評価へ戻す循環を閉じることが、モデルではなく周辺システムの改善の主戦場になる。

### エピローグ

（未確認）

### 索引

（未確認）
