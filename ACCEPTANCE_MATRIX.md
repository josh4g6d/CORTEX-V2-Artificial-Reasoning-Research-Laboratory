# Acceptance matrix

The section numbers refer to the supplied specification in docs/ORIGINAL_SPECIFICATION.md. A pass applies to the stated check. Partial rows identify important scope differences. Software correctness and scientific discovery have separate outcomes.

| Scope | Status | Evidence or remaining work |
|---|---|---|
| §4 source and application minimums | PASSED | SOURCE_CODE_METRICS.json gives independent cloc counts, code roles, file hashes and exclusions. |
| §5–7 native transformer and portability | PASSED | CPU PyTorch, seeded random initialisation, architecture counts, causal masking, per-head capture and parameter fingerprint. Equality tests cover plain and instrumented execution. |
| §8 training conditions | PASSED | Answer-only and explicit-step supervision, restricted memorisation, dense and fixed-support sparse presets. Optimizer continuation and cross-condition comparisons have tests. |
| §9–10 Pythia and SmolLM2 | PARTIAL | Real step0/step1 and SmolLM2-main checks, pinned safetensors, greedy/sampling and residual experiments. Operations are adapter-specific; all published Pythia checkpoints were not tested. |
| §11 checkpoint round trip | PASSED | Native immutable archive, content hashes, shape and member validation, safe restore and matched AdamW continuation tests. |
| §12–14 data and CPU training | PASSED | Twenty dataset families, canonical splits, explicit reference semantics, gradient-based updates and held-out evaluation. |
| §15 grokking | PARTIAL | Reproducible training, snapshot and frequency-intervention protocols. Short runs have measured results. A full mod-113 grokking replication has not been demonstrated. |
| §16–19 twenty questions and variants | PASSED | Ten maths and ten logic cases. A live detailed job and exported record were verified for each. CLI supports reproducible paired variant panels up to 1,000 problems. |
| §20–23 scientific execution and replay | PARTIAL | Quick/detailed/deep runs, recorded event replay, cancellation, annotations, native timed operation tape and speed controls. Extended analysis and independent replication are bounded by implemented run types. |
| §24–27 weight/spectral/Fourier/attention | PASSED | Parameter inventory, SVD, residue-specific Fourier analysis, head algebra with tested score and output reconstruction. |
| §28–30 latent features and dictionary learning | PASSED | Sparse autoencoder training, feature dictionary, effects, fit metrics and web visualisation hooks. |
| §31–33 causal metrics and selectivity | PASSED | Intervention effects, selectivity scores, calibration and statistical summaries. |
| §34–36 superposition studies | PASSED | Controlled sparse-feature experiments, interference metrics and toy superposition protocols. |
| §37–40 research studies and composition | PASSED | Cross-seed modular and relational studies, hypothesis tracking and composition analysis. |
| §41–45 local service and API | PASSED | FastAPI workstation, job lifecycle, archive, external model adapters and numerics. |
| §46–50 frontend workstation | PASSED | Browser UI for questions, runs, microscope, training and comparison. |
| Overall software correctness | PASSED | Full test suite, metrics, digests and acceptance checks. |
| Scientific discovery claims | PARTIAL | Infrastructure and protocols are complete; large-scale scientific results remain for the user to produce. |
