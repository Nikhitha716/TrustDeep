# GitHub Copilot Instructions for TrustDeep

## 1. Project Overview

TrustDeep is a research-grade deep learning framework for trustworthy multi-task deepfake forensics. The repository is intended to support the development of a robust, modular, and extensible system for analyzing synthetic media, producing evidence-based forensic outputs, and supporting future research publication work.

The project is designed with long-term maintainability in mind. It should be structured for reproducible experimentation, clean software engineering practices, and clear separation of concerns across data handling, model components, training, evaluation, and reporting.

## 2. Research Goals

The primary objective of TrustDeep is to build a trustworthy multi-task forensic system that can support evidence-guided analysis of deepfake-related content. The repository is intended to serve as the engineering foundation for a research effort that may eventually be submitted as part of an IEEE conference paper.

The project should prioritize rigor, clarity, and architectural discipline over ad hoc implementation. Any development work must remain aligned with the research vision and the repository’s frozen architecture.

## 3. Frozen Architecture

The project architecture is frozen. It must not be changed without explicit approval from the project owner or designated maintainer.

The high-level pipeline must remain:

Input

↓

Preprocessing

↓

Shared Backbone

↓

Multi-task Heads

↓

Evidence Retrieval

↓

Evidence Reliability Module (reserved)

↓

Final Forensic Report

This architecture defines the intended organization of the system and must be preserved unless a formal change request is approved.

## 4. Reserved Modules

The directory models/erm/ is reserved for future research implementation.

No implementation should be generated there unless explicitly requested. This area must remain empty or contain only explicitly approved research infrastructure until further instruction is provided.

## 5. Coding Standards

All code generated for this repository must follow these standards:

- PEP8 style
- Type hints on functions and classes where appropriate
- Google-style docstrings for public classes, functions, and modules
- Use pathlib for filesystem operations
- Prefer reusable utilities over duplicated logic
- Favor configuration-driven programming over hardcoded behavior
- Avoid hardcoded paths in source code
- Do not duplicate logic across modules
- Keep modules small, focused, and maintainable

Code should be production-quality, readable, and consistent with the rest of the repository.

## 6. Repository Structure

The repository structure is organized as follows:

- configs/: YAML configuration files for runtime behavior, model settings, training options, datasets, and logging.
- datasets/: dataset-related code and data pipeline organization.
- models/: model architecture modules, including backbone, heads, retrieval, and reserved research components.
- training/: training-related orchestration and pipeline infrastructure.
- evaluation/: evaluation scripts, metrics, and reporting utilities.
- outputs/: generated artifacts such as checkpoints, logs, predictions, visualizations, and reports.
- utils/: reusable helper modules and shared infrastructure code.
- tests/: unit tests and validation coverage.
- scripts/: repository automation and development scripts.
- docs/: design documentation, architecture notes, and project references.
- app/: application-facing entry points or user interfaces when needed.

Maintain this structure unless a formal architecture change is approved.

## 7. Development Workflow

Development should follow this implementation order:

Infrastructure

↓

Dataset Pipeline

↓

Backbone

↓

Multi-task Learning

↓

Training

↓

Evaluation

↓

Retrieval

↓

ERM

↓

UI

This sequence reflects the intended progression from foundational engineering work to advanced research capabilities.

## 8. Copilot Behaviour

When contributing to TrustDeep, GitHub Copilot should:

- Generate production-quality code
- Generate modular classes and functions
- Prefer maintainable software design over quick patches
- Never generate placeholder code
- Never invent datasets
- Never invent research algorithms
- Always ask before changing the architecture
- Always follow SOFTWARE_DESIGN.md when it exists
- Preserve the repository’s intended structure and conventions

Copilot should avoid speculative or unsupported implementation choices and should keep changes aligned with the project’s stated goals.

## 9. Documentation Rules

All documentation requirements must be satisfied:

- Every public class must include documentation
- Every function must include documentation
- Every module must include documentation

Documentation should be concise, precise, and useful for future contributors and researchers.

## 10. Testing Rules

Every major module should include unit tests where appropriate. Tests should verify core behavior and help protect repository quality over time.

Testing should be treated as a required part of software development and not as an afterthought.

## 11. Logging Rules

Use Loguru for structured application logging.

Do not use print() for production code. Logging should be explicit, informative, and consistent across the project.

## 12. Configuration Rules

All configurable behavior must be placed in YAML configuration files rather than embedded directly in source code. This includes settings that affect training, evaluation, paths, logging, and other runtime behavior.

## 13. Commit Rules

Commits should be small and focused.

Commit messages should be meaningful, descriptive, and specific to the changes made.

## 14. Closing Instruction

This document is the permanent instruction manual for GitHub Copilot while developing TrustDeep.
