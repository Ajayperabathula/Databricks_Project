# Databricks Project

A Python project scaffold using Databricks Asset Bundles for deployment.

## Project layout

- `src/databricks_project/` — Python application code
- `resources/` — bundle resource definitions, such as jobs and pipelines
- `tests/` — automated tests
- `databricks.yml` — bundle and deployment target configuration

## Get started

1. Install and authenticate the Databricks CLI for your workspace.
2. Create and activate a Python virtual environment, then install the test dependencies:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -e ".[dev]"
   ```

3. Validate the bundle and run the local tests:

   ```powershell
   databricks bundle validate
   pytest
   ```

4. Deploy the bundle to the configured development workspace:

   ```powershell
   databricks bundle deploy
   ```

Add jobs or pipelines as YAML files under `resources/` and reference the Python
entry point at `src/databricks_project/main.py`.
