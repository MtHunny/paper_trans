# Repository Guidelines

## Working Style
- 実装前に短い実行計画を出す
- まず提案を出し、合意後に実装する
- 最初は最小実装だけを対象にする
- 未着手の将来機能は先に作らない

## Documentation Rules
- 設計相談は `docs/plan.md` に書く
- `README.md` は確定した使い方だけを書く

## Workflow Constraints
- PDF は移動だけで内容を変更しない
- 当面の入力は `downloads/` の PDF のみ
- PDF 処理は 2 段階で進める
- ユーザーが `downloads/` の PDF を 1 本処理すると依頼した場合は、第1段階として Docling と refine までを連続で行い、refine 結果の確認を促してから止まる
- 第1段階では Docling と refine まで連続で行い、refine 結果の確認をユーザーへ促す
- 第2段階では、ユーザー確認後に bilingual を行う

## Decision Rules
- 既存の実装でも要件を満たす可能性がある場合は、先に変更しない
- 実装方針が複数ある場合は、変更前に選択肢を示す
- 選択肢を示すときは、各案のメリット・デメリットを短く書く
- 標準ライブラリや既存依存の置き換えは、先に確認してから行う

## Code Comment Rules
- コメントは、そのファイルだけを読んでも意味が通るように書く
- チャット上の経緯や一時的な相談内容をコメントに書かない
- コメントは実装の意図、制約、理由を簡潔に書く

## Command Style
- 仮想環境を使うコマンドは、原則として `./.venv/bin/python` や `./.venv/bin/pip` のように明示パスで示す
- `source .venv/bin/activate` を前提にした提案は避ける
