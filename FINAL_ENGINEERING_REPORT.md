# CORTEX V2 engineering report

CORTEX is a local CPU workstation for experiments on the relationship between model parameters, internal representations and behaviour. The distributed native model is an original randomly initialised pre-norm decoder-only transformer. The standard preset has two blocks, width 64, four heads per block, 140,800 trainable parameters and 38 observable hook sites. A smaller 45,472-parameter preset is available for CPU experiments.

## Release verification

| Check | Measured result |
|---|---|
| Source audit | cloc 2.06 counted **25,538** eligible physical source lines. **20,868** are application, frontend or operational code and **4,670** are tests. |
| Python tests | **358 passed**, with the optional model stack installed, from a fresh ZIP extraction. |
| Statement coverage | **83.5%** across the cortex Python package under the automated Python suite. |
| Browser journeys | **5 passed** with headless Chromium 140 and the native service in the clean release environment. Includes training and checkpoint reload, recorded causal investigation, tensor and weight views, archive/replay, instrument fitting, and narrow-screen navigation. |
| Live detailed investigations | **20 of 20 jobs completed**, with ordered events, tensor manifests and matching JSON exports. Nano-Micro seed 42 scored **0/20** with one generated token. |
| Dependency installation | A fresh Linux Python 3.13.5 virtual environment installed the declared CPU dependencies. pip dependency checks passed. The native service, HTML shell and actual model computation passed the installation health check. |
| Known mechanisms | Reference networks recover constructed route effects. Mediation calibration includes a deliberately misleading observational fit. See docs/validation/known_mechanisms.json and causal_calibration.json. |
| Optional models | Development validations used official Pythia step0 and step1 and SmolLM2 main. Actual local inference, residual readouts, a controlled patch and Pythia revision comparison are recorded. |
| Distribution | Source ZIP has a per-member SHA-256 inventory. The package script independently reads back, CRC-checks and hashes every packaged member. |

The line count follows cloc's physical-code convention after standard Black and Prettier formatting. It includes syntax delimiters and substantive tests. It excludes comments, blank lines, documentation, third-party font assets, JSON results, model weights, installed dependencies, build outputs and duplicate files. Read SOURCE_CODE_METRICS.json for the per-file audit. Source volume is a separate acceptance measure from the scientific claims.

## Scientific outcomes

In the reduced mod-11 training run, Nano-Micro trained for 200 gradient updates, scored 23/72 on training and 1/12 on held-out test problems. None of its 12 validation predictions were correct. This run did not establish generalisation. The data manifest, model fingerprints, environment and raw attempts are retained in docs/validation/reduced_mod11.json.

Developmental studies also compare two initialisation seeds and explicit-step versus answer-only supervision on modular addition and relational composition. A separate toy superposition study compares learned bottlenecks against a linear control. The measured toy effects establish behaviour of a constructed research setting. They do not identify a mechanism in the native model.

## CPU performance

On Linux with one CPU thread and a batch of one, the 17-token M01 prompt took 0.325 ms for an ordinary Nano--Micro forward pass and 0.385 ms with full capture (medians of eleven runs). The capture contained 21 tensors and 85,272 bytes. Maximum absolute logit difference was 0.0. The complete timings and process-memory sample are in docs/validation/benchmark.json.

## Architecture and operation

FastAPI serves the local workstation and submits jobs to a bounded worker. The CPU model executes through PyTorch. SQLite stores research metadata, jobs, annotations and archives. The browser UI provides the question library, training controls, microscope, attribution tools and comparison views. Full details are in the docs/ directory.
