# paper-trans-pr

論文 PDF を英日対訳 Markdown にするためのリポジトリです。

現時点では、Python スクリプトと Codex Skill を組み合わせて、次の 2 段階で処理します。

1. `downloads/` の PDF を 1 本選び、Docling で Markdown 化し、続けて refine する
2. refine 結果を確認した後、英日対訳 Markdown を生成する

## ディレクトリ構成

```text
downloads/
  未処理 PDF

samples/
  公開可能なサンプル PDF

output/
  <stem>/
    <stem>.pdf
    <stem>_docling.md
    <stem>_refine.md
    <stem>_bilingual.md
```

- `downloads/` には未処理 PDF だけを置きます
- `samples/sample.pdf` は公開可能な内容だけを含む動作確認用サンプルです
- 処理を始めた PDF は `output/<stem>/` に移動します
- 1 本の論文に関する成果物は同じフォルダにまとめます

## 現在の役割分担

- `scripts/run_docling.py`
  - Step 1 用
  - PDF を選び、Docling で Markdown 化し、`output/<stem>/` に保存します
- `.codex/skills/paper-md-refine/SKILL.md`
  - `_docling.md` を `_refine.md` に整えます
- `.codex/skills/paper-bilingual-translate/SKILL.md`
  - `_refine.md` から `_bilingual.md` を作ります

## 必要環境

- Python 3.12 系
- `.venv` を使用
- Docling を `.venv` にインストール済みであること

バージョン確認例:

```bash
./.venv/bin/python --version
```

Docling import 確認例:

```bash
./.venv/bin/python -c "from docling.document_converter import DocumentConverter; print('ok')"
```

## Step 1: Docling + PDF 移動

`downloads/` に PDF を置いたあと、次を実行します。

公開リポジトリには動作確認用として `samples/sample.pdf` を含めていますが、処理対象として使う場合はいったん `downloads/` にコピーしてから実行します。

```bash
./.venv/bin/python scripts/run_docling.py
```

複数 PDF がある場合は番号で 1 本選びます。

実行後は、次のような構成になります。

```text
output/<stem>/
  <stem>.pdf
  <stem>_docling.md
```

## Step 2: refine

Docling 出力は Codex Skill で整形します。

入力:

```text
output/<stem>/<stem>_docling.md
```

出力:

```text
output/<stem>/<stem>_refine.md
```

現在の運用では、Docling と refine までを先に進め、その後で refine 結果を確認します。

## Step 3: bilingual

refine 結果の確認後、Codex Skill で英日対訳 Markdown を生成します。

入力:

```text
output/<stem>/<stem>_refine.md
```

出力:

```text
output/<stem>/<stem>_bilingual.md
```

## Codex での運用

新しいセッションでは、まず次の一文で第 1 段階を開始できます。

```text
このリポジトリのルールに従って、`downloads/` にある PDF を 1 本処理してください。
```

期待する流れ:

1. Docling 実行
2. refine 実行
3. `_refine.md` の確認を促して停止

その後、確認済みの `_refine.md` に対して bilingual を進めます。

## 現時点の前提

- 入力は当面 PDF のみ
- PDF 本体は移動のみで内容は変更しない
- refine と bilingual は Codex Skill ベースで進める
- 完全自動化よりも、1 本ずつ確認しながら進める運用を優先する
