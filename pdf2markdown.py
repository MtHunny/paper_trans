from docling.document_converter import DocumentConverter
from pathlib import Path
from common import FileIO

def pdf_to_text(input_path: str, output_path: str | None = None) -> str:
    converter = DocumentConverter()
    result = converter.convert(input_path)
    if output_path:
        Path(output_path).write_text(result.document.export_to_markdown(), encoding="utf-8")
    return result.document.export_to_markdown()

def main():
    # ファイル入出力の設定
    file_io = FileIO()
    file_io.get_option()
    file_io.validate_files()

    # PDFをMarkdownに変換
    pdf_to_text(file_io.input_file, file_io.output_file)

if __name__ == "__main__":
    main()