"""Keep generated Pages artifacts small and report search index growth."""
from pathlib import Path
import gzip


def on_post_build(config):
    site = Path(config.site_dir)
    for source_map in site.rglob("*.map"):
        source_map.unlink()
    index = site / "search" / "search_index.json"
    if index.exists():
        data = index.read_bytes()
        size = len(gzip.compress(data, mtime=0))
        print(f"Search index: {len(data)} bytes, {size} bytes gzip")
        if size > 3 * 1024 * 1024:
            raise RuntimeError("Search index exceeds 3 MiB gzip budget")
