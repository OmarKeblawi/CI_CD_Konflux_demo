# CI_CD_konflux (Dummy Environment)

Minimal demo project to run `pipeline.sh` with:
- A tiny Python function (`add.py`)
- Simple tests (`tests/test_add.py`)
- A basic container build (`Dockerfile`)

## Run

From this folder:

```bash
bash pipeline.sh
```

The script will:
1. Run CI tests using `python3 -m pytest tests/`
2. Run CD image build using `podman build -t my-app-prod:latest .`

## Requirements

- `python3`
- `podman`

## Files

- `add.py`: simple add function.
- `tests/test_add.py`: basic test cases.
- `pytest/`: local lightweight `pytest` module used by this demo.
- `pipeline.sh`: CI/CD script.
- `Dockerfile`: image build definition.