from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import torch
from PIL import Image

from datasets.dataset_factory import DatasetFactory
from datasets.faceforensics import FaceForensicsDataset
from datasets.statistics import DatasetStatistics
from datasets.validator import validate_dataset


def _write_image(path: Path) -> None:
    image = np.zeros((16, 16, 3), dtype=np.uint8)
    Image.fromarray(image).save(path)


def test_faceforensics_dataset_reads_manifest_and_returns_sample() -> None:
    with TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        image_path = root / "train" / "real" / "sample_1.png"
        image_path.parent.mkdir(parents=True, exist_ok=True)
        _write_image(image_path)

        manifest = [
            {
                "image_path": str(image_path.relative_to(root)),
                "label": "real",
                "split": "train",
            }
        ]
        manifest_path = root / "metadata.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        config = {
            "dataset": {
                "name": "faceforensics",
                "root_dir": str(root),
                "metadata_path": str(manifest_path),
                "split": "train",
                "image_size": 16,
            }
        }

        dataset = FaceForensicsDataset(config=config, split="train")
        sample = dataset[0]

        assert len(dataset) == 1
        assert sample["label"] == "real"
        assert isinstance(sample["image"], torch.Tensor)
        assert sample["image"].shape[0] == 3
        assert sample["image"].shape[1] == 16
        assert "FaceForensicsDataset" in repr(dataset)


def test_dataset_factory_creates_dataset_from_config() -> None:
    with TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        image_path = root / "train" / "fake" / "sample_2.png"
        image_path.parent.mkdir(parents=True, exist_ok=True)
        _write_image(image_path)

        manifest = [{"image_path": str(image_path.relative_to(root)), "label": "fake", "split": "train"}]
        manifest_path = root / "metadata.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        config_path = root / "config.yaml"
        config_path.write_text(
            "dataset:\n"
            f"  name: faceforensics\n"
            f"  root_dir: {root}\n"
            f"  metadata_path: {manifest_path}\n"
            "  split: train\n",
            encoding="utf-8",
        )

        dataset = DatasetFactory.from_config(config_path)

        assert dataset is not None
        assert len(dataset) == 1


def test_validator_reports_integrity_issues() -> None:
    with TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        good_path = root / "train" / "real" / "good.png"
        good_path.parent.mkdir(parents=True, exist_ok=True)
        _write_image(good_path)

        bad_path = root / "train" / "fake" / "missing.png"
        bad_path.parent.mkdir(parents=True, exist_ok=True)

        manifest = [
            {"image_path": str(good_path.relative_to(root)), "label": "real", "split": "train"},
            {"image_path": str(bad_path.relative_to(root)), "label": "fake", "split": "train"},
        ]
        manifest_path = root / "metadata.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        config = {
            "dataset": {
                "name": "faceforensics",
                "root_dir": str(root),
                "metadata_path": str(manifest_path),
                "split": "train",
            }
        }

        dataset = FaceForensicsDataset(config=config, split="train")
        report = validate_dataset(dataset)

        assert report["missing_files"] == 1
        assert report["sample_count"] == 2


def test_dataset_statistics_summary_contains_core_metrics() -> None:
    with TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        image_path = root / "train" / "real" / "good.png"
        image_path.parent.mkdir(parents=True, exist_ok=True)
        _write_image(image_path)

        manifest = [{"image_path": str(image_path.relative_to(root)), "label": "real", "split": "train"}]
        manifest_path = root / "metadata.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        config = {
            "dataset": {
                "name": "faceforensics",
                "root_dir": str(root),
                "metadata_path": str(manifest_path),
                "split": "train",
            }
        }

        dataset = FaceForensicsDataset(config=config, split="train")
        stats = DatasetStatistics(dataset)
        summary = stats.summary()

        assert summary["num_samples"] == 1
        assert summary["num_classes"] == 1
        assert summary["samples_per_class"]["real"] == 1
