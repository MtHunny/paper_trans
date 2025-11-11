from argparse import ArgumentParser
from pathlib import Path

class FileIO:
    def __init__(self):
        self.input_file = "NaN"
        self.output_file = "NaN"

    def get_option(self):
        argparser = ArgumentParser()
        argparser.add_argument('-i', '--input',
                           default="NaN",
                           help='Input File Name')
        argparser.add_argument('-o', '--output',
                           default="NaN",
                           help='Output File Name')
        args = argparser.parse_args()
        self.input_file = args.input
        self.output_file = args.output
        return args

    def validate_files(self):
        if self.input_file == "NaN":
            print("Please enter options like... [-h] [-i INPUT] [-o OUTPUT]")
            exit(1)

        input_path = Path(self.input_file)
        if not input_path.exists():
            print(f"Input file not found: {self.input_file}")
            exit(1)

        if input_path.suffix.lower() != ".pdf":
            print("Warning: input file does not have .pdf extension.")

        if self.output_file != "NaN":
            output_path = Path(self.output_file)
            if not output_path.parent.exists():
                output_path.parent.mkdir(parents=True, exist_ok=True)
