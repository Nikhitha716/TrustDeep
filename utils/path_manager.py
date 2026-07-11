from __future__ import annotations

from pathlib import Path
from typing import Optional


class PathManager:
    """Manage repository-relative paths safely."""

    def __init__(self, root_dir: Optional[str | Path] = None) -> None:
        self.root_dir = Path(root_dir or ".").resolve()

    def resolve(self, *parts: str | Path) -> Path:
        """Resolve a path relative to the project root."""
        return self.root_dir.joinpath(*map(str, parts))
