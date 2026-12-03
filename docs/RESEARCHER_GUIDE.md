# Researcher Guide

## Choosing comparison groups

- Same seed, different supervision (answer-only vs explicit-step)
- Different seeds, same protocol
- Before vs after training checkpoints
- Counterfactual edits vs original forward pass

## Interpreting unexpected results

Always check:
1. Random seed and initialization fingerprint
2. Exact prompt tokenization
3. Whether the run used capture / intervention
4. Train/test separation in the dataset

Use the evidence book and hypothesis tracking tools in `cortex/research/`.
