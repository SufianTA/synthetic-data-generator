# Correlated test data

Generate two reproducible Gaussian test signals with a specified population correlation.

Use the same integer seed while varying rho to isolate the effect of correlation. The second signal combines a shared draw and an independent draw. Short samples can look quite different from the population. Rows are [x, y]. The 100,000 row cap bounds the size of the JSON output.

## Try it

Run these commands in a checkout with Python 3.10 or newer. The calculation has no third-party dependencies.

```sh
python paired_noise.py example.json
python -m unittest -v
```

The input in [example.json](example.json) gives this result.

```json
[
  [
    -1.7957207107381599,
    1.2867981427187845
  ],
  [
    0.8016517906435565,
    -0.7632263560681307
  ],
  [
    0.15769869249343682,
    -1.0578816636991977
  ],
  [
    -0.25532886129155025,
    -0.041838592242477546
  ]
]
```

## Reuse

Run `python -m pip install .` in a virtual environment to install `paired-noise`. Pass a JSON file or pipe one object to standard input. Invalid input exits with code 2. The same keys are keyword arguments to `paired_noise.generate`.

```sh
docker run --rm -i ghcr.io/sufianta/paired-noise:0.1.0 - < example.json
```

The earlier [synthetic_data.py](synthetic_data.py) example is separate and may need additional libraries.
