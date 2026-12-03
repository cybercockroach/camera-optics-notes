# Ep.01 | Why Can Measured MTF Exceed Theoretical MTF?

[繁體中文版](ep01_sfr_vs_theory.md) · [Series Index](README.en.md)

![Ep.01 SFR vs Theoretical MTF](images/ep01_sfr_vs_theory.png)

## 1. The Counterintuitive Trap
Even with zero sharpening, noisy RAW images often yield slanted-edge SFR curves sitting noticeably above the optical ground truth. Sensor noise obviously cannot make a lens sharper—the illusion comes from two mathematical steps inside the SFR pipeline.

## 2. Core Physics
The slanted-edge method runs as `Oversampled ESF → Derivative (LSF) → |FFT| → MTF`. Two subtle effects combine to inflate high frequencies:

1. **Differentiation amplifies high-frequency noise**: Taking a spatial derivative equals multiplying by $2\pi f$ in frequency space—noise grows linearly with frequency.
2. **`|FFT|` rectifies noise one-way**: Zero-mean random fluctuations turn strictly positive when taking the magnitude, so noise never averages out and instead lifts the entire high-frequency tail.

This creates a classic bias–variance trade-off across ESF fitting methods: **Standard Binning** passes raw noise straight into high frequencies; **LOESS** smooths out spikes at the cost of blunting the true edge and under-reporting MTF50; **Monotone Spline** enforces the physical prior that an ideal step edge is monotonic before differentiation, suppressing oscillatory noise without blurring the real slope.

## 3. Synthetic RAW Verification
Using a physically synthesized slanted-edge RAW image (F/1.6 Seidel optics, 2.0 µm RGGB, low-noise baseline), we run SFR analysis on an `80×120` G-channel ROI and compare it against a high-noise counterpart (`+3500 DN` Gaussian). The theoretical system benchmark is `MTF50 = 0.1940`, `@0.25 cy/px = 0.3295`, and `@0.45 cy/px = 0.0040`:

- **Low Noise**: Standard Binning (`MTF50 = 0.1992`) and Monotone Spline (`0.2006`) track theory closely, while LOESS dips slightly to `0.1882` due to over-smoothing.
- **High Noise**: Standard Binning spikes wildly to `0.5165` at `0.25 cy/px` and stays inflated at `0.1532` at `0.45 cy/px` (versus `0.0040` theory). Monotone Spline (`MTF50 = 0.2165`, `@0.45 = 0.0408`) eliminates the spurious high-frequency peaks while preserving a clean decay.

## 4. Review Anchors
- **One-Line Takeaway**: *Differentiation multiplies noise by $2\pi f$ and `|FFT|` rectifies it upward—enforce monotonicity on the ESF before differentiating.*
- **Self-Check Quiz**: When a measured SFR curve lifts above theory near Nyquist, what should you suspect first and why?

<details>
<summary>Show Answer</summary>

Suspect **noise inflation from low SNR or too small an ROI**, not better optics. Spatial differentiation boosts high-frequency noise by $2\pi f$, and taking `|FFT|` converts zero-mean noise into a strictly positive bias floor.

</details>
