# Ep.02 | Reading Through-Focus MTF: Field Curvature & Astigmatism

[繁體中文版](ep02_through_focus_mtf.md) · [Series Index](README.en.md)

![Ep.02 Through-Focus MTF: Field Curvature & Astigmatism](images/ep02_through_focus_mtf.png)

## 1. The Counterintuitive Trap
When testing a lens, a sharp center doesn't guarantee sharp corners—and worse, you may see horizontal lines crisp while vertical lines smear out at the exact same corner. That isn't a tilted sensor; it's the signature of **field curvature** and **astigmatism** on a through-focus MTF scan.

## 2. Core Physics
Sweeping defocus $w_{020}$ exposes two $H^2$-dependent off-axis Seidel terms—field curvature $W_{220}H^2\rho^2$ and astigmatism $W_{222}H^2\rho^2\cos^2\theta$. You can diagnose both in seconds from two curve shapes:

1. **Corner peaks shift away from center → Field Curvature**: The focal surface bends into a curved bowl instead of a flat plane, so center and corners peak at different focus positions.
2. **Corner Tangential (T) and Sagittal (S) split into two peaks at different focus planes → Astigmatism**: Orthogonal ray fans see different optical path errors (unlike coma, which separates T/S height at the same focus plane). The PSF collapses into a horizontal streak at S-focus, a vertical streak at T-focus, and a symmetric Circle of Least Confusion only at the medial focus in between.

## 3. Synthetic RAW Verification
We synthesize slanted-edge RAWs (F/2.0, 2.0 µm RGGB, $W_{220}=0.40\lambda$, $W_{222}=0.80\lambda$) and run vertical (T) and horizontal (S) SFR at `0.25 cy/px`:

- **Locked on center best focus (`0.00λ`)**: Center MTF hits `0.7615` and corner S stays at `0.6319`, yet corner T collapses to `0.0652`—virtually wiped out.
- **Sweeping to the corner peaks**: S peaks at `-0.40λ` (`0.7578`), while T peaks way over at `-1.20λ` (`0.7553`). That `0.80λ` split directly mirrors $W_{222}$, with S and T crossing symmetrically at the `-0.80λ` medial plane (`0.6365 / 0.6403`).
- **Why factories defocus slightly**: Shifting focus to `-0.60λ` sacrifices a bit of peak center contrast (`0.5068`) so corner S (`0.7248`) and corner T (`0.5045`) all stay above `0.50` across the frame.

## 4. Review Anchors
- **One-Line Takeaway**: *Peak shift means field curvature; T–S peak split means astigmatism—production focus trades peak center sharpness for the compromise plane.*
- **Self-Check Quiz**: If edge T and S curves overlap tightly into a single peak, yet that peak sits far from the center curve's peak, which aberration dominates?

<details>
<summary>Show Answer</summary>

**Field curvature** dominates. Overlapping T and S curves mean **astigmatism is minimal**, while the shared focal plane is simply curved away from the center plane.

</details>
