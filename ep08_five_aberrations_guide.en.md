# Ep.08 | Spot All Five Aberrations in One Chart: Through-Focus MTF Fingerprints & Nonlinear Coupling

[繁體中文版](ep08_five_aberrations_guide.md) · [Series Index](README.en.md)

![Ep.08 Five Aberrations Through-Focus MTF Field Guide & Nonlinear Coupling](images/ep08_five_aberrations_guide.png)

## 1. The Counterintuitive Trap
Intuition says stacking two blurry aberrations—one scoring `MTF = 0.19` and another scoring `0.06` at `0.00λ`—should wash out the image to `0.19 × 0.06 ≈ 0.01`. Yet real wave optics flips that upside down: combining **positive spherical aberration (`0.186`)** with **opposite field curvature (`0.059`)** drives MTF at `w020 = 0.00λ` right back up to **`0.593`**—more than **50× higher** than naive multiplication predicts. That single insight completes your Through-Focus MTF field guide.

## 2. Core Physics
Each of the five classic Seidel wavefront aberrations stamps an unmistakable geometric fingerprint onto a Through-Focus MTF plot:

1. **Pure Defocus Baseline (Ideal Lens, $w_{020}$ Sweep Only)**: Symmetric bell curve, `T = S` stacked identically, highest peak.
2. **Spherical ($W_{040}\rho^4$)**: `T = S` stays merged, but best focus shifts, **peak MTF drops**, and an **asymmetric tail** stretches across one side.
3. **Field Curvature ($W_{220}H^2\rho^2$)**: `T = S` stays merged in a **rigid horizontal shift** with symmetric tails and zero peak loss.
4. **Astigmatism ($W_{222}H^2\rho^2\cos^2\theta$)**: **Horizontal T/S split** (different best-focus planes), while both peaks stay tall.
5. **Coma ($W_{131}H\rho^3\cos\theta$)**: **Vertical T/S split at the same focus plane** (`S > T`), paired with skewed LSF and nonzero PTF.

When multiple aberrations coexist, **you can never multiply individual MTFs together**. What adds linearly is **wavefront phase $W_{\text{total}}$**, which then passes through a nonlinear complex exponential and Fourier magnitude squared:

$$W_{\text{total}} = \sum_k W_k, \;\; \text{PSF} = |\text{FFT}(P \cdot e^{i 2\pi W_{\text{total}}})|^2$$

When two wavefront shapes oppose each other (such as $+\rho^4$ vs. $-\rho^2$), their RMS OPD partially cancels—and MTF jumps back to life.

## 3. Synthetic RAW Verification
Under identical optics ($F/2.0$, `2.0 µm` RGGB, `0.25 cy/px`), we synthesize Through-Focus slanted-edge RGGB RAW sweeps across all five single aberrations plus the coupled pair (max `|MTF_RAW - MTF_Theory|` error across all 6 panels: **`0.0228`**):

- **Single-Aberration Fingerprints (Baseline Defocus Peak `0.747 @ 0.00λ`, RAW `0.761`)**: **Spherical `W040 = +1.20λ`** shifts to `-1.25λ` and drops to **`0.595`** (`0.186` at `0.00λ`); **Field Curvature `W220H² = +0.80λ`** shifts rigidly to `-0.80λ` keeping **`0.747`**; **Astigmatism `W222H² = +0.80λ`** splits horizontally (`T @ -0.80λ`, `S @ 0.00λ`, both **`0.742`**); **Coma `W131 = +1.40λ`** splits vertically at `0.00λ` (**`S = 0.637` > `T = 0.507`**, RAW `0.656` vs. `0.526`).
- **Nonlinear Wavefront Coupling (Panel F: `W040 = +1.20λ` + Opposite `W220H² = -1.20λ`)**: At `w020 = 0.00λ`, Spherical alone scores **`0.186`**, opposite Field Curvature alone scores **`0.059`**, and naive `MTF_A × MTF_B` collapses to **`0.011`**. Yet adding the actual wavefronts ($1.20\rho^4 - 1.20\rho^2$) cancels pupil curvature and restores MTF to **`0.593`** (RAW **`0.608`**)—the exact wave-optics trick behind best-focus balancing in fast lens design.

## 4. Review Anchors
- **One-Line Takeaway**: *Rigid shift is field curvature, asymmetric drop is spherical, horizontal split is astigmatism, and vertical split is coma—aberrations add in wavefront phase, never by multiplying MTFs.*
- **Self-Check Quiz**: If a lens has strong positive spherical aberration (`MTF = 0.186` at paraxial focus `w020 = 0`), and you introduce a negative defocus/field-curvature term that scores only `0.059` on its own, must image quality at `w020 = 0` get even worse?

<details>
<summary>Show Answer</summary>

**Not at all—it can improve dramatically (jumping from `0.186` to `0.593` in this example).**

PSF and MTF depend on the **summed wavefront $W_{\text{total}}$**, not the product of individual MTF curves. Positive spherical error bends upward as $+\rho^4$, while negative defocus/curvature bends downward as $-\rho^2$, flattening most of the pupil and slashing RMS OPD. Lens designers exploit this exact nonlinear phase cancellation every time they pick a balanced best focus.

</details>
