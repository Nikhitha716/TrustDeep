from __future__ import annotations

from pathlib import Path

from datasets.dataset_factory import DatasetFactory
from utils.yaml_loader import load_yaml


def main() -> None:
    """Verify dataset configuration and instantiate a dataset."""
    config_path = Path("configs/datasets.yaml")
    config = load_yaml(config_path)
    dataset = DatasetFactory.from_config(config=config)
    print(f"Loaded dataset with {len(dataset)} samples")


if __name__ == "__main__":
    main()
