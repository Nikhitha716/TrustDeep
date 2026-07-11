# Project Architecture

## Project Name

TrustDeep

## Research Goal

Build a research-grade repository foundation for trustworthy multi-task deepfake forensics with a modular and extensible architecture.

## Frozen Architecture

The repository structure and top-level organization are intentionally frozen for the current milestone. Future implementation work should remain aligned with this scaffold.

## Current Milestone

Infrastructure and repository setup only. No research implementation, model code, datasets, or training loops are included at this stage.

## Repository Structure

- configs/: reusable YAML configuration templates
- data/: storage hierarchy for data assets
- datasets/: dataset-related project modules
- models/: model architecture scaffolding
- training/: training orchestration scaffolding
- evaluation/: evaluation scaffolding
- app/: application entry points
- utils/: reusable utilities
- outputs/: generated artifacts and logs
- notebooks/: analysis notebooks
- scripts/: automation scripts
- tests/: pytest-based tests
- docs/: documentation

## Coding Standards

- Follow PEP8 style.
- Use type hints consistently.
- Write Google-style docstrings.
- Prefer pathlib for filesystem operations.
- Keep utilities small, modular, and reusable.
- Avoid hardcoded paths in code.

## Development Workflow

1. Create or update configuration files in configs/.
2. Add reusable utilities under utils/.
3. Keep new modules narrowly scoped and documented.
4. Run tests before finalizing changes.
5. Use pre-commit hooks and CI checks to validate formatting and quality.

## Reserved Research Modules

The directory models/erm/ is reserved for research implementation and must remain empty until explicitly instructed.

## Future Milestones

- add configuration-driven training pipeline scaffolding
- add evaluation and reporting utilities
- introduce reproducible experiment management
- add research-specific module implementations under the appropriate directories

## Implementation Roadmap

- Milestone 1: repository foundation and developer tooling
- Milestone 2: configuration and utility infrastructure
- Milestone 3: training and evaluation scaffolding
- Milestone 4: research module integration
