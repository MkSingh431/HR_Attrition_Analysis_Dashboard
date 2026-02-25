# HR Analysis Dashboard

This repository contains a small Streamlit project for exploring HR data and an interactive dashboard.

**Project Contents**
- `dashboard.py`: Streamlit app that runs the interactive dashboard.
- `analysis.ipynb`: Jupyter notebook with exploratory analysis and model experiments.
- `HRData.csv`: Source dataset used by the dashboard and notebook.
- `requirements.txt`: Python dependencies for the project.

**Overview**
This project provides an interactive dashboard to explore HR data (employee attributes, attrition, etc.). The notebook contains analysis workflows and can be used to prototype additional features.

**Prerequisites**
- Python 3.8+ installed
- Optional: virtual environment (venv, conda) recommended

Step-by-step Setup
1. Open a terminal in the project root (where `dashboard.py` is located).
2. Create and activate a virtual environment (recommended):

   - Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```

   - Windows (cmd):
     ```cmd
     python -m venv .venv
     .venv\Scripts\activate.bat
     ```

   - macOS / Linux:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. Install dependencies from `requirements.txt`:

   ```bash
   pip install -r requirements.txt
   ```

4. (Optional) If your environment uses the included virtualenv shown in project context, you can activate it:

   ```bash
   source ".streamlit/Scripts/activate"
   ```

Running the dashboard
1. Launch Streamlit from the project root:

   ```bash
   streamlit run dashboard.py
   ```

2. In the browser, use the local address printed by Streamlit (e.g., `http://localhost:8501`).

Working with the dataset
- `HRData.csv` is read by the app/notebook. Keep it in the project root.
- If you replace the dataset, ensure the filename or `dashboard.py` paths are updated.

Exploratory notebook
- Open `analysis.ipynb` in Jupyter or VS Code to view the analysis steps, visualizations, and modeling experiments.
- Re-run cells after activating the same environment used for the dashboard to avoid dependency mismatches.

Project structure and important files
- `dashboard.py` — Streamlit app entrypoint. Edit to change UI, charts, or data preprocessing.
- `analysis.ipynb` — Notebook for deeper analysis, data cleaning, and prototyping.
- `HRData.csv` — Raw data file used by both the notebook and the app.
- `requirements.txt` — Pin dependencies. Run `pip freeze > requirements.txt` to update after changes.

Development notes
- To add new dependencies, activate the venv and run `pip install <package>` then update `requirements.txt`:

  ```bash
  pip freeze > requirements.txt
  ```

- Use Git to track changes. Keep large data files out of Git or use Git LFS if necessary.

Troubleshooting
- If Streamlit fails to start, ensure the environment is activated and `streamlit` is installed (`pip install streamlit`).
- If dataset loading fails, confirm `HRData.csv` exists in the project root and has expected columns.

Next steps / Ideas
- Add instructions to preprocess the CSV if needed.
- Add unit tests for data-loading functions.
- Add CI configuration to run linting and tests.

License & Contributing
- Add a LICENSE file if you intend to open-source the project.
- Create a `CONTRIBUTING.md` with contribution guidelines if collaborating.

Contact
- LinkedIn: http://www.linkedin.com/in/motilal-das-42b4a9254
- GitHub: https://github.com/MkSingh431

If you want, I can:
- Add a `README` badge for Python or Streamlit.
- Create a `CONTRIBUTING.md` and `LICENSE`.
- Run the app locally and verify it starts.
