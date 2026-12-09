---
id: web-application-security
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 1
    title: "Web Application Security: Exploitation and Countermeasures for Modern Web Applications"
    authors: ["Andrew Hoffman"]
    publisher: "O'Reilly Media"
    year: 2020
    reference: true
    formats:
      - format: print
        isbn: "9781492053118"
      - format: ebook
        isbn: "9781492053088"
---

# Web Application Security: Exploitation and Countermeasures for Modern Web Applications

## 概要

Web アプリへの攻撃手法と防御を攻撃者の視点から説く本。SaaS 公開前ゲートの根拠。

## 判定

SaaS 公開前ゲートの根拠として採用した（2026-11-19 判定）。

## 書誌メモ

電子版ISBNが複数あり形式対応は未確認：9781492053071、9781492053101。
第1版の日本語紙書籍は確認できていない。英語第2版（2024年）のAI翻訳オンライン版『ウェブアプリケーションセキュリティ 第2版』（O'Reilly、2025年、ISBN 9798341627505）はあるが、対象版の翻訳ではないため editions には載せていない。
Open Library OL30531240M、Work OL22449121W。LCCN・OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.oreilly.com/library/view/web-application-security/9781492053101/
目次の出典: https://www.slideshare.net/slideshow/oreillywebapplicationsecuritynginxpdf/253969772
目次の出典: https://www.edotech.org/wp-content/uploads/2026/05/OReilly-Web-Application-Security-NGINX-1.pdf

## 目次 (en)

英語第1版（O'Reilly, 2020、March 2020: First Edition）の目次。出典は第1版 Table of Contents を収録した NGINX 配布版の複製等で、章タイトルは O'Reilly 公式プレビューとも照合した。

- Foreword
- Preface
- 1. The History of Software Security
  - The Origins of Hacking
  - The Enigma Machine, Circa 1930
  - Automated Enigma Code Cracking, Circa 1940
  - Introducing the “Bombe”
  - Telephone “Phreaking,” Circa 1950（電話「Phreaking
  - Anti-Phreaking Technology, Circa 1960
  - The Origins of Computer Hacking, Circa 1980
  - The Rise of the World Wide Web, Circa 2000
  - Hackers in the Modern Era, Circa 2015+
  - Summary
- Part I. Recon（第I部：Recon
  - 2. Introduction to Web Application Reconnaissance
    - Information Gathering
    - Web Application Mapping
    - Summary
  - 3. The Structure of a Modern Web Application
    - Modern Versus Legacy Web Applications
    - REST APIs
    - JavaScript Object Notation
    - JavaScript
    - Variables and Scope
    - Functions
    - Context
    - Prototypal Inheritance
    - Asynchrony
    - Browser DOM
    - SPA Frameworks
    - Authentication and Authorization Systems
    - Authentication
    - Authorization
    - Web Servers
    - Server-Side Databases
    - Client-Side Data Stores
    - Summary
  - 4. Finding Subdomains
    - Multiple Applications per Domain
    - The Browser’s Built-In Network Analysis Tools
    - Taking Advantage of Public Records
    - Search Engine Caches
    - Accidental Archives
    - Social Snapshots
    - Zone Transfer Attacks
    - Brute Forcing Subdomains
    - Dictionary Attacks
    - Summary
  - 5. API Analysis
    - Endpoint Discovery
    - Authentication Mechanisms
    - Endpoint Shapes（エンドポイントの形状
    - Common Shapes（一般的な形状
    - Application-Specific Shapes（アプリケーション固有の形状
    - Summary
  - 6. Identifying Third-Party Dependencies
    - Detecting Client-Side Frameworks
    - Detecting SPA Frameworks
    - Detecting JavaScript Libraries
    - Detecting CSS Libraries
    - Detecting Server-Side Frameworks
    - Header Detection
    - Default Error Messages and 404 Pages
    - Database Detection
    - Summary
  - 7. Identifying Weak Points in Application Architecture
    - Secure Versus Insecure Architecture Signals
    - Multiple Layers of Security
    - Adoption and Reinvention
    - Summary
  - 8. Part I Summary
