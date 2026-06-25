
from pathlib import Path

src_dir = Path(__file__).resolve(strict=True).parent.resolve(strict=True)
workspace_dir = src_dir.parent.resolve(strict=True)

def ensure_parent(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    return path.resolve()

def ensure_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path.resolve()

output_dir = ensure_dir(workspace_dir / 'out')
input_dir = ensure_dir(workspace_dir / 'input') # Common global place to put input files

data_source_dir = (workspace_dir / 'data').resolve(strict=True)
source_csv = ensure_parent(data_source_dir / 'table.csv')


