English | [日本語](README.ja.md)

# Exocortex

> **Note:** Apart from this README, the documents in this repository (PURPOSE, ARCHITECTURE, GLOSSARY, and spec/) are written in Japanese.

Exocortex is an external brain for AI agents, which tend to converge on average behavior. It injects knowledge that holds up in real-world work, grounded in books and other sources. The author alone decides what to adopt; this is a personal repository.

For the purpose in detail, see [PURPOSE.md](PURPOSE.md).

## How it works

Exocortex records sources, such as books and official specifications, in a catalog. From the source file of each adopted source, it extracts the claims that the source makes. It turns the claims it endorses into principles, grouped by field and each with its reasons. It then gathers the principles into scenes — conditions on the kind of work at hand — as rules for agents to follow and items to check. From the scenes, it builds injection artifacts (Rules, Skills, and other agent configuration). The knowledge is held in four layers — the catalog layer, the claim layer, the principle layer, and the scene layer — so you can trace a scene to its principles, a principle to its claims, and a claim to its source.

For the role of each layer and how the layers connect, see [ARCHITECTURE.md](ARCHITECTURE.md).

## What is not published

This repository does not contain claims, which holds the text of the claims and their explanations. It does not contain the source files either.

The text of the claims and the explanations closely follow the wording and structure of the source files, so the author keeps claims private. The source files are the actual files of books and other sources, and are kept outside the repository.

Instead, the repository publishes citations, which record only each claim's ID and the chapter and section of the source file where it appears. By tracing a principle to its claim IDs and looking them up in citations, you can tell where to read in the book.

For the scope of publication in detail, see [spec/publication.md](spec/publication.md).

## Current status

Exocortex is in its early stages, and not all layers exist yet.

- **Catalog layer**: Catalog entries for books exist ([catalog/](catalog/)).
- **Claim layer**: An extractor that extracts claims from source files exists. It mechanically verifies that each extracted claim actually appears in the source file. citations does not exist yet.
- **Principle layer and scene layer**: Not yet.
- **Injection artifacts**: Not yet.

## Documents

| Document | Contents |
|---|---|
| [PURPOSE.md](PURPOSE.md) | What Exocortex is for and what it must satisfy |
| [ARCHITECTURE.md](ARCHITECTURE.md) | The layers that hold the knowledge and how they connect |
| [GLOSSARY.md](GLOSSARY.md) | The terms used in the documents and what they mean |
| [spec/](spec/README.md) | Specifications for layer file formats, the extractor, the scope of publication, and more |

## Development

### Setup

You need Python. To run extraction, you also need Claude Code (the `claude` command).

In the repository root, create a virtual environment and install the pinned dependencies. If you don't run tests or type checks, `requirements.txt` is enough instead of `requirements-dev.txt`.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

Copy `.env.example` to `.env.local` and set the following two values:

- `EXOCORTEX_CORPUS`: the location of the corpus, which holds the source files
- `EXOCORTEX_TMP`: a temporary location outside the repository, where extraction creates its working directory

The commands don't read `.env.local` automatically. Load it into your shell before you run them.

```sh
set -a; . ./.env.local; set +a
```

### Commands

```sh
bin/exocortex extract --mode grounded <source-id>   # Extract claims from a source file
bin/exocortex check                                 # Run pre-publication checks and verify references
```

For the extractor's contract, see [spec/extractor-grounded.md](spec/extractor-grounded.md).

### Tests and type checks

```sh
.venv/bin/python -m pytest tests
.venv/bin/python -m mypy
```
