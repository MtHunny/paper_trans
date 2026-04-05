from __future__ import annotations

import shutil
from pathlib import Path

from docling.document_converter import DocumentConverter


# このスクリプトは Step 1 専用です。
# downloads/ から PDF を 1 本選び、output/<stem>/ に移動して Markdown 化します。
ROOT_DIR = Path(__file__).resolve().parents[1]
DOWNLOADS_DIR = ROOT_DIR / "downloads"
OUTPUT_DIR = ROOT_DIR / "output"


def main() -> int:
    # 必要なディレクトリがなければ作成します。
    ensure_directories()
    pdf_path = select_pdf()
    paper_dir = build_paper_dir(pdf_path)
    markdown_path = convert_pdf_to_markdown(pdf_path, paper_dir)
    moved_pdf_path = move_pdf_to_output(pdf_path, paper_dir)

    print(f"PDF: {moved_pdf_path}")
    print(f"Markdown: {markdown_path}")
    return 0


def ensure_directories() -> None:
    DOWNLOADS_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def list_download_pdfs() -> list[Path]:
    # 当面の対象は PDF のみです。
    return sorted(
        path for path in DOWNLOADS_DIR.iterdir() if path.is_file() and path.suffix.lower() == ".pdf"
    )


def select_pdf() -> Path:
    candidates = list_download_pdfs()
    if not candidates:
        raise SystemExit("downloads/ に PDF がありません。")

    if len(candidates) == 1:
        return candidates[0]

    print("処理する PDF を選んでください:")
    for index, path in enumerate(candidates, start=1):
        print(f"{index}. {path.name}")

    while True:
        raw = input("番号: ").strip()
        if not raw.isdigit():
            print("数字で入力してください。")
            continue
        selected_index = int(raw)
        if 1 <= selected_index <= len(candidates):
            return candidates[selected_index - 1]
        print("範囲外です。")


def build_paper_dir(source_path: Path) -> Path:
    paper_dir = OUTPUT_DIR / source_path.stem
    paper_dir.mkdir(parents=True, exist_ok=True)
    return paper_dir


def move_pdf_to_output(source_path: Path, paper_dir: Path) -> Path:
    destination_path = paper_dir / source_path.name
    if destination_path.exists():
        raise SystemExit(f"出力先に同名ファイルが既にあります: {destination_path}")
    # 環境差の吸収のため、shutil.move() を利用してファイルを移動します。
    return Path(shutil.move(str(source_path), str(destination_path)))


def convert_pdf_to_markdown(pdf_path: Path, paper_dir: Path) -> Path:
    # 変換が成功するまで元の PDF は downloads/ に残します。
    converter = DocumentConverter()
    result = converter.convert(str(pdf_path))
    markdown_text = result.document.export_to_markdown()

    output_path = paper_dir / f"{pdf_path.stem}_docling.md"
    output_path.write_text(markdown_text, encoding="utf-8")
    return output_path


if __name__ == "__main__":
    raise SystemExit(main())
