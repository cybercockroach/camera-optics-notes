# Ep.09 | Why Do Overexposed Clouds Turn Pink? Asymmetric Channel Clipping, Bit Headroom & Highlight Reconstruction

[繁體中文版](ep09_pink_highlights_headroom.md) · [Series Index](README.en.md)

![Ep.09 Pink Highlights: Asymmetric Clipping, Bit Headroom & Highlight Reconstruction](images/ep09_pink_highlights_headroom.png)

## 1. The Counterintuitive Trap
You would expect an overexposed white cumulus cloud to clip cleanly to flat white. Instead, it frequently turns a loud **pink or magenta**—showing up even at normal exposure (`0 EV`: `RGB (254, 213, 254)`, `ΔE = 27.5`), and exploding to **`RGB (254, 156, 252)` (`ΔE = 64.2`)** when you pull highlights down by `-1.0 EV`. This is the exact bright-end mirror of Ep.07's black-level trap: **asymmetric channel clipping at the top rail**.

## 2. Core Physics
Pink highlights emerge from a three-step chain between the Bayer sensor and the ISP:

1. **Green clips first while R and B stay alive**: On a typical Bayer sensor (`RGB_sens = [0.46, 1.00, 0.56]`), `G` is roughly twice as sensitive as `R` and `B`. As cloud brightness passes `100%` (`3839 DN` above BL), `G` slams into the 12-bit rail (`4095 DN`), while `R` and `B` sit near half-scale with **`+0.84` to `+1.12 EV`** of unclipped detail still intact.
2. **AWB overshoot + negative CCM terms pull `G` downward (even full 3-channel clipping turns *most* magenta)**: After white balance, `G` freezes at `3839 DN`, while `B` climbs to **`6855 DN`** and `R` reaches **`8344 DN`**—breaking right past the 13-bit ceiling (`8191 DN`), so the ISP needs 14-bit (**`+2 bit` Bit Headroom**) to avoid early clipping. Even when all 3 channels slam into `4095 DN` (`[3839, 3839, 3839]`), AWB still stretches them apart into `[8344, 3839, 6855]`—so unprotected full clipping turns **most** magenta rather than white. A white-preserving CCM (diagonals `> 1`, off-diagonals `< 0`) then pushes `G` even **lower**, widening the gap.
3. **Hard Clip vs. Highlight Reconstruction**: Clamping every channel at the `G` ceiling of **`3839 DN`** (**Hard Clip**) removes the pink cast but throws away all luminance above `100%`, turning puffy clouds into a flat gray cutout. **Highlight Reconstruction** uses the still-unsaturated `R` / `B` channels inside the **`100%–217%`** window to **recover `+1.12 EV` of cloud volume**, while in **`> 217%`** (where all 3 channels are clipped and texture is gone) it still neutralizes pink back to clean pure white.

$$L_{\text{sat}, c} = \frac{1}{s_c} = g_c, \;\; \Delta \text{EV}_c = \text{log}_2(g_c)$$

Here $s_c$ is the raw sensitivity of channel $c$ (`R / G / B`) relative to green and $g_c = 1/s_c$ is its white-balance gain (`WB Gain`): the left side says a channel's saturation rail **equals its WB gain** ($g_B = 1.79 \rightarrow$ `179%`, $g_R = 2.17 \rightarrow$ `217%`); the right side converts that into recoverable highlight stops ($\Delta \text{EV}_B =$ `+0.84 EV`, $\Delta \text{EV}_R =$ `+1.12 EV`), and rounding $\max_c \Delta \text{EV}_c$ up (`+1.12 → +2 bit`) immediately gives the minimum internal ISP **Bit Headroom**.

## 3. Synthetic RAW Verification
Using the same 12-bit linear RGGB sensor model as Ep.07 (`BL = 256`, `WL = 4095`, `RGB_sens = [0.46, 1.00, 0.56]`, `WB = [2.174, 1.000, 1.786]`), we synthesize a sunlit cumulus cloud (**`222%`** peak, `10.8%` 1-channel clipped, `2.7%` 2-channel clipped, `0.5%` 3-channel clipped), a 6-step highlight strip (**`60% → 220%`**), and a 49-step neutral brightness ramp (**`0% → 240%`**), detecting single- or dual-channel saturation to compare three standard ISP highlight strategies:

- **Asymmetric Saturation Rails (`100%`)**: When total RAW `G` hits **`4083 DN`** (right at the `4095` rail), `B` sits at **`2401 DN`** and `R` at **`2024 DN`**. The channels clip sequentially at `G = 100% (0.00 EV)`, `B = 179% (+0.84 EV)`, and `R = 217% (+1.12 EV)`. Post-WB values diverge to `G = 3839 DN`, `B = 6855 DN`, and **`R = 8344 DN`** (exceeding the 13-bit max `8191 DN`), proving why **14-bit (`+2 bit` Bit Headroom)** is needed internally.
- **No Highlight Protection**: At **`160%`** (only `G` clipped), `0 EV` turns pink **`RGB (254, 229, 254)`** (`ΔE = 16.7`) and `-1.0 EV` jumps to **`RGB (244, 168, 240)`** (`ΔE = 47.4`). At **`220%`** (all 3 clipped), negative CCM terms pull `-1.0 EV` `G` all the way down to **`156`**, producing vivid magenta **`RGB (254, 156, 252)`** (`ΔE = 64.2`; `0 EV` reaches `ΔE = 27.5`).
- **Hard Clip vs. Highlight Reconstruction (`-1.0 EV`)**: **Hard Clip** flattens everything past `100%` (`3839 DN`) into **`RGB (187, 187, 187)`** (`ΔE = 23.8` luminance loss), erasing cloud shape. **Highlight Reconstruction** smoothly restores neutral **`RGB (231, 230, 231)`** at `160%` and rises cleanly to pure white **`RGB (254, 254, 254)`** at `220%`, saving the full `+1.12 EV` highlight roll-off.

## 4. Review Anchors
- **One-Line Takeaway**: *Green clips first while R/B live on, AWB lifts them into magenta, and negative CCM terms pull green down—pair ISP Bit Headroom with Highlight Reconstruction to recover pure white.*
- **Self-Check Quiz**: Under `WB = [2.17, 1.00, 1.79]`, if an ISP clamps post-WB values at `3839 DN` (`100%`) in 12-bit integer math **before** running **Highlight Reconstruction**, can it still recover the `+1.12 EV` cloud detail?

<details>
<summary>Show Answer</summary>

**No—that headroom is gone forever.**

Highlight Reconstruction works by borrowing unclipped brightness above `3839 DN` from `R` and `B`. If the pipeline truncates post-WB values to `3839 DN` before reconstruction without extra **Bit Headroom** (float or at least 14-bit / `+2` integer bits), the `+1.12 EV` cloud contour carried by `R` and `B` (`3839 → 8344 DN`) is permanently destroyed—leaving a flat gray plateau identical to **Hard Clip** (`RGB (187, 187, 187)` at `-1.0 EV`).

</details>
