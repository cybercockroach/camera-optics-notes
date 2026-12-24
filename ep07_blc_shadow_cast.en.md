# Ep.07 | Off by 10 DN in Black Level (BLC): What Breaks Downstream?

[繁體中文版](ep07_blc_shadow_cast.md) · [Series Index](README.en.md)

![Ep.07 Black Level Correction Error: Magenta Fog vs. Green Shadow Crush](images/ep07_blc_shadow_cast.png)

## 1. The Counterintuitive Trap
On a 12-bit RAW sensor (`BL = 256`, `WL = 4095`, usable swing `3839 DN`), under-subtracting the black level by just **`10 DN`** (setting `BL = 246` in `RAW − BL`)—a tiny **`0.26%`** of full scale—barely touches bright patches (`ΔE = 0.31` at `3250 DN`). Yet deep shadows suddenly lift into an unmistakable **magenta/purple fog**. Flip the mistake to `+10 DN` over-subtraction (`BL = 266`), and shadows **crush to dead black with a sickly green cast**. How can a `0.26%` offset get blown up nearly **30×** at the bottom of the tone curve?

## 2. Core Physics
Because Black Level Correction (BLC) sits at the very front of the ISP pipeline, any residual offset $\Delta \text{BL}$ passes straight through a **3-stage amplification chain**:

1. **Asymmetric AWB Gains**: Raw `R` and `B` sensitivities are typically half that of `G`, so AWB multiplies `R` and `B` by ~`2×` while `G` stays near `1.0×`. An identical `+10 DN` offset immediately turns into **`R, B >> G`**.
2. **CCM Negative Off-Diagonals**: A white-preserving color matrix has diagonal entries $> 1$ and off-diagonal entries $< 0$. Given `R, B > G`, the positive diagonals push `R` and `B` higher while the negative off-diagonals push `G` even lower.
3. **Steep sRGB Gamma Toe**: Near black, sRGB applies a **`12.92×`** linear slope, turning sub-1% linear residuals into immediately visible shadow haze.

That gives ISP engineers a one-second mirror diagnostic: **BLC too low = lifted magenta fog (`R, B >> G`); BLC too high = crushed green shadows (`R, B` clip to zero first, leaving `G` behind).**

## 3. Synthetic RAW Verification
Rendering a 12-bit linear RGGB `0–2900 DN` full-range grayscale strip, `0–160 DN` 6-step dark shadow strip (`BL = 256`, `WL = 4095`, `RGB_sens = [0.46, 1.00, 0.56]`, `WB = [2.174, 1.000, 1.786]`), and dense 25-step grayscale ramp through identical ISP settings under `BL = 246 / 256 / 266` (DN values denote true G-channel signal above BL):

- **3-Stage Amplification on `0 DN` Pure Black (`BL = 246`, `-10 DN` too low)**: `RAW` residual `0.26%` (`10 / 3849 DN`) → after `AWB`: **`R 0.56% / G 0.26% / B 0.46%`** → after `CCM`: **`R 0.68% / G 0.17% / B 0.51%`** → after `sRGB Gamma`: **`RGB (20, 6, 16)`** (**`29.6×` lift on R**, rendered patch `ΔE = 6.8`).
- **Daytime `0 EV` Mirror Comparison (`-10 DN` vs. `+10 DN`)**: Under `BL = 246`, `0 DN` black lifts to **`RGB (19, 5, 15)`** (`ΔE = 6.8`); under `BL = 266`, `20 DN` gray turns green **`RGB (0, 10, 1)`** (`ΔE = 5.2`). Both peak at **`ΔE = 7.0`** (`17 DN` and `41 DN`) and exceed `JND ≈ 2.3` below `180 DN`, yet `2900 DN` highlights look virtually identical (`ΔE = 0.31` at `3250 DN`)—making the bug easy to miss on normally exposed scenes.
- **Night / Tone-Curve `+2.5 EV` Shadow Lift**: Lifting the `0–160 DN` strip blows the defect wide open—`BL = 246` turns `0 DN` black into glowing magenta fog **`RGB (55, 25, 47)`** (**`ΔE = 24.2`**), while `BL = 266` crushes `0–8 DN` dead black and paints `20 DN` gray unmistakably green **`RGB (2, 37, 7)`** (**`ΔE = 25.7`**).

## 4. Review Anchors
- **One-Line Takeaway**: *Small BLC errors multiply through AWB, CCM, and sRGB gamma—too low paints magenta fog, while too high crushes blacks green.*
- **Self-Check Quiz**: On a night test shot, bright highlights have neutral white balance, yet deep shadows look crushed and distinctly dark green. Was the black level set too low or too high?

<details>
<summary>Show Answer</summary>

**BLC was set too high (over-subtracted).**

Before AWB, native `R` and `B` sensitivity is typically ~half that of `G`. Subtracting too much black level drives the smaller `R` and `B` signals negative and clips them to zero sooner than `G`, leaving crushed shadows tinted green. By contrast, a lifted magenta/purple haze indicates BLC was set too low (under-subtracted).

</details>
