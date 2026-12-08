---
id: designing-distributed-systems-2e
status: rejected
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: 2
    title: "Designing Distributed Systems: Patterns and Paradigms for Scalable, Reliable Systems Using Kubernetes"
    authors: ["Brendan Burns"]
    publisher: "O'Reilly Media"
    year: 2024
    reference: true
    formats:
      - format: print
        isbn: "9781098156350"
      - format: ebook
        isbn: "9781098156343"
  - lang: ja
    edition: null
    based_on_edition: 1
    title: "分散システムデザインパターン ―コンテナを使ったスケーラブルなサービスの設計"
    authors: ["Brendan Burns"]
    publisher: "オライリー・ジャパン"
    year: 2019
    reference: false
    formats:
      - format: print
        isbn: "9784873118758"
---

# Designing Distributed Systems

## 概要

概要は未記入。

## 判定

Kubernetes 前提で規模・環境の前提がずれ、Designing Data-Intensive Applications とも重なるため外した（2026-11-19 判定）。
理由区分：不要

## 書誌メモ

電子版はO'Reilly公式ライブラリページのURLに使われているISBNとした。電子版ISBNが複数あり形式対応は未確認：9781098156312、9781098156329。
日本語紙書籍は英語第1版の翻訳で、第2版とは内容が異なるため混同防止として載せた。第2版の日本語版はAI翻訳オンライン版『分散システムの設計 第2版』（2025年、ISBN 9798341633827、出版社未確認）のみ確認できており、editions には載せていない。
Open Library 紙版 OL57541938M、Work OL42410596W。OCLC・LCCNは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://www.oreilly.com/library/view/designing-distributed-systems/9781098156343/
目次の出典: https://www.oreilly.com/library/view/designing-distributed-systems/9781098156343/part01.html
目次の出典: https://www.oreilly.com/library/view/designing-distributed-systems/9781098156343/part04.html
目次の出典: https://www.oreilly.com/library/view/designing-distributed-systems/9781098156343/part05.html
目次の出典: https://www.oreilly.com/library/view/designing-distributed-systems/9781098156343/ch01.html
目次の出典: https://books.google.com/books/about/Designing_Distributed_Systems.html?id=SbM1EQAAQBAJ

## 目次 (en)

参照の正本である英語版第2版（2024年、O'Reilly）の部・章見出し。節見出しまでを網羅する公式目次を公開ページ上で確認できなかったため、章止まりである。出典は O'Reilly 公式の部・章プレビューと Google Books。

- Part I. Foundational Concepts
  - Chapter 1. Introduction
  - Chapter 2. Important Distributed System Concepts
- Part II. Single-Node Patterns
  - Chapter 3. The Sidecar Pattern
  - Chapter 4. Ambassadors
  - Chapter 5. Adapters
- Part III. Serving Patterns
  - Chapter 6. Replicated Load-Balanced Services
  - Chapter 7. Sharded Services
  - Chapter 8. Scatter/Gather
  - Chapter 9. Functions and Event-Driven Processing
  - Chapter 10. Ownership Election
- Part IV. Batch Computational Patterns
  - Chapter 11. Work Queue Systems
  - Chapter 12. Event-Driven Batch Processing
  - Chapter 13. Coordinated Batch Processing
- Part V. Universal Concepts
  - Chapter 14. Monitoring and Observability Patterns
  - Chapter 15. AI Inference and Serving
  - Chapter 16. Common Failure Patterns

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 第I部：基礎概念
  - 第1章：はじめに
  - 第2章：分散システムの重要な概念
- 第II部：単一ノードのパターン
  - 第3章：サイドカーパターン
  - 第4章：アンバサダー
  - 第5章：アダプター
- 第III部：サービングパターン
  - 第6章：レプリケーションされた負荷分散サービス
  - 第7章：シャーディングされたサービス
  - 第8章：スキャッター／ギャザー
  - 第9章：関数とイベント駆動処理
  - 第10章：所有権の選出
- 第IV部：バッチ計算パターン
  - 第11章：ワークキューシステム
  - 第12章：イベント駆動バッチ処理
  - 第13章：協調バッチ処理
- 第V部：普遍的な概念
  - 第14章：モニタリングと可観測性のパターン
  - 第15章：AI推論とサービング
  - 第16章：一般的な障害パターン

### 注記

注記: 節は未取得。部への章の割り当ては、公式プレビュー（Part I / Part IV / Part V）と前付けの構成説明で確認できる範囲（Part I: Chapter 1–2、Part II: Chapter 3–5、Part III: Chapter 6–10、Part IV: Chapter 11–13、Part V: Chapter 14–16）に基づく。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。

### 第I部：基礎概念

（未確認）

### 第II部：単一ノードのパターン

（未確認）

### 第III部：サービングパターン

（未確認）

### 第IV部：バッチ計算パターン

（未確認）

### 第V部：普遍的な概念

（未確認）
