---
name: paper-bilingual-translate
description: Use when turning a refined paper Markdown file in this repository into English/Japanese bilingual Markdown. Applies the local workflow for reading `output/<stem>/<stem>_refine.md`, translating only English body paragraphs, and writing bilingual output as `output/<stem>/<stem>_bilingual.md` while leaving headings, tables, formula placeholders, references, URLs, and designated non-prose blocks untranslated.
---

# paper-bilingual-translate

`paper-trans-pr` で整形済み Markdown を英日対訳化するときに使う。

## Goal
- `output/<stem>/<stem>_refine.md` から英日対訳 Markdown を作る
- 英語の本文段落だけを日本語へ翻訳する
- 非翻訳ブロックはそのまま残す

## Input / Output
- 入力: `output/<stem>/<stem>_refine.md`
- 出力: `output/<stem>/<stem>_bilingual.md`

## Translation Rules
- 本文段落だけを翻訳する
- 箇条書きは翻訳する
- 脚注は翻訳する
- 図表キャプションは翻訳する
- 見出しなしの説明文や謝辞文は翻訳する
- 見出しは翻訳しない
- 表本体は翻訳しない
- `<!-- image -->` と `<!-- formula-not-decoded -->` は翻訳しない
- 参考文献一覧は翻訳しない
- URL 単体は翻訳しない
- 数式、コード、記号列、引用ラベルは維持する

## Output Rules
- 翻訳対象ブロックは、英語ブロックの直後に日本語ブロックを置く
- 箇条書きは、英語の箇条書きブロックの直後に、日本語の箇条書きブロックを同じ bullet 記号で置く
- 非翻訳ブロックは原文のまま残す
- ブロック順序は入力 Markdown を維持する

## Working Method
- まず入力 Markdown をブロック単位で読む
- 翻訳対象かどうかを判断してから、日本語ブロックを追加する
- 判断が曖昧な場合は、無理に翻訳せずユーザー確認を優先する
- この Skill は、ユーザーが `_refine.md` を確認した後に使う

## Do Not Optimize For Yet
- 全論文に共通する完全自動ルール化
- 表や数式の自然な日本語化
- 脚注・注釈の厳密な再配置
