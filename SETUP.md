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

## 3. Install the requirements

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Verify the install

```bash
python -c "import pandas, numpy, sklearn, fastapi; print('OK')"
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

- `.venv/` should not be committed. If/when this becomes a git repo, add it to
  `.gitignore`:

  ```bash
  echo ".venv/" >> .gitignore
  ```

- `requirements.txt` currently has no version pins, so installs aren't fully
  reproducible. Once the environment works, you can freeze exact versions:

  ```bash
  pip freeze > requirements.txt
  ```
