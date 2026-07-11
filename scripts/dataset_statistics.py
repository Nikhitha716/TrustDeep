from __future__ import annotations

from pathlib import Path

from datasets.dataset_factory import DatasetFactory
from datasets.statistics import DatasetStatistics
from utils.yaml_loader import load_yaml


def main() -> None:
    """Print dataset statistics for the configured dataset."""
    config = load_yaml(Path("configs/datasets.yaml"))
    dataset = DatasetFactory.from_config(config=config)
    stats = DatasetStatistics(dataset)
    print(stats.class_counts())
    print(stats.distribution())


if __name__ == "__main__":
    main()
