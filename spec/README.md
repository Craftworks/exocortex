# spec — 仕様の案内

spec/ には、[ARCHITECTURE.md](../ARCHITECTURE.md) で示した構造を実装するための仕様を置く。各ファイルが定めることは次のとおりである。

| ファイル | 定めること |
|---|---|
| [publication.md](publication.md) | 公開範囲と、公開前の確認 |
| [catalog.md](catalog.md) | 目録層のファイルの持ち方と、frontmatter の項目 |
| [catalog-command.md](catalog-command.md) | 原典から目録を作るコマンドの契約 |
| [citations.md](citations.md) | citations のファイルの持ち方と形式 |
| [claims.md](claims.md) | 主張ファイルと解説ファイルの持ち方と形式。来歴記録と接地記録を含む |
| [extractor-grounded.md](extractor-grounded.md) | 原典から主張層の生成物を作る抽出器の契約 |
| [extractor-grounded-implementation.md](extractor-grounded-implementation.md) | 抽出器の実装の手順と、検証・評価の方法 |
