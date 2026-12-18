# BEAT

**Band-power Experts with Attention and Time** estimates perceived fatigue on the Borg 6–20 scale during repeated shoulder internal rotation. This inference example uses one frozen model, six channels of surface EMG features and elapsed time.

## Run the six examples

From the repository directory, run the following commands in a Python environment.

```bash
python -m pip install numpy==1.26.4 onnxruntime==1.20.1
python predict.py
```

Tested with Python 3.12 on CPU. After installation the example runs offline. The six cases in `examples.json` come from synthetic signals. Each `expected` value is a reference model prediction used to check inference within 0.00002 Borg units. The examples contain no participant data. They do not measure prediction accuracy.

## Test another window

Run `python predict.py windows.json` with a JSON array following the examples. Each object needs two fields. Omit `expected` for new inputs.

- `seconds` is the time from task onset to the end of the ten-second window, at least 10 seconds.
- `ratios` has shape `[10, 6, 4]`. Supply ten consecutive one-second frames in chronological order. Within each frame, use anterior deltoid, infraspinatus, latissimus dorsi, pectoralis major, posterior deltoid and upper trapezius, in that order.

For each channel, the four entries are the band RMS values divided by their sum, in order of 0.5–4, 4–20, 20–60 and 60–100 Hz. Use four zeros for a zero sum. Input features are computed from a 1 kHz signal using causal second-order Butterworth band-pass filters initialised at the start of each ten-second window. The model applies its own standardisation and returns one continuous estimate.

## Scope

`beat.onnx` holds a single frozen checkpoint from the same-participant evaluation. This example demonstrates inference only. It does not reproduce the full cross-validation results. The study used [WSD4FEDSRM](https://doi.org/10.5281/zenodo.8415066).

[MIT License](LICENSE)
