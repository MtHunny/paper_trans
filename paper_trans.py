from argparse import ArgumentParser
from pathlib import Path

# pdf2markdown.pyからのインポート
import pdf2markdown
# markdown_trans.pyからのインポート
import markdown_trans
from common import FileIO


# 入出力ファイル名(初期にはNaN)
INPUT_FILE = "NaN"
OUTPUT_FILE = "NaN"

# オプション取得の関数
def get_option():
    argparser = ArgumentParser()
    argparser.add_argument('-i', '--input',
                           default="NaN",
                           help='Input File Name')
    argparser.add_argument('-o', '--output',
                           default="NaN",
                           help='Output File Name')
    return argparser.parse_args()

def main():
	# ファイル入出力の設定
	file_io = FileIO()
	file_io.get_option()
	file_io.validate_files()

	input_path = Path(file_io.input_file)

	# 中間Markdownファイル（同ディレクトリ、拡張子を .md に）
	intermediate_md = input_path.with_suffix(".md")

	# 最終出力ファイル名（指定があればそれを使い、なければ <input>_translated.md）
	if file_io.output_file != "NaN":
		final_output = Path(file_io.output_file)
	else:
		final_output = input_path.with_name(input_path.stem + "_translated.md")

	print(f"Converting PDF -> Markdown: {input_path} -> {intermediate_md}")
	# PDFをMarkdownへ（中間ファイルに書き出す）
	pdf2markdown.pdf_to_text(str(input_path), str(intermediate_md))

	print("Translating Markdown -> Translated Markdown...")
	# Markdownを翻訳して最終出力に書き出す
	markdown_trans.translate_markdown(str(intermediate_md), str(final_output))

	print(f"Done. Translated markdown saved to: {final_output}")

if __name__ == "__main__":
	main()

