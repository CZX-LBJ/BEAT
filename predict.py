"""Run BEAT on six synthetic examples or a JSON array of input windows."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
import onnxruntime as ort

ROOT = Path(__file__).resolve().parent


def predict(session, ratios, seconds):
    """Estimate one window from ten frames of six-channel band ratios."""
    x = np.asarray(ratios, dtype=np.float32)
    t = np.asarray([[seconds]], dtype=np.float32)
    if x.shape != (10, 6, 4) or not np.isfinite(x).all() or (x < 0).any():
        raise ValueError("Expected finite, nonnegative ratios shaped (10, 6, 4).")
    sums = x.sum(axis=-1)
    if not np.all((sums == 0) | (np.abs(sums - 1) < 1e-5)):
        raise ValueError("Each four-band vector must sum to one or be all zeros.")
    if t.shape != (1, 1) or not np.isfinite(t).all() or t.item() < 10:
        raise ValueError("Window end must be at least 10 seconds after task onset.")
    return session.run(["borg"], {"ratios": x, "seconds": t})[0].item()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="?", default=ROOT / "examples.json")
    args = parser.parse_args()
    cases = json.loads(args.file.read_text(encoding="utf-8"))
    if not isinstance(cases, list) or not cases:
        parser.error("Supply a non-empty JSON array.")
    session = ort.InferenceSession(str(ROOT / "beat.onnx"), providers=["CPUExecutionProvider"])
    for i, case in enumerate(cases, 1):
        result = predict(session, case["ratios"], case["seconds"])
        if "expected" in case and not math.isclose(result, case["expected"], rel_tol=0, abs_tol=2e-5):
            raise ValueError(f"Case {i} failed the reference check.")
        print(f"Case {i}: {result:.5f} Borg units")


if __name__ == "__main__":
    main()