- Part II. Offense（第II部：Offense
  - 9. Introduction to Hacking Web Applications
    - The Hacker’s Mindset
    - Applied Recon（Recon
  - 10. Cross-Site Scripting (XSS)（10. クロスサイトスクリプティング
    - XSS Discovery and Exploitation
    - Stored XSS
    - Reflected XSS
    - DOM-Based XSS
    - Mutation-Based XSS（ミューテーション型 XSS
    - Summary
  - 11. Cross-Site Request Forgery (CSRF)（11. クロスサイトリクエストフォージェリ
    - Query Parameter Tampering
    - Alternate GET Payloads
    - CSRF Against POST Endpoints
    - Summary
  - 12. XML External Entity (XXE)（12. XML 外部実体参照
    - Direct XXE
    - Indirect XXE
    - Summary
  - 13. Injection
    - SQL Injection
    - Code Injection
    - Command Injection
    - Summary
  - 14. Denial of Service (DoS)（14. サービス拒否
    - regex DoS (ReDoS)（正規表現 DoS
    - Logical DoS Vulnerabilities
    - Distributed DoS
    - Summary
  - 15. Exploiting Third-Party Dependencies
    - Methods of Integration
    - Branches and Forks
    - Self-Hosted Application Integrations
    - Source Code Integration
    - Package Managers
    - JavaScript
    - Java
    - Other Languages
    - Common Vulnerabilities and Exposures Database（Common Vulnerabilities and Exposures データベース
    - Summary
  - 16. Part II Summary
- Part III. Defense（第III部：Defense
  - 17. Securing Modern Web Applications
    - Defensive Software Architecture
    - Comprehensive Code Reviews
    - Vulnerability Discovery
    - Vulnerability Analysis
    - Vulnerability Management
    - Regression Testing
    - Mitigation Strategies
    - Applied Recon and Offense Techniques（Recon
  - 18. Secure Application Architecture
    - Analyzing Feature Requirements
    - Authentication and Authorization
    - Secure Sockets Layer and Transport Layer Security（Secure Sockets Layer（SSL）と Transport Layer Security
    - Secure Credentials
    - Hashing Credentials
    - 2FA（2FA
    - PII and Financial Data（PII
    - Searching
    - Summary
  - 19. Reviewing Code for Security
    - How to Start a Code Review
    - Archetypical Vulnerabilities Versus Custom Logic Bugs
    - Where to Start a Security Review
    - Secure-Coding Anti-Patterns
    - Blacklists
    - Boilerplate Code
    - Trust-By-Default Anti-Pattern（デフォルトで信頼するアンチパターン
    - Client/Server Separation
    - Summary
  - 20. Vulnerability Discovery
    - Security Automation
    - Static Analysis
    - Dynamic Analysis
    - Vulnerability Regression Testing
    - Responsible Disclosure Programs
    - Bug Bounty Programs
    - Third-Party Penetration Testing
    - Summary
  - 21. Vulnerability Management
    - Reproducing Vulnerabilities
    - Ranking Vulnerability Severity
    - Common Vulnerability Scoring System（Common Vulnerability Scoring System
    - CVSS: Base Scoring（CVSS：基本評価
    - CVSS: Temporal Scoring（CVSS：現状評価
    - CVSS: Environmental Scoring（CVSS：環境評価
    - Advanced Vulnerability Scoring
    - Beyond Triage and Scoring
    - Summary
  - 22. Defending Against XSS Attacks
    - Anti-XSS Coding Best Practices
    - Sanitizing User Input
    - DOMParser Sink
    - SVG Sink
    - Blob Sink
    - Sanitizing Hyperlinks
    - HTML Entity Encoding
    - CSS
    - Content Security Policy for XSS Prevention（XSS 防止のための Content Security Policy
    - Script Source
    - Unsafe Eval and Unsafe Inline
    - Implementing a CSP
    - Summary
  - 23. Defending Against CSRF Attacks
    - Header Verification
    - CSRF Tokens
    - Stateless CSRF Tokens
    - Anti-CRSF Coding Best Practices
    - Stateless GET Requests
    - Application-Wide CSRF Mitigation
    - Summary
  - 24. Defending Against XXE
    - Evaluating Other Data Formats
    - Advanced XXE Risks
    - Summary
  - 25. Defending Against Injection
    - Mitigating SQL Injection
    - Detecting SQL Injection
    - Prepared Statements
    - Database-Specific Defenses
    - Generic Injection Defenses
    - Potential Injection Targets
    - Principle of Least Authority
    - Whitelisting Commands
    - Summary
  - 26. Defending Against DoS
    - Protecting Against Regex DoS
    - Protecting Against Logical DoS
    - Protecting Against DDoS
    - DDoS Mitigation
    - Summary
  - 27. Securing Third-Party Dependencies
    - Evaluating Dependency Trees
    - Modeling a Dependency Tree
    - Dependency Trees in the Real World
    - Automated Evaluation
    - Secure Integration Techniques
    - Separation of Concerns
    - Secure Package Management
    - Summary
  - 28. Part III Summary
    - The History of Software Security
    - Web Application Reconnaissance
    - Offense
    - Defense
  - 29. Conclusion
