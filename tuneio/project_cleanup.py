"""Identify project-local tuneio data without recursively deleting directories."""
from contextlib import closing
import os
from pathlib import Path

from .artifacts import read_json
from .optimization import KIND
from .product_config import ProductConfig, config_document
from .storage import StorageUnavailable, connect_readonly


def cleanup_files(root, selected):
    files = set()
    databases = {root / '.autotuner' / 'metrics.sqlite3'}
    for directory, folders, names in os.walk(root):
        parent = Path(directory)
        folders[:] = [name for name in folders
                      if not name.startswith('.') and name not in {'node_modules', 'venv', '__pycache__'}
                      and (parent / name).resolve() == parent / name]
        for name in names:
            path = parent / name
            if path.suffix.lower() != '.json' or path.is_symlink() or path.resolve() != path:
                continue
            try:
                data, _ = read_json(path, 32 * 1024 * 1024)
                if data.get('schema_version') != 1:
                    continue
                if data.get('kind') == KIND:
                    raw, _ = config_document(path)
                elif set(ProductConfig.model_fields) <= data.keys() or path == selected:
                    raw = data
                else:
                    kind = data.get('kind')
                    if ((kind in ('active', 'passive') and {'baseline_id', 'tool_version', 'config_digest'} <= data.keys())
                            or (kind == 'matched-read-comparison' and {'baseline_id', 'optimized_id', 'tool_version'} <= data.keys())
                            or {'tool_version', 'session_id', 'config_digest', 'routes'} <= data.keys()):
                        files.add(path)
                    continue
                config = ProductConfig.model_validate(raw)
                databases.add(path.parent / config.metrics.storage_path)
                files.add(path)
            except (ValueError, OSError):
                continue

    # The SQLite application ID identifies tuneio storage, even at a custom path.
    for database in databases:
        resolved = database.resolve()
        if not resolved.is_relative_to(root) or database.is_symlink() or not resolved.is_file():
            continue
        try:
            with closing(connect_readonly(resolved)):
                pass
        except StorageUnavailable:
            continue
        files.add(resolved)
    return sorted(files)

