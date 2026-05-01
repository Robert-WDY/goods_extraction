from __future__ import annotations
import argparse
import json
from pathlib import Path
from app.pipeline.orchestrator import IngestionOrchestrator


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("zip_path")
    args = parser.parse_args()
    data = Path(args.zip_path).read_bytes()
    result = IngestionOrchestrator().ingest_zip_bytes(data, source_name=Path(args.zip_path).name)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
