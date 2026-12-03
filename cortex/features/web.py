"""Web visualisation helpers for feature instruments."""

def feature_summary(features):
    return {"count": len(features), "active": sum(1 for f in features if f.get("active"))}
