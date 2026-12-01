# Scientific account

The conditional photon waveforms store an unknown qubit's phase in system–field correlations. A coherent detector can choose how that phase appears in its measurement outcomes. Restricting the detector to short windows changes which correction labels can serve all outcomes.

| Question | Reading |
| --- | --- |
| What access, error and resources are assumed? | [Model](model.md) |
| How many labels give exact recovery? | [Exact recovery](exact.md) |
| What is the optimal error below that threshold? | [Approximate recovery](approximate.md) |
| What optics implements the measurement? | [Receiver](receiver.md) |
| What happens with asymmetric loss, jitter and phase noise? | [Robustness](robustness.md) |
| Which timestamp errors erase the coherent gain? | [Matched detector timestamp jitter](timestamp-jitter.md) |
| What changes when temporal windows overlap? | [Overlapping windows](overlapping.md) |

The group of phase labels must work across all accessible windows. In the segmented model this is a common convex polygon problem. The polygon viewpoint yields a constructive optimum and identifies the overlap assumption needed for the exact counting law.
