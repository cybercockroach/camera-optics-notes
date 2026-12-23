# Ep.06 | Light Itself Is Noisy: Read, Shot & PRNU on a PTC Curve

[繁體中文版](ep06_ptc_noise_regimes.md) · [Series Index](README.en.md)

![Ep.06 Photon Transfer Curve: Read, Shot & PRNU Noise Regimes](images/ep06_ptc_noise_regimes.png)

## 1. The Counterintuitive Trap
It is tempting to assume image noise simply comes from "bad electronics"—that if readout circuits were noiseless, bright images would be perfectly clean. Yet when you boost exposure on a flat white target by 100×, the pixel standard deviation $\sigma$ does not shrink toward zero; it climbs from `2 DN` past `230 DN`. Even stranger, averaging 16 bright frames barely moves the single-frame spatial noise floor. One classic chart reveals all three culprits at once: the **Photon Transfer Curve (PTC)**.

## 2. Core Physics
In a linear sensor, total noise variance is the sum of three statistically independent sources. Writing the variance first in electrons ($e^-$) and scaling by $g^2$ via conversion gain $g$ ($\text{DN}/e^-$, inverse $K = 1/g$ in $e^-/\text{DN}$) with $S_{\text{DN}} = g\,S_e$ converts the entire equation into **$\text{DN}^2$** ($p$ is dimensionless PRNU):

$$\sigma_{\text{DN}}^2 = g^2\big(\sigma_{\text{read},e}^2 + S_e + (p\,S_e)^2\big) = \sigma_{\text{read,DN}}^2 + g\,S_{\text{DN}} + (p\,S_{\text{DN}})^2$$

Every term on the right has units of **$\text{DN}^2$** (the middle term splits $g^2 S_e = g\,(g S_e) = g\,S_{\text{DN}}$, leaving one factor of $g$ in front). On a log-log plot, the curve breaks cleanly into three distinct slopes:

1. **Read-Noise Regime (Slope $= 0$)**: In deep shadows, photon counts are tiny, so noise flattens at the circuit floor $\sigma_{\text{read,DN}}$.
2. **Photon Shot-Noise Regime (Slope $= 0.5$)**: Photon arrival obeys Poisson statistics ($\sigma_e = \sqrt{S_e}$)—light itself carries quantum uncertainty. Because $\sigma^2 = g\,S_{\text{DN}}$, **you can extract exact system gain $g$ directly from the curve**, while SNR climbs at `+10 dB` per decade of exposure.
3. **PRNU Fixed-Pattern Regime (Slope $= 1.0$)**: Slight pixel-to-pixel sensitivity differences scale linearly with signal ($\sigma = p\,S_{\text{DN}}$), capping single-frame total SNR at $1/p$. **Subtracting two consecutive flat frames and dividing by $\sqrt{2}$** (2-frame temporal noise) cancels static PRNU completely and exposes the underlying temporal shot limit.

## 3. Synthetic RAW Verification
Synthesizing 24 exposure pairs of 14-bit linear RGGB flat frames (including saturation rollover; `BL = 512`, `WL = 16383`, usable swing `15871 DN`, `FWC = 32000 e-`), we measure the G channel and fit the 3-term variance model:

- **Parameter Recovery (Ground Truth vs. 1-Frame PTC Fit)**: Read noise **`4.00 e-` → `4.03 e-`** (`0.85%` error), conversion gain $g$ **`0.496 DN/e-` → `0.4975 DN/e-`** ($K = 2.01\,e^-/\text{DN}$, `0.30%` error), and PRNU **`1.50%` → `1.498%`** (`0.14%` error); max relative residual vs. theory is **`1.32%`**.
- **Regime Crossovers**: `Read = Shot` occurs at **`7.9 DN` (`16 e-`)**; `Shot = PRNU` occurs at **`2204 DN` (`4444 e-`)**.
- **SNR Ceiling & `+8.6 dB` Penalty**: Single-frame Total SNR saturates at the PRNU ceiling of **`36.5 dB`** (`35.9 dB` measured at 92% FWC). Two-frame subtraction knocks residual PRNU down to **`0.028%`**, unlocking the temporal full-well shot limit of **`45.1 dB`** (`44.7 dB` measured)—a **`1.5%` PRNU costs `8.6 dB`** of highlight SNR.
- **Saturation Rollover**: As incident exposure pushes past Full Well (`99%` → `104%` FWC exposure, clamping output at `15871 DN`), pixel clipping collapses noise sharply from **`235.1 DN` to `196.2 DN` and down to `10.1 DN`**, marking Full Well unambiguously (and reminding us to exclude clipped points when fitting).

## 4. Review Anchors
- **One-Line Takeaway**: *Slope 0 reads circuit noise, slope 0.5 measures system gain from shot noise, and slope 1.0 exposes the PRNU ceiling—frame differencing cancels fixed patterns, while saturation drops the curve off a cliff.*
- **Self-Check Quiz**: If you capture and average 16 consecutive frames of this sensor at 92% Full Well (without flat-field / PRNU calibration), will total SNR jump by `+12 dB` from `35.9 dB` to `47.9 dB`?

<details>
<summary>Show Answer</summary>

**No—it climbs only slightly to ~`36.4 dB`, still pinned beneath the `36.5 dB` PRNU ceiling.**

Averaging 16 frames reduces random **temporal noise** (Read + Shot) by $1/\sqrt{16} = 1/4$ (cutting the `85.5 DN` temporal component by `+12 dB`), but static **PRNU spatial noise** (~`219.0 DN`) is identical in every frame and refuses to average away. Breaking past the `36.5 dB` wall requires **flat-field gain calibration (FFC)** or tighter silicon uniformity.

</details>
