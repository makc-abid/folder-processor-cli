import os
from .hashing import get_sha256
from .metadata import get_metadata

def ingest_folder(folder_path):
    results = []
    for item in os.listdir(folder_path):
        file_path = os.path.join(folder_path, item)
        if os.path.isfile(file_path):
            results.append({
                "file_name": item,
                "hash": get_sha256(file_path),
                "metadata": get_metadata(file_path)
            })
    return {
        "total_files": len(results),
        "files": results
    }
