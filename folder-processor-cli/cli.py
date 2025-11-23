import argparse
from core.file_ingestor import ingest_folder
from core.json_writer import write_json

def main():
    parser = argparse.ArgumentParser(description="Folder Processing CLI Tool")
    parser.add_argument("folder", help="Path to the folder you want to process")
    parser.add_argument(
        "-o", "--output",
        help="Output JSON file name",
        default="output.json"
    )
    args = parser.parse_args()
    print(f"📂 Processing folder: {args.folder}")
    data = ingest_folder(args.folder)
    write_json(data, args.output)
    print(f"✅ Done! Output saved to {args.output}")

if __name__ == "__main__":
    main()
