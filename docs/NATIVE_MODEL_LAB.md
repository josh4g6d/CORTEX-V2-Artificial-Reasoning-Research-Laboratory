# Native Model Laboratory

## Architecture

The native model is a small pre-norm decoder-only transformer:

- Presets: Nano-Micro (64d, 2 layers, 4 heads, ~45k–140k params depending on exact config)
- Causal attention with explicit masking
- RMSNorm, GELU MLP
- Seeded initialization for reproducibility
- 38+ observable hook sites for intervention and attribution

## Key operations

```python
from cortex.native import make_model, generate, save_checkpoint, load_checkpoint

model = make_model("Nano-Micro", seed=42)
logits = model(input_ids)
logits, captures = model(input_ids, capture=True)
```

See the source in `cortex/native/` for the full implementation of generation, head algebra, attribution and weight experiments.
