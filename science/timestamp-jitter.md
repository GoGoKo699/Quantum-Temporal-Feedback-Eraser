# Matched detector timestamp jitter

A coherent receiver can recover more of an unknown qubit's phase than a detector that records arrival times. For the two-bin source, the gain depends on how much information survives in each parity class of the detector's timestamp error. Equal surviving weights make the best coherent and noninterfering receivers tie, even with perfect optical interference.

## Detector and feedback resources

Use the [two-bin source](receiver.md#a-discrete-two-port-implementation) with an even number of blocks $`K\ge2`$, uniformly weighted. Let $`\delta=\pi/K`$ and $`\eta=\delta/2`$. The nominal early and late timestamps in block $`b`$ are slots $`2b`$ and $`2b+1`$, respectively. In those two modes the photon waveforms are

```math
\begin{aligned}
u&=\frac{|E\rangle+|L\rangle}{\sqrt2},
\\[3pt]
v_b&=e^{2ib\delta}v,\qquad
v=\frac{e^{-i\eta}|E\rangle+e^{i\eta}|L\rangle}{\sqrt2}.
\end{aligned}
```

The detector adds an independent integer error $`J`$ to its nominal timestamp and reports the resulting slot modulo $`2K`$. Assume the jitter law is symmetric on this cyclic grid. We use the same law, the same balanced transmission $`q\in(0,1]`$ and the same $`K`$ correction phases for the following receivers.

| Receiver | Local records on a click |
| --- | --- |
| Direct timing | The jittered timestamp of either nominal slot $`2b`$ or $`2b+1`$. |
| Routed timing | The same synchronized switch and delay align both bins at slot $`2b+1`$. An incoherent detector reads the reliable early/late route and the jittered timestamp. |
| Coherent receiver | An analyzer measures the aligned two-mode span at slot $`2b+1`$ and records its outcome and the jittered timestamp. It uses the same POVM in each block and every outcome shares the same nominal timestamp. |

The switch supplies the delay without a copy of the pre-jitter block index to the decoder. The decoder at the helper can use the records in the table and sends one of the $`K`$ labels at the common delivery time. In particular, the qubit holder receives neither a timestamp nor a separate port or route bit. The jitter acts on the electronics after optical alignment. Optical mode mismatch is a separate effect. We retain the [no-click fallback](robustness.md#exact-corrected-coherence). Its aggregate off-diagonal weight is zero because the loss is block independent and $`\sum_b e^{2ib\delta}=0`$.

For a click coherence score $`C`$, the corrected deterministic channel has half-diamond error and Choi entanglement infidelity both equal to $`(1-qC)/2`$. This follows from the [Schur-channel reduction](model.md#reduction-to-complex-overlaps). The decoder optimizes a common phase alphabet. A global rotation of this alphabet sets the phase of the aggregate coherence to zero.

## Optimal scores

Only two Fourier weights of the timestamp law enter the answer:

```math
\begin{aligned}
c_s&=\mathbb E\!\left[e^{-i\delta J}\mathbf{1}_{\{J\bmod 2=s\}}\right],
\\
S&=|c_0|+|c_1|,\qquad D=|c_0|-|c_1|,
\\
B&=\sqrt{S^2\cos^2\eta+D^2\sin^2\eta}.
\end{aligned}
```

Symmetry makes $`c_0,c_1`$ real. The optimal per-click scores are

| Receiver | Optimal score |
| --- | --- |
| Direct timing | $`\lvert c_0+c_1\rvert\cos\eta`$ |
| Routed timing | $`S\cos\eta`$ |
| Any block-independent coherent POVM, with perfect overlap | $`B`$ |
| The fixed two-port analyzer, with calibrated overlap $`\gamma\in[0,1]`$ and its label decoder optimized | $`\max\{\cos\eta,\gamma\}\,B`$ |

For an arbitrary block-independent POVM with imperfect overlap, $`B`$ remains an upper bound. Consequently when $`|c_0|=|c_1|`$, routed timing reaches the upper bound for the entire class, for any overlap. The fixed two-port receiver beats routed timing exactly when $`\gamma B>S\cos\eta`$. This criterion also covers the case $`B=S=0`$, in which neither receiver has residual coherence.

### Circular quantization

A detector record has an unnormalized complex off-diagonal weight $`z`$. For an alphabet of correction phases $`w_j`$ on the unit circle, assign that record to a label maximizing $`\Re(\overline w_jz)`$. Thus the optimal score for a group of records assigned one label is the magnitude of their summed weights. This remains valid for randomized encoders since the score is linear in the assignment.

We will use the [weighted timing optimum](robustness.md#optimal-direct-timing-with-the-same-arm-losses): for $`2K`$ equally spaced phases with alternating nonnegative weights $`a/K,b/K`$ per point, $`K`$ labels give score

```math
Q(a,b)=\sqrt{(a+b)^2\cos^2\eta+(a-b)^2\sin^2\eta}.
```

The same proof applies to any rotated grid and allows zero weights by continuity. Consecutive pairs attain the optimum. Pairing each even slot with the next odd slot gives an equally spaced alphabet, invariant under rotation by $`\pi`$ for even $`K`$.

### Timing with and without routing

Write $`j`$ for the reported timestamp. For the direct detector, a photon sent at slot $`x`$ contributes phase $`e^{i(x\delta-\eta)}`$ and each slot has weight $`1/(2K)`$. Summing over the jitter produces the weight $`(c_0+c_1)e^{i(j\delta-\eta)}/(2K)`$ for record $`j`$. This uniform grid yields the direct formula by taking equal weights in $`Q`$.

For the routed detector, write $`r=0,1`$ for its early or late route. The nominal aligned slot $`2b+1`$ is always odd, so $`s=(j-1)\bmod 2`$ is known from the report. The record $`(j,r)`$ contributes

```math
\frac{c_s}{2K}\exp\!\left(i\left[(j-1)\delta+(2r-1)\eta\right]\right).
```

Indeed, the possible true blocks are indexed by the possible errors $`J`$ of parity $`s`$, and their phase factors sum to $`c_s`$. The two routes generate the same phase grid offset by one grid step because $`2\eta=\delta`$. Each grid point receives one contribution from each parity after splitting by route. A negative $`c_s`$ rotates its weights by $`\pi`$, which preserves the grid and parity since $`K`$ is even. The geometric objective therefore has a uniform weight $`S/(2K)`$ at each point. Applying $`Q`$ gives the routed formula.

### Coherent mode measurement

For a fixed POVM $`\{E_m\}`$ on the aligned temporal modes, let $`a_m`$ be its overlap coefficient after removal of the block phase factor. At perfect overlap $`a_m=\langle u,E_m v\rangle`$. The outcome in block $`b`$ contributes $`e^{2ib\delta}a_m/K`$, and the local record $`(j,m)`$ after jitter contributes

```math
\frac{a_m c_s}{K}\,e^{i(j-1)\delta},
\qquad s=(j-1)\bmod 2.
```

For each outcome $`m`$ these weights form the alternating grid in $`Q`$, rotated by $`\arg a_m`$. Changing the sign of one $`c_s`$ preserves that parity's lattice. Even granting separate optimization of the alphabet for each outcome, its contribution is at most $`|a_m|B`$. Summing gives a bound of $`B`$, using $`\sum_m|a_m|\le1`$ by positivity and Cauchy–Schwarz. The same inequality holds with imperfect overlap by treating the unobserved mode as an extra register and applying the same estimate to the effect acting trivially on that register. An arbitrary local outcome space causes no extra difficulty. For each outcome, the encoder chooses a label at each of the finitely many possible timestamps. Grouping outcomes with the same table of choices reduces the problem to a finite POVM.

In the fixed two-port analyzer the difference of the two effects has only off-diagonal entries, which are reduced in magnitude by $`\gamma`$ through mode mismatch or phase fluctuations. The two overlap coefficients are

```math
a_+=\frac{\cos\eta+\gamma}{2},\qquad
a_-=\frac{\cos\eta-\gamma}{2}.
```

The choice of analyzer phase makes the coefficients real. Each coefficient produces the same optimal alphabet, up to rotation by $`\pi`$ when negative. The rotation permutes the $`K`$ equally spaced labels, so both ports achieve their individual score bounds with one shared alphabet. Summing gives $`(|a_+|+|a_-|)B=\max\{\cos\eta,\gamma\}B`$. At perfect overlap it attains $`B`$ and saturates the all-POVM bound.

## Nearest-slot jitter and the equality point

Let $`J=0`$ with probability $`1-p`$ and $`J=\pm1`$ with probability $`p/2`$ each. Then $`c_0=1-p`$ and $`c_1=p\cos\delta`$ are nonnegative. Both noninterfering receivers attain $`S\cos\eta`$. Their score equals the entire coherent class's optimum at

```math
p_*=\frac{1}{1+\cos(\pi/K)}.
```

At $`K=4`$, this occurs at $`p_*=2-\sqrt2`$ and the common score is approximately $`0.76537`$. At $`p=0.2`$ and perfect overlap, the coherent and routed scores are approximately $`0.90554`$ and $`0.86976`$, respectively. These are click scores. The deterministic half-diamond errors differ by half the score difference times the common transmission $`q`$.

At perfect overlap the score difference is

```math
B-S\cos\eta=\frac{D^2\sin^2\eta}{B+S\cos\eta}
```

when the denominator is positive. At fixed $`p\ne1/2`$ and large even $`K`$ it is $`(1-2p)^2\pi^2/(8K^2)+O(K^{-4})`$. At $`p=1/2`$ it instead equals $`\pi^6/(128K^6)+O(K^{-8})`$. Here the probability of an even or odd shift is the same, while their Fourier weights still differ by $`(1-\cos\delta)/2`$. Exactly equal Fourier weights, rather than equal parity probabilities, give the tie.

Away from the tie, the all-POVM optimum with imperfect overlap lies between $`\max\{\gamma B,S\cos\eta\}`$ and $`B`$. The bounds require that the optical analyzer use one block-independent measurement with no earlier unjittered block readout. A different detector that exposes such a block index, changes the outcome-dependent detector timing, or uses a nonperiodic timing alphabet has a different information budget.
