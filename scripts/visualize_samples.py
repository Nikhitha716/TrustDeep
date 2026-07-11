from __future__ import annotations

from pathlib import Path

from datasets.dataset_factory import DatasetFactory
from datasets.visualizer import DatasetVisualizer
from utils.yaml_loader import load_yaml


def main() -> None:
    """Save a sample visualization for the configured dataset."""
    config = load_yaml(Path("configs/datasets.yaml"))
    dataset = DatasetFactory.from_config(config=config)
    visualizer = DatasetVisualizer(dataset)
    output_path = Path("outputs/visualizations/sample.png")
    visualizer.save_sample(output_path)
    print(output_path)


if __name__ == "__main__":
    main()
