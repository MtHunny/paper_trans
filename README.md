# paper_trans

PDFの英語文書をMarkdownへ変換し、Markdownを日本語に翻訳して保存するPythonスクリプトです。

本リポジトリは以下で構成されています:
- pdf2markdown.py: PDF -> Markdown 変換 ([docling](https://docling-project.github.io/docling/) 使用)
- markdown_trans.py: Markdown をセクションごとに分割して翻訳([LM Studio](https://lmstudio.ai/) / [langchain_text_splitters](https://github.com/langchain-ai/langchain/tree/master/libs/text-splitters) 使用)
- paper_trans.py: PDF変換から翻訳までを一括で実行するラッパー
- common.py: コマンドライン引数やファイル検証の共通処理

## 必要環境
- Python 3.12でテスト
- 依存パッケージは `requirements.txt` に記載。プロジェクトルートで次を実行:
```bash
pip install -r requirements.txt
```

## 使い方

1. PDF を Markdown に変換(中間ファイルを生成)
```bash
python pdf2markdown.py -i input.pdf -o output.md
```
- `-i/--input`: 入力PDFファイル
- `-o/--output`: 出力Markdownファイル(省略時は結果を返すが、ファイルは作成されません)

2. Markdown を翻訳(セクションごとに処理)
```bash
python markdown_trans.py -i input.md -o translated.md
```
- `markdown_trans.py` は LM Studio のモデルを利用して翻訳します。スクリプト内の `model = lms.llm("google/gemma-3n-e4b")` を必要に応じて変更してください。

3. 全体パイプライン(PDF -> 翻訳済みMarkdown)
```bash
python paper_trans.py -i input.pdf -o output_translated.md
```
- 中間ファイルは入力と同じディレクトリに `.md` 拡張子で生成されます(例: `paper.pdf` -> `paper.md`)。
- 出力ファイル名を省略した場合は `<input>_translated.md` として保存されます。

## 注意事項
- 入力ファイルが存在しない場合、`common.FileIO.validate_files()` がエラーを出して終了します。
- `common.FileIO` は入力必須(`-i` 未指定時は終了)。
- LM Studio のモデル利用にはローカル環境でのセットアップやモデルへのアクセス許可が必要です。モデル名や接続設定は `markdown_trans.py` 内で調整してください。
- 大きなPDFや図表の多いPDFは変換結果が期待と異なることがあります。必要に応じて中間の `.md` を手動で確認してください。

