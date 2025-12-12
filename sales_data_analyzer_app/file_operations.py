import os
from typing import List
from .exceptions import FileProcessingError

def read_sales_file(path: str) -> List[str]:
    if not os.path.exists(path):
        raise FileProcessingError(f"Input file not found: {path}")
    with open(path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    return lines

def write_summary(path: str, lines: List[str]):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(line + "\n" for line in lines)