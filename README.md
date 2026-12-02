# Claude

A lightweight Python CLI (`oss-check`) that checks whether a repository includes standard open-source community files (`README.md`, `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`).

## Installation

```bash
pip install -e .
```

## Usage

```bash
oss-check .
```

Or run directly without installing:

```bash
PYTHONPATH=src python -m claude_oss_kit.cli .
```

## Running Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Docs
- [LoopDesk Business Plan](BUSINESS_PLAN.md)
- [Contributing](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
