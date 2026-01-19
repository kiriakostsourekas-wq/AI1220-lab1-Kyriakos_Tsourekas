# file_io.py
import os
import base64

def encode_file(path):
    """Read a file and return its base64-encoded contents.

    Args:
        path (str): Path to the file on disk.

    Returns:
        str: Base64-encoded contents of the file, decoded as UTF-8 text.

    Raises:
        OSError: If the file cannot be opened or read.
    """
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def list_files(dirpath):
    """Yield (name, path) pairs for files in a directory.

    Args:
        dirpath (str): Directory to scan for files.

    Yields:
        tuple[str, str]: Filename and full path for each file in the directory.

    Raises:
        OSError: If the directory cannot be accessed.
    """
    for name in os.listdir(dirpath):
        path = os.path.join(dirpath, name)
        if os.path.isfile(path):
            yield name, path
