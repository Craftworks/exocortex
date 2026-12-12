[English](README.md) | 日本語

# Exocortex

Exocortex は、平均的な振る舞いに収束していく AI エージェントに、書籍などの原典に基づいた、実務での使用に耐える知識を注入するための外部脳である。何を採用するかは作者が一人で決める、個人のリポジトリである。

目的の詳細は [PURPOSE.md](PURPOSE.md) にある。

## 仕組みのあらまし

Exocortex は、書籍や公式の仕様などの出典を目録に記録し、採用した出典の原典から、その出典が説く主張を取り出す。主張のうち Exocortex として正とするものを、理由を添えて分野ごとの原則にし、原則を作業の場面ごとに、エージェントが守る規則と確認項目にまとめる。この場面をもとに、Rules や Skills などのエージェントの設定に注入する形を作る。知識は目録層、主張層、原則層、場面層の4つの層に分けて持ち、場面から原則へ、原則から主張へ、主張から出典へとたどれる。

層の役割と、層どうしのつなぎ方は [ARCHITECTURE.md](ARCHITECTURE.md) にある。

## 公開していないもの

このリポジトリには、主張の本文と解説を置く claims と、原典が入っていない。

主張の本文と解説には、原典の表現と構成が色濃く残る。そのため claims は作者の手元だけで扱う。原典は書籍などの実物のファイルで、リポジトリの外に置く。

代わりに公開するのは、主張の ID と原典の章・節だけを記録した citations である。原則から主張の ID をたどり、citations で章・節を引けば、書籍のどこを読めばよいかが分かる。

公開範囲の詳細は [spec/publication.md](spec/publication.md) にある。

## いまの状態

Exocortex は作り始めたところで、層はまだそろっていない。

- **目録層**：書籍の目録がある（[catalog/](catalog/)）。
- **主張層**：原典から主張を取り出す抽出器がある。抽出器は、取り出した主張が原典に実在するかを機械的に照合する。citations はまだない。
- **原則層と場面層**：まだない。
- **注入物**：まだない。

## 文書の案内

| 文書 | 内容 |
|---|---|
| [PURPOSE.md](PURPOSE.md) | Exocortex が何のためにあり、何を満たすか |
| [ARCHITECTURE.md](ARCHITECTURE.md) | 知識を分けて持つ層と、層どうしのつなぎ方 |
| [GLOSSARY.md](GLOSSARY.md) | 文書で使う用語と、その意味 |
| [spec/](spec/README.md) | 層のファイルの形式、抽出器、公開範囲などの仕様 |

## 作業する人へ

### 準備

Python と、抽出を実行するときは Claude Code（`claude` コマンド）が要る。

リポジトリの直下で仮想環境を作り、版を固定した依存を入れる。テストと型検査をしないときは、`requirements-dev.txt` の代わりに `requirements.txt` でよい。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

`.env.example` を `.env.local` に写し、次の2つの値を書く。

- `EXOCORTEX_CORPUS`：原典を置く corpus の場所
- `EXOCORTEX_TMP`：抽出の作業場所を作る、リポジトリの外の一時的な場所

コマンドは `.env.local` を自動では読まない。実行する前に、シェルに読み込む。

```sh
set -a; . ./.env.local; set +a
```

### コマンド

```sh
bin/exocortex extract --mode grounded <出典ID>   # 原典から主張を取り出す
bin/exocortex check                              # 公開前の確認と参照の整合を検証する
```

抽出器の契約は [spec/extractor-grounded.md](spec/extractor-grounded.md) にある。

### テストと型検査

```sh
.venv/bin/python -m pytest tests
.venv/bin/python -m mypy
```
