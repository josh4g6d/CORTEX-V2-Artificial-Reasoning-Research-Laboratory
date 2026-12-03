# CORTEX · Artificial Reasoning Investigation Laboratory

CORTEX runs a small transformer on your computer, lets you intervene during its forward pass and preserves the results for replay. The native model starts with random weights. You can examine the same question before training, after training and under a counterfactual edit. Read **FINAL_ENGINEERING_REPORT.md** for the audited scope and **ACCEPTANCE_MATRIX.md** for outstanding requirements.

## Start on Windows

Use 64-bit Python **3.13** and an internet connection for the first installation. Extract the whole ZIP, open PowerShell in the extracted **CORTEX** folder and run:

```powershell
.\scripts\setup.ps1
.\scripts\start.ps1
```

If Python 3.13 is missing, install it from PowerShell with `winget install --id Python.Python.3.13 --exact --architecture x64`, then reopen PowerShell.

If you previously tried the Python 3.12 release, extract this ZIP into a fresh folder. The launcher creates a dedicated **.venv313** environment and uses the same default research data directory. To check the interpreter before setup, run `py -3.13 --version`.

Open **http://127.0.0.1:8740** and leave PowerShell running. The native workstation runs on CPU with one compute worker. The setup downloads the CPU PyTorch wheel and Python dependencies. The browser assets and font are included. No API key, paid inference, npm or GPU is required. Optional pretrained weights require a separate download. If Windows blocks a downloaded script on your machine, the direct commands below provide the same installation and startup.

```powershell
py -3.13 -m venv .venv313
.\.venv313\Scripts\python.exe -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.9.1+cpu
.\.venv313\Scripts\python.exe -m pip install -r requirements.txt
.\.venv313\Scripts\python.exe -m cortex health
.\.venv313\Scripts\python.exe -m cortex serve
```

Press **Ctrl+C** in the server window to stop it. From a second PowerShell window you can also run `.\scripts\stop.ps1`. By default the launcher keeps your runs under **CORTEX-data** in your user profile. You can move the archive location with `.\scripts\start.ps1 -DataDir D:\CortexResearch`. Use the same data directory for subsequent launches and headless checkpoint commands.

## First investigation

1. Open the question library and choose **M01**. It asks for the value of (17 + 29) mod 113. Select **Nano-Micro**, seed **42** and **Detailed**. Run the investigation. Random weights generally predict an incorrect answer; the detailed mode records intermediate activations for later analysis.

2. After the run finishes, open the recorded investigation. Use the microscope and attribution tools to inspect layer activations, attention patterns and residual stream contributions.

3. Train a short run with the Nano-Micro preset on modular addition, then re-run the same question and compare checkpoints.

Full documentation, validation studies, source metrics and the complete acceptance matrix are included in this repository.

## Command-line examples

```bash
python -m cortex run M01 --mode detailed --max-tokens 1
python -m cortex train --preset Nano-Micro --modulus 17 --steps 50
python -m cortex checkpoints
python -m cortex compare BEFORE_CHECKPOINT_ID AFTER_CHECKPOINT_ID
python -m cortex --out run.json export RUN_ID
python -m cortex --out bench.json benchmark
python -m cortex.features lens --steps 120
python -m cortex.features dictionary --steps 120
python -m cortex.science references
python -m cortex.research study --modulus 7 --steps 20 --seeds 11 23 --out studies
python -m cortex.native --help
python -m cortex.adapters --help
```

`run`, `train`, `cancel`, `export` and `archive` communicate with the running workstation. The other examples work offline with the installed dependencies. Each native command uses local computation. Linux users can create a Python 3.13 environment with `python3.13 -m venv .venv313`, install the same dependencies with `.venv313/bin/python`, and run `.venv313/bin/python -m cortex serve`.

## Guides and validation

| File | What it covers |
|---|---|
| docs/NATIVE_MODEL_LAB.md | Transformer equations, hook names, seeded weights, checkpoints and numerical experiments |
| docs/TASK_LABORATORY.md | Reference semantics, counterfactuals, grouping and train/test separation |
| docs/SCIENCE.md | Causal metrics, Fourier analysis, probes, controlled circuits and statistical interpretation |
| docs/RESEARCHER_GUIDE.md | Choosing comparison groups and interpreting an unexpected result |
| docs/DEVELOPER_GUIDE.md | Application entry points, data boundaries, extension instructions and tests |
| docs/TOY_SUPERPOSITION.md | Controlled sparse-feature experiments and interference metrics |
| docs/ADAPTERS.md | Verified Pythia and SmolLM2 snapshots, downloads and offline model operations |
| docs/RESEARCH_STUDIES.md | Reproducing the cross-seed modular and relational studies |
| docs/LOCAL_SERVICE.md | API requests, persistence, job lifecycle and recorded experiments |
| docs/RESEARCH_MATRIX.md | Research references and the corresponding implementation boundaries |
| docs/validation/ | Developer-machine measurements, reference experiments and model checks |
| docs/ORIGINAL_SPECIFICATION.md | Complete scope of the supplied 101-section brief |

Run `.\scripts\test.ps1` for the Python test suite. Use `.\scripts\benchmark.ps1` to measure your own hardware. The archive includes a digest for each packaged file in **CONTENTS.sha256.json**. Recheck it with `python scripts/package.py --verify PATH_TO_ZIP`.
