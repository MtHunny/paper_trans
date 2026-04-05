---
name: paper-md-refine
description: Use when refining Docling-generated paper Markdown in this repository. Applies the local workflow for turning `output/<stem>/<stem>_docling.md` into a more readable `output/<stem>/<stem>_refine.md`, prioritizing repair of broken body paragraphs while keeping tables, image placeholders, formula placeholders, and footnote-like blocks out of body text.
---

# paper-md-refine

`paper-trans-pr` で Docling 出力 Markdown を整形するときに使う。

## Goal
- `output/<stem>/<stem>_docling.md` を読みやすい `output/<stem>/<stem>_refine.md` に整える
- 最優先は本文段落の分断修正
- まずは 1 本ずつ手作業補助として使う

## Input / Output
- 入力: `output/<stem>/<stem>_docling.md`
- 出力: `output/<stem>/<stem>_refine.md`

## Primary Rules
- 本文段落の途中で切れた箇所をつなぐ
- 行末ハイフンや、段落途中で別ブロックに割れた本文を修正する
- `<!-- image -->`、`<!-- formula-not-decoded -->`、表、参考文献、脚注・注釈候補は本文結合対象にしない
- 脚注・注釈は、位置を厳密に直せなくても本文に混ぜないことを優先する
- 脚注の位置や対応先が正しいと断定できない場合は、その旨を明記してユーザーに確認を促す
- 誤って見出し化された本文断片は抑制する

## Working Method
- 元の Docling 出力と、必要なら既存の `_refine.md` を比較して整形方針を決める
- 完全自動化を前提にせず、論文ごとの崩れ方に応じて判断する
- コメントや説明ではなく、最終的な Markdown を直接整える
- `_refine.md` を保存したら、翻訳へ進まず、ユーザーに refine 結果の確認を促す

## Reference Example
- まず次を比較対象として確認する
  - `output/markdown/<stem>.md`
  - `output/markdown/<stem>_refine.md`

## Do Not Optimize For Yet
- 脚注・注釈の厳密な再配置
- 数式の再構成
- 全論文に共通する完全自動ルール化
