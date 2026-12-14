# Ep.03 | Same T/S Split, Different Cause: Astigmatism vs. Coma

[繁體中文版](ep03_coma_vs_astigmatism.md) · [Series Index](README.en.md)

![Ep.03 Same T/S Split, Different Cause: Astigmatism vs. Coma](images/ep03_coma_vs_astigmatism.png)

## 1. The Counterintuitive Trap
After seeing how astigmatism splits corner T and S curves in Ep.02, through-focus scans often show another puzzling pattern: T and S still sit far apart, yet **no matter where you move the focus motor, the weaker curve never catches up**. Telling a *horizontal* shift apart from a *vertical* gap separates astigmatism from coma in one glance.

## 2. Core Physics
Astigmatism ($W_{222}H^2\rho^2\cos^2\theta$) and coma ($W_{131}H\rho^3\cos\theta$) differ in pupil symmetry, producing two unmistakable curve and phase signatures:

1. **Even symmetry vs. odd asymmetry**: Because astigmatism scales with $\rho^2$, it acts like directional defocus—so T and S peak at **different focus planes with nearly equal peak heights**. Coma scales with $\rho^3\cos\theta$, smearing the spot into an asymmetric one-sided comet flare along the tangential axis. Refocusing never removes that tail, so T and S **peak at the exact same plane (`0.00λ`) with a persistent vertical MTF gap**.
2. **Phase distortion (PTF) alongside MTF loss**: That one-sided LSF tail breaks spatial symmetry. Taking the Fourier transform drops MTF magnitude *and* pushes the Phase Transfer Function (PTF) away from $0^\circ$, introducing frequency-dependent edge shifts.

## 3. Synthetic RAW Verification
Under matching optics (F/2.0, 2.0 µm RGGB, edge $H=1.0$, evaluated at `0.25 cy/px`), we synthesize pure astigmatism and pure coma RAW sweeps:

- **Pure Astigmatism ($W_{222}=0.80\lambda$)**: Edge S peaks at `0.00λ` (`0.7566`) and T peaks at `-0.80λ` (`0.7545`)—**matching peak heights** separated horizontally by `0.80λ`.
- **Pure Coma ($W_{131}=1.20\lambda$)**: Center (`0.7603`), Edge S (`0.6056`), and Edge T (`0.4321`) **all peak together at `0.00λ`**, leaving a `0.1735` vertical gap that defocus cannot close.
- **Skewed LSF & Shifted PTF (`0.00λ`)**: Measured Edge S stays symmetric (LSF skewness `+0.156`, PTF `+2.0°`), while Edge T exhibits a pronounced one-sided tail (skewness **`-0.850`**) and a PTF shift of **`-19.2°`** (`-0.335 rad`) at `0.25 cy/px`.

## 4. Review Anchors
- **One-Line Takeaway**: *Astigmatism shifts T and S horizontally onto two focus planes; coma drops T vertically below S on the same plane—with a skewed LSF tail and nonzero PTF.*
- **Self-Check Quiz**: Suppose two lenses post nearly identical corner `|FFT|` MTF values at `0.25 cy/px`, yet one makes crisp corner text look strangely "smeared or lopsided." Which two metrics beyond MTF magnitude should you inspect?

<details>
<summary>Show Answer</summary>

Inspect **LSF asymmetry (skewness)** and **PTF (Phase Transfer Function)**.

Taking `|FFT|` magnitude discards all odd-symmetry phase information. Asymmetric aberrations like coma ($W_{131}$) or element decenter distort edges into one-sided tails, which show up immediately in LSF skewness and a frequency-dependent PTF departure from $0^\circ$ even when MTF curves look deceptively similar.

</details>
