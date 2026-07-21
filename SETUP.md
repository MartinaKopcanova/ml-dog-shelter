# Environment Setup

Instructions for setting up the Python virtual environment and installing
dependencies for **ml-dog-shelter**.

> Requires Python 3.12+ (developed against 3.12.2). Check with `python3 --version`.

## 1. Create the virtual environment

From the project root (`ml-dog-shelter/`), create a virtual environment in a
`.venv/` folder:

```bash
python3 -m venv .venv
```

## 2. Activate it

**macOS / Linux (zsh or bash):**

```bash
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

Once activated, your shell prompt is prefixed with `(.venv)` and `python` /
`pip` resolve to the environment.

## 3. System dependencies (not installed by pip)

Some packages rely on native libraries that `pip` cannot install. Install these
**before** the Python requirements.

**`libomp`** — the OpenMP runtime required by `lightgbm`. Without it, `pip
install` succeeds but `import lightgbm` fails with
`Library not loaded: @rpath/libomp.dylib`.

**macOS (Homebrew):**

```bash
brew install libomp
```

On Linux, the OpenMP runtime (`libgomp`) is typically already present; if not,
install it via your package manager (e.g. `apt-get install libgomp1`).

## 4. Install the requirements

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Verify the install

```bash
python -c "import pandas, numpy, sklearn, fastapi, lightgbm; print('OK')"
pip list
```

## Deactivating

To leave the virtual environment:

```bash
deactivate
```

## VS Code

After creating `.venv`, VS Code usually prompts to select the new environment —
accept it so the integrated terminal and notebooks use it. Otherwise, run
**Python: Select Interpreter** from the Command Palette and pick `./.venv`.

## Notes

- `.venv/` is already excluded via `.gitignore` and should not be committed.

- `requirements.txt` is pinned to exact versions (via `pip freeze`) for
  reproducibility. After adding a new package, refresh the pins with:

  ```bash
  pip freeze > requirements.txt
  ```

  Note that native/system dependencies (see step 3) are **not** captured by
  `pip freeze` — record those here in this file.
