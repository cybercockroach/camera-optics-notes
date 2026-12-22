# Ep.05 | Every Single Point Passes MTF, Yet the Module Fails? Common DOF & AA Tolerance

[繁體中文版](ep05_common_dof_aa.md) · [Series Index](README.en.md)

![Ep.05 5-Point Common DOF & Active Alignment Tolerance](images/ep05_common_dof_aa.png)

## 1. The Counterintuitive Trap
One of the most baffling production-line failures happens during 5-point Through-Focus checks: Center and all four corners individually peak above `0.75` MTF (crushing the `0.50` pass spec), each boasting over `20 µm` of single-point depth of focus—yet the assembled module suffers **100% NG**. Even stranger, marginal units that fail when **locked at Center peak** suddenly pass if Active Alignment (AA) deliberately defocuses the center by a few microns. Assembly yield is never governed by peak height alone; it is governed by the **5-point Common DOF**.

## 2. Core Physics
Wavefront defocus $w_{020}$ maps to axial sensor displacement via $\Delta z = 8\lambda (F/\#)^2 w_{020}$ (`17.6 µm/λ` at $F/2.0$, $\lambda = 0.55\text{ µm}$). Let $[z_{i,\min}, z_{i,\max}]$ be the passing focus interval of field point $i$ (Center and 4 corners), $z_{i,\text{best}}$ its best-focus position, and $D_0 = z_{i,\max} - z_{i,\min}$ its single-point DOF width; the module's **Common DOF** is then the strict intersection across all five points:

$$\text{Common DOF} = \max\Big(0,\; \min_i z_{i,\max} - \max_i z_{i,\min}\Big) \approx \max\Big(0,\; D_0 - (\max_i z_{i,\text{best}} - \min_i z_{i,\text{best}})\Big)$$

1. **Field curvature and tilt subtract directly from DOF**: Regardless of how high individual MTF peaks climb, once the total focus spread ($\max z_{i,\text{best}} - \min z_{i,\text{best}}$) approaches or exceeds the single-point DOF $D_0$, the shared window collapses to zero.
2. **Lock AA to the intersection midpoint, not Center peak**: Production lines also need margin for gripper springback, UV-cure shrinkage, and thermal drift (often `~10 µm` total budget). When curvature plus tilt shifts the intersection, the optimal lock point (`AA Opt`) shifts with it—sometimes leaving the geometric Center best focus completely **outside** the Common DOF window.
3. **Faster apertures shrink DOF quadratically**: Because $\Delta z \propto (F/\#)^2$, single-point $D_0$ scales with the square of the f-number—going from $F/2.8$ to $F/1.4$ cuts focus latitude by **4×** (and halves it even from $F/2.0$ to $F/1.4$), making fast lenses far less forgiving of field curvature and tilt.

## 3. Synthetic RAW Verification
Keeping the exact same mild-curvature lens ($F/2.0$, `2.0 µm` RGGB, `0.25 cy/px`, `MTF ≥ 0.50` spec; single-point $D_0 = 20.75\text{ µm}$ theory / `~21.3 µm` RAW; corners bent by `-5.28 µm`), we only vary tilt on physically synthesized RGGB slanted-edge RAW sweeps:

- **Case A | Mild Field Curvature Only (0 Tilt)**: All four corners stack at `-5.28 µm` (`Spread = 5.28 µm`). **Common DOF = `15.47 µm`** (`16.08 µm` RAW) over `[-10.38, +5.10] µm`, leaving comfortable margin (`±7.74 µm`) around **`AA Opt = -2.64 µm`**—easily clearing a `10 µm` tolerance budget.
- **Case B | Same Lens + Moderate Residual Tilt**: Corners fan out from `UL = -11.62 µm` to `LR = +0.70 µm` (`Spread = 12.32 µm`). **Common DOF is cut nearly in half to `8.43 µm`** (`9.03 µm` RAW) over `[-9.50, -1.06] µm`, leaving a fragile `±4.22 µm` around `AA Opt = -5.28 µm`. Crucially, **Center best focus (`0.00 µm`) now sits outside the passing window**—locking at Center drops `UL` to `0.455` (`0.471` RAW), triggering an instant NG.
- **Case C | Same Lens + Severe Tilt**: Focus spans `UL = -16.90 µm` to `LR = +5.98 µm` (`Spread = 22.88 µm`, equivalent to just `~0.3°` tilt across a `4.2 mm` corner diagonal). Although every single point still peaks at `0.747` (`0.757–0.762` RAW), `UL` drops below `0.50` at `-6.34 µm` *before* `LR` even rises above `0.50` at `-4.22 µm`, leaving a **`-2.13 µm` overlap gap (`Common DOF = 0.00 µm`)**—unrecoverable by any axial Z-focus shift.

## 4. Review Anchors
- **One-Line Takeaway**: *Peak MTF measures optical design potential, while 5-point Common DOF dictates assembly yield—curvature and tilt subtract directly from it, and AA must lock the window midpoint rather than Center peak.*
- **Self-Check Quiz**: In Case B (where the 5-point Common DOF spans `[-9.50, -1.06] µm` and subsequent UV-cure shrinkage shifts focus by `-1.5 µm`), what happens if an AA station rigidly aligns to "peak Center MTF (`0.00 µm`)" instead of the Common DOF midpoint?

<details>
<summary>Show Answer</summary>

**The module fails on `UL` at alignment and sits on a knife-edge after cure; locking to the Common DOF midpoint `-5.28 µm` (`±4.22 µm` margin) keeps all five points safely passing.**

In Case B, Center peak focus (`0.00 µm`) already lies outside the `[-9.50, -1.06] µm` intersection (`UL` MTF is `0.455 < 0.50`). Even after a `-1.5 µm` UV-cure shift (landing at `-1.50 µm`), it sits barely `0.44 µm` inside the upper boundary with almost zero thermal or test buffer. Locking AA at the intersection midpoint `-5.28 µm` places post-cure focus at `-6.78 µm`, preserving over `2.7 µm` and `5.7 µm` of margin on both sides.

</details>
