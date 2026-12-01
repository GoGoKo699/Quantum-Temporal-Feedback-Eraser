# Verification

From the repository root on Python 3.10 or later, run:

```bash
python verification/check_receiver.py
python verification/check_timestamp_jitter.py
```

The script uses the standard library and checks port ratios and recovered coherence, the optimal weighted arrival-time baseline by exhaustive cyclic partitions, matching primal and dual chord examples, and finite sampling of the paired-quantile span bound. It prints one pass line for each check. These numerical exercises complement the analytical arguments in [the scientific account](../science/README.md). They do not simulate a physical optical device.

The timestamp check propagates the source waveforms through the two-mode effects and convolves each detector record with the specified jitter law. It exhausts cyclic partitions of the resulting weighted phases to verify the optimized direct, routed and two-port scores, including the tie at equal Fourier weights. A separate four-outcome measurement checks the all-POVM upper bound on a small instance.

For the governing assumptions and proof dependencies, start with [Model and resources](../science/model.md) and follow the theorem, receiver, robustness and overlapping-window links in [the scientific route](../science/README.md).
