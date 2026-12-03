"""Catalog of supported external model adapters."""

CATALOG = {
    "pythia-70m": {
        "family": "pythia",
        "params": "70M",
        "revisions": ["step0", "step1", "main"],
    },
    "smollm2-135m": {
        "family": "smollm2",
        "params": "135M",
        "revisions": ["main"],
    },
}

def capabilities(model_id):
    return CATALOG.get(model_id, {})
