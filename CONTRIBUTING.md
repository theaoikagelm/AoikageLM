# Contributing to AoikageLM

## Getting Started

```bash
git clone https://github.com/theaoikagelm/AoikageLM.git
cd AoikageLM
pip install -e ".[dev]"
pytest tests/ -v
```

## Development Workflow

1. Fork and create a feature branch: `feature/your-feature`
2. Write tests first — all new signal logic requires test coverage
3. Run the full suite before committing: `pytest tests/ -v`
4. Follow Conventional Commits: `feat:`, `fix:`, `test:`, `docs:`, `chore:`
5. Open a pull request against `main`

## Code Standards

- Python 3.10+ type hints throughout
- No external runtime deps beyond `requirements.txt`
- Analyzer classes must expose a `score(signal: TokenSignal) -> float` method
- Scores always in `[0.0, 100.0]`

## Adding a New Signal Analyzer

1. Create `aoikage/analyzers/your_analyzer.py`
2. Implement `score(self, t: TokenSignal) -> float`
3. Add tests in `tests/test_analyzers.py`
4. Wire into `AoikageEngine` weights in `aoikage/engine.py`

## Reporting Issues

Open an issue with the token address, input signal data, and the unexpected prediction you received.
