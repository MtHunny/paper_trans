from pathlib import Path
from langchain_text_splitters import MarkdownHeaderTextSplitter
import lmstudio as lms
from common import FileIO

model = lms.llm("google/gemma-3n-e4b")
common_prompt = """
あなたは科学文書の翻訳の専門家です。英語で書かれた専門的な文章を、一般的な社会人が読みやすい日本語へ翻訳する技能に優れています。

次のセクションを英語から日本語へ翻訳してください。
文体はなるべく読みやすく自然な日本語で統一し、 **必ず段落構成を厳格に保持してください。** 原文と異なる位置で段落を分けることは禁止します。
ただし、なるべく省略はせずに全ての表現を日本語に含めることを最大限努力してください。

後続でPythonによるプログラム処理で利用します。
そのため、 **必ず翻訳文のみを返答するようにしてください。**

繰り返しますが、 **必ず段落構成を保持してください。**
後続の処理で、原文の段落数と翻訳文の段落数を比較し、等しい場合のみ次の処理に移ります。

---
"""

# 分割基準となるヘッダーと、そのメタデータでのキー名を指定
headers_to_split_on = [
    ("#", "Header1"),
    ("##", "Header2"),
    ("###", "Header3"),
    ("####", "Header4"),
    ("#####", "Header5"),
]

# Markdownを翻訳する関数
def translate_markdown(input_path: str, output_path: str | None = None) -> str:
    # Markdownファイルの読み込み
    markdown_text = Path(input_path).read_text(encoding="utf-8")

    # Markdownのセクションごとに分割
    splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=headers_to_split_on,
        strip_headers=False
        )
    sections = splitter.split_text(markdown_text)
    # 結果の配列（list of Document objects）
    # Documentオブジェクトは、`page_content`（テキスト）と`metadata`（ヘッダー情報）を持ちます
    section_contents = [doc.page_content for doc in sections]

    translated_sections = []
    for i, section in enumerate(section_contents):
        # sectionの内容を改行で区切って配列へ格納
        section_lines = section.split("\n")

        # section_headerに最初の行(ヘッダー)を格納
        section_header = section_lines[0] if section_lines else ""

        # section_bodyにヘッダー以降の本文を"\n\n"で結合して格納
        section_body = "\n\n".join(section_lines[1:]) if len(section_lines) > 1 else ""

        # 出力
        print(f"セクション {i+1} のヘッダー: {section_header}")
        print(f"セクション {i+1} の本文: {section_body[:60]}...")  # 本文の最初の60文字のみ表示        

        # lmstudioで翻訳実行
        prompt = common_prompt + section_body
        response = model.respond(prompt)
        print(f"セクション {i+1} の翻訳結果: {response.content[:60]}...")  # 翻訳結果の最初の60文字のみ表示

        # 翻訳結果を配列に格納
        translated_sections.append(section_header + "\n\n" + section_body + "\n\n" + response.content + "\n\n")

    # translated_sectionsを結合して最終的な翻訳文を作成
    translated_text = "\n".join(translated_sections)
    if output_path:
        Path(output_path).write_text(translated_text, encoding="utf-8")
    return translated_text

def main():
    # ファイル入出力の設定
    file_io = FileIO()
    file_io.get_option()
    file_io.validate_files()

    # Markdownを翻訳
    translate_markdown(file_io.input_file, file_io.output_file)

if __name__ == "__main__":
    main()
