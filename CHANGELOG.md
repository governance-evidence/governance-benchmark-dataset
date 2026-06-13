# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.1] - 2026-06-13

### Fixed

- `benchmark.__version__` now matches the released version line (it had
  stayed at 0.1.0 after the v0.2.0 release; the package version is derived
  from this attribute, so installed metadata also reported 0.1.0).

### Added

- Hugging Face dataset card under `huggingface/README.md`; the
  `dev404ai/governance-benchmark-dataset` mirror is synced from tagged
  releases by `_huggingface/sync_hf_governance-benchmark-dataset.sh` in the
  development workspace.
- `dataset/CHECKSUMS.sha256` pinning every committed dataset file, with a
  test that recomputes the hashes so dataset drift is always an
  intentional, reviewed change.

## [0.2.0] - 2026-04-09

Zenodo release: [10.5281/zenodo.19479343](https://doi.org/10.5281/zenodo.19479343).

Detailed change notes pending; see GitHub release notes for the interim summary.

## [0.1.0] - 2026-03-27

Initial public release. Zenodo: [10.5281/zenodo.19248723](https://doi.org/10.5281/zenodo.19248723).

### Added

- Curated benchmark dataset covering four decision system architectures:
  deterministic rule engines, hybrid ML + rules, streaming feature-driven,
  and agentic AI.
- Evaluation harness for cross-architecture governance evidence feasibility.
- Governance evidence feasibility matrix across N4 framework properties.
- Apache-2.0 license for code, CC BY 4.0 for dataset content.
- CITATION.cff for academic citation.