- Index

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 序文
- まえがき
- 1. ソフトウェアセキュリティの歴史
  - ハッキングの起源
  - Enigma 機、1930年頃
  - Enigma 暗号の自動解読、1940年頃
  - 「Bombe」の登場
  - フリーキング）」、1950年頃
  - Phreaking 対策技術、1960年頃
  - コンピュータハッキングの起源、1980年頃
  - World Wide Web の台頭、2000年頃
  - 現代のハッカー、2015年以降
  - まとめ
- 偵察）
  - 2. Web アプリケーション偵察入門
    - 情報収集
    - Web アプリケーションのマッピング
    - まとめ
  - 3. 現代の Web アプリケーションの構造
    - 現代の Web アプリケーションとレガシー Web アプリケーションの対比
    - REST API
    - JavaScript オブジェクト記法
    - JavaScript
    - 変数とスコープ
    - 関数
    - コンテキスト
    - プロトタイプ継承
    - 非同期性
    - ブラウザの DOM
    - SPA フレームワーク
    - 認証・認可システム
    - 認証
    - 認可
    - Web サーバー
    - サーバーサイドデータベース
    - クライアントサイドデータストア
    - まとめ
  - 4. サブドメインの発見
    - ドメインごとの複数アプリケーション
    - ブラウザ組み込みのネットワーク解析ツール
    - 公開記録の活用
    - 検索エンジンキャッシュ
    - 偶発的なアーカイブ
    - ソーシャルメディア上のスナップショット
    - ゾーン転送攻撃
    - サブドメインのブルートフォース
    - 辞書攻撃
    - まとめ
  - 5. API 分析
    - エンドポイントの発見
    - 認証機構
    - Endpoint Shapes）
    - Common Shapes）
    - Application-Specific Shapes）
    - まとめ
  - 6. サードパーティ依存関係の特定
    - クライアントサイドフレームワークの検出
    - SPA フレームワークの検出
    - JavaScript ライブラリの検出
    - CSS ライブラリの検出
    - サーバーサイドフレームワークの検出
    - ヘッダーによる検出
    - デフォルトのエラーメッセージと 404 ページ
    - データベースの検出
    - まとめ
  - 7. アプリケーションアーキテクチャの弱点の特定
    - 安全なアーキテクチャと安全でないアーキテクチャの兆候
    - 多層のセキュリティ
    - 採用と再発明
    - まとめ
  - 8. 第I部のまとめ
- 攻撃）
  - 9. Web アプリケーションのハッキング入門
    - ハッカーのマインドセット
    - 偵察）の応用
  - XSS）
    - XSS の発見と悪用
    - 格納型 XSS
    - 反射型 XSS
    - DOM ベース XSS
    - Mutation-Based XSS）
    - まとめ
  - CSRF）
    - クエリパラメータの改ざん
    - 代替 GET ペイロード
    - POST エンドポイントに対する CSRF
    - まとめ
  - XXE）
    - 直接的な XXE
    - 間接的な XXE
    - まとめ
  - 13. インジェクション
    - SQL インジェクション
    - コードインジェクション
    - コマンドインジェクション
    - まとめ
  - DoS）
    - ReDoS）
    - ロジック上の DoS 脆弱性
    - 分散型 DoS
    - まとめ
  - 15. サードパーティ依存関係の悪用
    - 統合の手法
    - ブランチとフォーク
    - 自己ホスト型アプリケーション統合
    - ソースコード統合
    - パッケージマネージャー
    - JavaScript
    - Java
    - その他の言語
    - CVE データベース）
    - まとめ
  - 16. 第II部のまとめ
