import os
import mimetypes
from datetime import datetime

def get_metadata(path):
    stat = os.stat(path)
    return {
        "size_bytes": stat.st_size,
        "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
        "mime_type": mimetypes.guess_type(path)[0]
    }
