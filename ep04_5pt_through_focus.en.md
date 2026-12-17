# Ep.04 | 5-Point Through-Focus MTF: Separating Field Curvature, Tilt & Decenter

[繁體中文版](ep04_5pt_through_focus.md) · [Series Index](README.en.md)

![Ep.04 5-Point Through-Focus MTF: Field Curvature vs. Tilt vs. Decenter](images/ep04_5pt_through_focus.png)

## 1. The Counterintuitive Trap
On production optical benches and Active Alignment (AA) stations, 5-point Through-Focus MTF checks (Center + 4 corners) often trigger false diagnoses: seeing one corner shifted gets blamed on field curvature, while seeing one side drop gets blamed on lens/sensor tilt. With three quick numbers from the exact same 5-point sweep, you can cleanly separate **field curvature**, **tilt**, and **element decenter** in seconds.

## 2. Core Physics
An ideal axially symmetric lens shares identical corner MTF curves at radius $H_0$. Each alignment or lens error stamps a distinct signature across best-focus planes and peak heights:

1. **Pure Field Curvature $\rightarrow$ Corner average focus $\neq$ Center, diagonal focus delta $= 0$**: All four corners bend symmetrically to the same offset plane with matching peak MTFs.
2. **Sensor/Lens Tilt $\rightarrow$ Diagonal focus seesaw, equal peak heights**: A tilted image plane $\Delta w_{020}(x,y) = \alpha x + \beta y$ pushes opposite diagonals in opposite directions (`UL − LR ≠ 0`). Yet the 4-corner average still matches the Center, and every point still reaches the same peak height at its own best focus.
3. **Lens Element Decenter $\rightarrow$ Uneven corner peak heights + axial coma at Center**: Shifting the optical axis to $(x_0, y_0)$ creates asymmetric effective field heights $H_{\text{eff}} = \sqrt{(x-x_0)^2+(y-y_0)^2}$. Corners farther from the shifted axis suffer stronger coma and lower peaks, while even the geometric center inherits axial coma (lower MTF plus nonzero PTF).

## 3. Synthetic RAW Verification
Sweeping 5-point RGGB slanted-edge RAW frames under identical optics (F/2.0, 2.0 µm RGGB, corners at $0.70F$, `0.25 cy/px`):

- **Pure Field Curvature ($W_{220}=1.2245\lambda$)**: Center peaks at `+0.00λ` (`0.7608`) while all four corners stack together at `-0.60λ` (`0.7604`). `Avg(Corners) − Center = -0.60λ`; diagonal tilt and corner peak spread are both `0.000`.
- **2-Axis Tilt Plane (planar defocus offset $\Delta w_{020} = \pm 0.60\lambda, \pm 0.20\lambda$)**: Best focus spans a clean seesaw—`UL = -0.60λ`, `UR = -0.20λ`, `Center = +0.00λ`, `LL = +0.20λ`, `LR = +0.60λ`—yet every point hits `0.7609`. `Avg(Corners) − Center = 0.00λ`, while `UL − LR = -1.20λ`.
- **Element Decenter (Axis Shifted `(+0.28, +0.06)`, $W_{131}=1.25\lambda$, $W_{220}=0.55\lambda$)**: Corner peaks split sharply—near-axis `UR = 0.6595` (`-0.20λ`) and `LR = 0.6156` (`-0.20λ`) vs. far-side `UL = 0.4699` (`-0.40λ`) and `LL = 0.4361` (`-0.40λ`), yielding a **`0.2234` corner peak spread**. Even the geometric Center drops to `0.7247` with **`+3.6°` PTF** (LSF skewness `+0.517`).

## 4. Review Anchors
- **One-Line Takeaway**: *Corner-average focus vs. Center reads field curvature; diagonal focus deltas expose tilt; uneven corner peak heights plus nonzero center PTF catch decenter.*
- **Self-Check Quiz**: An AA tester flags opposite corners peaking symmetrically at `UL = -0.60λ` and `LR = +0.60λ`, yet all four corners still reach `0.76` MTF at their respective peaks. Should you reject the lens barrel for internal decenter, or correct stage tilt during Active Alignment?

<details>
<summary>Show Answer</summary>

**Correct the stage tilt during Active Alignment—do not misdiagnose it as lens decenter.**

Equal peak MTF (`0.76`) across all corners combined with a symmetric diagonal focus seesaw confirms the lens optics themselves are rotationally symmetric and free of severe asymmetric coma; the module simply has pure geometric **tilt**. Tilting the AA stage flattens all five planes onto zero defocus, whereas internal **decenter** lowers peak MTF on one side permanently and cannot be rescued by stage tilt alone.

</details>