- 防御）
  - 17. 現代の Web アプリケーションのセキュリティ確保
    - 防御的ソフトウェアアーキテクチャ
    - 包括的なコードレビュー
    - 脆弱性の発見
    - 脆弱性分析
    - 脆弱性管理
    - 回帰テスト
    - 緩和策
    - 偵察）と攻撃手法の応用
  - 18. 安全なアプリケーションアーキテクチャ
    - 機能要件の分析
    - 認証と認可
    - TLS）
    - 安全な資格情報
    - 資格情報のハッシュ化
    - 2要素認証）
    - 個人を特定できる情報）と金融データ
    - 検索
    - まとめ
  - 19. セキュリティのためのコードレビュー
    - コードレビューの始め方
    - 典型的な脆弱性とカスタムロジックのバグの対比
    - セキュリティレビューをどこから始めるか
    - セキュアコーディングのアンチパターン
    - ブラックリスト
    - ボイラープレートコード
    - Trust-By-Default）
    - クライアント／サーバーの分離
    - まとめ
  - 20. 脆弱性の発見
    - セキュリティ自動化
    - 静的解析
    - 動的解析
    - 脆弱性の回帰テスト
    - 責任ある開示プログラム
    - バグバウンティプログラム
    - サードパーティによるペネトレーションテスト
    - まとめ
  - 21. 脆弱性管理
    - 脆弱性の再現
    - 脆弱性の深刻度のランク付け
    - CVSS）
    - Base Scoring）
    - Temporal Scoring）
    - Environmental Scoring）
    - 高度な脆弱性スコアリング
    - トリアージとスコアリングの先へ
    - まとめ
  - 22. XSS 攻撃への防御
    - XSS 対策コーディングのベストプラクティス
    - ユーザー入力のサニタイズ
    - DOMParser シンク
    - SVG シンク
    - Blob シンク
    - ハイパーリンクのサニタイズ
    - HTML エンティティエンコーディング
    - CSS
    - CSP）
    - スクリプトソース
    - Unsafe Eval と Unsafe Inline
    - CSP の実装
    - まとめ
  - 23. CSRF 攻撃への防御
    - ヘッダー検証
    - CSRF トークン
    - ステートレス CSRF トークン
    - CSRF 対策コーディングのベストプラクティス
    - ステートレスな GET リクエスト
    - アプリケーション全体の CSRF 緩和
    - まとめ
  - 24. XXE への防御
    - その他のデータ形式の評価
    - 高度な XXE リスク
    - まとめ
  - 25. インジェクションへの防御
    - SQL インジェクションの緩和
    - SQL インジェクションの検出
    - プリペアドステートメント
    - データベース固有の防御
    - 汎用的なインジェクション防御
    - インジェクションの潜在的な標的
    - 最小権限の原則
    - コマンドのホワイトリスト化
    - まとめ
  - 26. DoS への防御
    - 正規表現 DoS への防御
    - ロジック上の DoS への防御
    - DDoS への防御
    - DDoS の緩和
    - まとめ
  - 27. サードパーティ依存関係のセキュリティ確保
    - 依存関係ツリーの評価
    - 依存関係ツリーのモデリング
    - 現実世界の依存関係ツリー
    - 自動評価
    - 安全な統合手法
    - 関心の分離
    - 安全なパッケージ管理
    - まとめ
  - 28. 第III部のまとめ
    - ソフトウェアセキュリティの歴史
    - Web アプリケーション偵察
    - 攻撃
    - 防御
  - 29. 結論
- 索引

### 注記

注記: O'Reilly 公式ページ自体には目次一覧が表示されなかったため、節見出しは上記第1版 Table of Contents で確認した。目次上の小節の字下げ区別は再現していない。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### 序文

（未確認）

### まえがき

（未確認）

### 1. ソフトウェアセキュリティの歴史

（未確認）

### 偵察）

攻撃者の視点で自システムを遠隔から地図化する。構造、サブドメイン、API、サードパーティ依存、アーキテクチャの弱点を自分で先に見つけることが防御の前提になる。

### 攻撃）

XSS、CSRF、XXE、インジェクション、DoS、依存関係の悪用など代表的な攻撃の仕組みを攻撃側の手順で理解する。多くは入力と信頼境界の扱いの誤りから生じる。

### 防御）

防御的アーキテクチャとセキュアな設計を起点に、コードレビュー、脆弱性の発見と管理、攻撃別の緩和策を継続プロセスとして構築する。場当たり的な修正では足りない。

### 索引

（未確認）
