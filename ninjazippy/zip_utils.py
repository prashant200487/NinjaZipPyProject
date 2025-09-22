import os
import py7zr

def zip_folder(input_path: str, output_path: str):
    """Compress a file or folder into a .7z archive."""
    input_path = os.path.abspath(input_path)
    output_path = os.path.abspath(output_path)

    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input not found: {input_path}")

    with py7zr.SevenZipFile(output_path, 'w') as archive:
        if os.path.isdir(input_path):
            archive.writeall(input_path, arcname=os.path.basename(input_path))
        else:
            archive.write(input_path, arcname=os.path.basename(input_path))

def unzip_file(archive_path: str, output_dir: str):
    """Extract a .7z archive into the given folder."""
    archive_path = os.path.abspath(archive_path)
    output_dir = os.path.abspath(output_dir)

    if not os.path.exists(archive_path):
        raise FileNotFoundError(f"Archive not found: {archive_path}")

    if not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    with py7zr.SevenZipFile(archive_path, 'r') as archive:
        archive.extractall(path=output_dir)
