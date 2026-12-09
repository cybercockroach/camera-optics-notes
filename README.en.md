# 1-Minute Optics & Sensor Field Notes

[繁體中文目錄](README.md)

This series pairs **synthetic RAW images with exact optical/sensor ground truth** with **quantitative optical & ISP analysis** to create reproducible, bite-sized technical notes (~300 words + 1 benchmark figure each). Every episode works both as a standalone public post and as a 1-minute review card.

Fixed structure: **Counterintuitive Trap → Core Physics → Synthetic RAW Verification → One-Line Takeaway & Quiz**.

---

## Module A | Optics & Lenses (Scene to Focal Plane)

| Ep. | Topic | Core Concept | Status |
| :---: | :--- | :--- | :---: |
| **Ep.01** | [Why Can Measured MTF Exceed Theoretical MTF?](ep01_sfr_vs_theory.en.md) | $2\pi f$ noise amplification, `|FFT|` rectification, Monotone Spline | ✅ Published |
| **Ep.02** | [Reading Through-Focus MTF: Field Curvature & Astigmatism](ep02_through_focus_mtf.en.md) | T/S separation & best-focus shift | ✅ Published |
| **Ep.03** | Barrel Distortion vs. Purple Fringing: GDC and TCA | Brown-Conrady model & R/G/B alignment | 🗓️ Planned |
| **Ep.04** | The Hidden Cost of Lens Shading Correction (LSC) | $\cos^4\theta$ falloff & noise amplification | 🗓️ Planned |

## Module B | Sensor Physics & HDR (Photons to DN)

| Ep. | Topic | Core Concept | Status |
| :---: | :--- | :--- | :---: |
| **Ep.05** | Light Itself Is Noisy: Read, Shot & PRNU on a PTC Curve | Slopes 0 / 0.5 / 1 & System Gain | 🗓️ Planned |
| **Ep.06** | Off by 10 DN in Black Level (BLC): What Breaks Downstream? | Shadow color cast & AWB shift | 🗓️ Planned |
| **Ep.07** | Why HDR Sensors Show SNR Drops: DCG + LOFIC Switching | Full-well transitions vs. smooth blending | 🗓️ Planned |
| **Ep.08** | Why Classic PTC Fails on HDR Sensors | Nonlinear compression & Step-Chart DR | 🗓️ Planned |

## Module C | ISP & Color Pipeline (RAW to Display)

| Ep. | Topic | Core Concept | Status |
| :---: | :--- | :--- | :---: |
| **Ep.09** | Zeroing the MSB of a RAW Pixel: Bit-Depth & Highlight Cast | Bit significance & channel clipping | 🗓️ Planned |
| **Ep.10** | Demosaic Trade-Offs: Bilinear vs. VNG Zipper & False Color | Spatial resolution vs. color artifacts | 🗓️ Planned |
| **Ep.11** | Why AWB Must Precede CCM | White-preserving `[1,1,1]` & multi-illuminant CCM | 🗓️ Planned |
| **Ep.12** | Gamma Isn't Brightness: Bit Allocation from Linear Light to Vision | Linear processing boundaries | 🗓️ Planned |
