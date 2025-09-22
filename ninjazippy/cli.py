import argparse
import sys
from . import zip_utils

def main(argv=None):
    parser = argparse.ArgumentParser(description="NinjaZipPy: Simple 7z zipper/unzipper")
    subparsers = parser.add_subparsers(dest="command")

    # zip command
    zip_parser = subparsers.add_parser("zip", help="Compress files/folders into .7z")
    zip_parser.add_argument("input", help="File/Folder to compress")
    zip_parser.add_argument("output", help="Output .7z archive (e.g. out.7z)")

    # unzip command
    unzip_parser = subparsers.add_parser("unzip", help="Extract .7z archive")
    unzip_parser.add_argument("archive", help="Archive file to extract (e.g. in.7z)")
    unzip_parser.add_argument("output", help="Output folder")

    args = parser.parse_args(argv)

    try:
        if args.command == "zip":
            zip_utils.zip_folder(args.input, args.output)
            print(f"✅ Zipped {args.input} -> {args.output}")

        elif args.command == "unzip":
            zip_utils.unzip_file(args.archive, args.output)
            print(f"✅ Extracted {args.archive} -> {args.output}")

        else:
            parser.print_help()
            return 1
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        return 2

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
