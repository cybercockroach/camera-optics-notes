# 1-Minute Optics & Sensor Field Notes

[繁體中文目錄](README.md)

This series pairs **synthetic RAW images with exact optical/sensor ground truth** with **quantitative optical & ISP analysis** to create reproducible, bite-sized technical notes (~300 words + 1 benchmark figure each). Every episode works both as a standalone public post and as a 1-minute review card.

Fixed structure: **Counterintuitive Trap → Core Physics → Synthetic RAW Verification → One-Line Takeaway & Quiz**.

---

## Published Episodes

| Ep. | Category | Topic | Core Concept | Status |
| :---: | :---: | :--- | :--- | :---: |
| **Ep.01** | Optics & Lenses | [Why Can Measured MTF Exceed Theoretical MTF?](ep01_sfr_vs_theory.en.md) | $2\pi f$ noise amplification, `|FFT|` rectification, Monotone Spline | ✅ Published |
| **Ep.02** | Optics & Lenses | [Reading Through-Focus MTF: Field Curvature & Astigmatism](ep02_through_focus_mtf.en.md) | T/S separation & best-focus shift | ✅ Published |
| **Ep.03** | Optics & Lenses | [Same T/S Split, Different Cause: Astigmatism vs. Coma](ep03_coma_vs_astigmatism.en.md) | Same-plane vertical drop, skewed LSF & PTF shift | ✅ Published |
| **Ep.04** | Optics & Lenses | [5-Point Through-Focus MTF: Separating Field Curvature, Tilt & Decenter](ep04_5pt_through_focus.en.md) | 4-corner focus average, diagonal tilt seesaw & axial-coma PTF | ✅ Published |
| **Ep.05** | Optics & Lenses | [Every Single Point Passes MTF, Yet the Module Fails? Common DOF & AA Tolerance](ep05_common_dof_aa.en.md) | 5-point intersection width, curvature/tilt budget loss & AA midpoint lock | ✅ Published |
| **Ep.06** | Sensor & HDR | [Light Itself Is Noisy: Read, Shot & PRNU on a PTC Curve](ep06_ptc_noise_regimes.en.md) | Slopes 0 / 0.5 / 1.0, conversion gain $g$ & PRNU ceiling | ✅ Published |
| **Ep.07** | ISP & Color | [Off by 10 DN in Black Level (BLC): What Breaks Downstream?](ep07_blc_shadow_cast.en.md) | 3-stage AWB/CCM/Gamma lift & magenta vs. green shadow cast | ✅ Published |
| **Ep.08** | Optics & Lenses | [Spot All Five Aberrations in One Chart: Through-Focus MTF Fingerprints & Nonlinear Coupling](ep08_five_aberrations_guide.en.md) | 5 Seidel fingerprints, wavefront phase sum & nonlinear MTF coupling | ✅ Published |
| **Ep.09** | ISP & Color | [Why Do Overexposed Clouds Turn Pink? Asymmetric Channel Clipping, Bit Headroom & Highlight Reconstruction](ep09_pink_highlights_headroom.en.md) | G-first clipping, AWB/CCM magenta gap, Bit Headroom & reconstruction | ✅ Published |

---

## Upcoming Topic Backlog (Grouped by Module — Numbered Sequentially Upon Publication)

### Optics & Lenses
- **From Microns to Meters: Mapping Image-Space DOF to Object-Space Depth of Field & AA Hyperfocal Distance** — $\Delta z \approx f^2/s_o$ conversion, focus range budget & chart distance selection
- **The Fast-Lens × Small-Pixel Yield Trap: Why $\text{DOF} \propto p\cdot(F/\#)$ Squeezes Production Margins** — Shallow depth of focus, higher Nyquist test frequency & AA/glue-shrink/thermal DOF budgeting
- **Barrel Distortion & Color Fringing: Unpacking GDC and TCA** *(Draft Ready)* — Brown-Conrady model & per-channel R/G/B alignment
- **Purple Fringing at the Image Center? Longitudinal CA (LoCA) & RGB Focus Split** — Wavelength defocus $w_{020}(\lambda)$, LoCA vs. TCA
- **The Hidden Cost of Lens Shading Correction (LSC)** — $\cos^4\theta$ falloff & noise amplification
- **Greenish-Purple Corners: Why Factory OTP Needs More Than One Luma LSC Table** — Color shading, IR-cut angle blue shift & 4-channel LSC calibration
- **Spherical Aberration & Focus Shift: Why Stopping Down Moves Best Focus** — Spherical $W_{040}$, paraxial vs. marginal focus & focus shift
- **How "Zero-Power" Flat Glass Ruins MTF: Cover Glass / IRCF Spherical Aberration, Tilt Astigmatism & Ghosting** — Converging-beam focus shift $\Delta z = d(1-1/n)$, $|W_{040}| \propto d/(F/\#)^4$, on-axis astigmatism & front AR/wedge ghosts
- **Diffraction Limit & Sweet-Spot Aperture: Why F/16 Loses to F/4** — Aberration vs. diffraction trade-off & aperture blades
- **Why ISO 12233 Demands a 5° Slant: The Sampling Traps at 0° and 45°** — Subpixel phase diversity, projection & sampling aliasing
- **Do Smaller Pixels Always Mean Higher Resolution? Lens MTF × Pixel Aperture** — Pixel `sinc` MTF & optical bottleneck

### Sensor & HDR
- **Why Low-Light ISO 3200 Barely Moves MTF50 While Image Quality Collapses** — 4:1 edge Information Capacity $C_4$, $\text{SNRi}$ & PTC low-light prediction
- **Tiny RMS Noise, Terrible Visual Quality: Row/Column Banding & HV Spectrograms** — Correlated row/col FPN, ADC offset drift & 1D projection/spectral spikes
- **Why Two Green Pixels Disagree: Gr/Gb Imbalance, CRA Mismatch & Maze Artifacts** — Bayer green optical crosstalk, CRA matching & demosaic zipper/maze
- **The DPC Trade-Off: Why Factories Ban Cluster Defects & Tight Thresholds Blur Detail** — Hot/dead pixels, 2x2 clusters & DPC false-positive edge erosion
- **Why HDR Sensors Show SNR Drops: DCG + LOFIC Switching** — Full-well transitions vs. smooth blending
- **Why Classic PTC Fails on HDR Sensors** — Nonlinear compression & Step-Chart DR
- **Why Does a Corner Turn Purple After 20 Minutes of Recording? Thermal Dark Current, Self-Heating Gradient & OB Failure** — $7^\circ\text{C}$ dark-current doubling, local residual BLC magenta glow & irreducible $\sqrt{N_{\text{dark}}}$ shot noise

### ISP & Color
- **Zeroing the MSB of a RAW Pixel: Bit-Depth & Highlight Cast** — Bit significance & channel clipping
- **Demosaic Trade-Offs: Bilinear vs. VNG Zipper & False Color** — Spatial resolution vs. color artifacts
- **Why AWB Must Precede CCM** — White-preserving `[1,1,1]` & multi-illuminant CCM
- **Is Lower $\Delta E$ Always Better? CCM Aggressiveness vs. Low-Light Chroma Noise** — Off-diagonal CCM noise amplification, $\Delta E_{2000}$ & OTP white balance
- **Gamma Isn't Brightness: Bit Allocation from Linear Light to Vision** — Linear processing boundaries
- **When Sharpening (USM) Pushes MTF Above 1.0: Fake Sharpness vs. Capacity** — USM overshoot, Monotone vs. LOESS & Information Capacity / SNRi
