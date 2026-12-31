# 光學與感測器 1 分鐘實戰筆記系列

[English Index](README.en.md)

本系列以**合成物理 Ground Truth RAW 檔**搭配**定量光學／影像分析程式**進行驗證，每篇精煉約 **500 字 + 1 張關鍵對照圖**，設計成既能對外公開分享、也能在 1 分鐘內重複複習的核心光學卡片。

每篇固定結構：**反直覺現象 → 核心物理 → 合成 RAW 實測驗證 → 一句話口訣＋快問快答**。

---

## 已發布系列

| 篇別 | 分類 | 主題 | 核心觀念 | 狀態 |
| :---: | :---: | :--- | :--- | :---: |
| **Ep.01** | 光學與鏡頭 | [實測 MTF 為什麼會比理論還高？](ep01_sfr_vs_theory.md) | 微分放大高頻雜訊、`|FFT|` 整流與 Monotone Spline | ✅ 已發布 |
| **Ep.02** | 光學與鏡頭 | [看懂 Through-Focus MTF：場曲與像散怎麼在圖上現形？](ep02_through_focus_mtf.md) | T/S 分離與最佳焦面偏移 | ✅ 已發布 |
| **Ep.03** | 光學與鏡頭 | [同樣 T/S 分開，怎麼分辨像散與彗差 (Coma)？](ep03_coma_vs_astigmatism.md) | 同焦面垂直落差、LSF 偏態與 PTF 相位偏移 | ✅ 已發布 |
| **Ep.04** | 光學與鏡頭 | [5 點 Through-Focus MTF 實戰：三秒拆解場曲、Tilt 與 Decenter](ep04_5pt_through_focus.md) | 4 角落平均焦面、對角翹翹板與中央軸上彗差 PTF | ✅ 已發布 |
| **Ep.05** | 光學與鏡頭 | [單點 MTF 全過關為何整機判 NG？共通景深窗 (Common DOF) 與 AA 公差](ep05_common_dof_aa.md) | 5 點景深交集寬度、場曲／Tilt 公差扣減與 AA 中點鎖焦 | ✅ 已發布 |
| **Ep.06** | 感測器與 HDR | [光本身就有雜訊？一張 PTC 曲線看懂 Read / Shot / PRNU](ep06_ptc_noise_regimes.md) | 斜率 0 / 0.5 / 1.0、系統增益 $g$ 與 PRNU 天花板 | ✅ 已發布 |
| **Ep.07** | ISP 與色彩 | [黑電平 (BLC) 少扣 10 DN，畫面會出什麼事？](ep07_blc_shadow_cast.md) | AWB / CCM / Gamma 三級放大與暗部偏紫／偏綠診斷 | ✅ 已發布 |
| **Ep.08** | 光學與鏡頭 | [一張圖認出五大像差：Through-Focus MTF 指紋圖鑑與非線性耦合](ep08_five_aberrations_guide.md) | 五大 Seidel 指紋特徵、波前線性相加與 MTF 非線性耦合 | ✅ 已發布 |
| **Ep.09** | ISP 與色彩 | [白雲過曝為什麼會變粉紫色？非對稱通道飽和、Bit Headroom 與高光重建](ep09_pink_highlights_headroom.md) | 綠先撞頂、AWB/CCM 紫偏放大、Bit Headroom 與高光重建 | ✅ 已發布 |

---

## 後續規劃主題池（依模組分類，正式發布時依序編號）

### 光學與鏡頭
- **像方微米怎麼換成物方公尺？Depth of Focus、Depth of Field 與 AA 超焦距擺站** — $\Delta z \approx f^2/s_o$ 換算、物方清晰範圍與產線圖卡物距設計
- **大光圈 × 小像素的產線良率陷阱：看懂 $\text{DOF} \propto p\cdot(F/\#)$ 雙重絞肉機** — 景深窗兩頭縮水、$1/2\text{ Nyq}$ 頻率拉高與 AA／膠縮／溫漂 DOF Budget
- **邊緣變形又鑲彩邊：畸變 (GDC) 與橫向色差 (TCA) 的拆解** *(草稿就緒)* — Brown-Conrady 模型與 R/G/B 獨立校正
- **畫面正中央也冒紫邊？軸向色差 (LoCA) 與 RGB 焦面錯位** — 波長離焦差 $w_{020}(\lambda)$、LoCA vs. TCA
- **平場校正 (LSC) 的隱藏代價：暗角拉亮了，雜訊卻爆了** — $\cos^4\theta$ 漸暈與數位增益放大雜訊
- **角落變綠又發紫：為什麼產線 OTP 不能只燒一張亮度 LSC？** — Color Shading、IR-Cut 大角度藍移與四通道獨立增益表
- **球面像差與收光圈跑焦：為什麼 F/1.4 縮到 F/4 最佳焦面反而跑掉？** — 球差 $W_{040}$、近軸 vs. 邊緣光線焦點與 Focus Shift
- **零度數平面玻璃為何會毀掉 MTF？Cover Glass / IRCF 後置球差、傾斜像散與前置鬼影** — 收斂光束 $\Delta z = d(1-1/n)$、$|W_{040}| \propto d/(F/\#)^4$、軸上像散與前置 AR／楔角鬼影
- **繞射極限與最佳光圈甜蜜點：為什麼 F/16 反而比 F/4 糊？** — 像差 vs. 繞射權衡與光圈葉片各向異性
- **ISO 12233 斜邊為什麼一定要歪 5°？0° 與 45° 的採樣陷阱** — 次像素相位多樣性、投影餘弦與採樣混疊
- **像素越密越清楚嗎？Lens MTF × Pixel Aperture 的系統瓶頸** — 像素孔徑 `sinc` 與繞射／像差瓶頸

### 感測器與 HDR
- **極低光 ISO 3200 為何 MTF50 幾乎沒掉，畫質卻大崩盤？** — 4:1 斜邊資訊容量 $C_4$、$\text{SNRi}$ 與 PTC 低光預測
- **標準差很小卻一眼覺得髒：Row / Column Banding 條紋雜訊與 HV 頻譜** — 行列相關 FPN、ADC 偏壓飄移與 1D 投影／頻譜尖峰
- **明明都是綠像素為何亮度不同？Gr/Gb 不平衡、CRA 失配與迷宮紋** — Bayer 綠通道串擾、CRA 匹配與 Demosaic 棋盤紋
- **壞點校正 (DPC) 的兩難：為何產線嚴禁叢聚壞點，閾值太緊反而糊掉？** — Hot/Dead Pixels、Cluster 限制與 DPC 誤殺銳利細節
- **HDR Sensor 為什麼會有 SNR Drop？DCG + LOFIC 硬切 vs. 平滑融合** — Full Well 切換點與過渡帶權衡
- **傳統 PTC 模型遇到 HDR 為什麼全面失準？** — 非線性壓縮與 Step Chart DR 評估
- **連錄 20 分鐘為何右下角冒紫霧？暗電流熱倍增、自發熱梯度與 OB 鉗位失效** — 每升 $7^\circ\text{C}$ 暗電流倍增、熱角殘餘 BLC 染紫與不可逆的 $\sqrt{N_{\text{dark}}}$ 散粒雜訊

### ISP 與色彩
- **把像素最高位元歸零會怎樣？看懂 RAW Bit-Depth 與高亮色偏** — 位元權重與通道溢位色偏
- **Demosaic 的隱形代價：Bilinear vs. VNG 的偽色與拉鍊效應** — 空間解析力與偽色取捨
- **為什麼一定要先 AWB 再套 CCM？** — White-Preserving `[1,1,1]` 與雙色溫 CCM
- **CCM 調得越準越好嗎？色差 $\Delta E$ 與低光色度雜訊暴增的代價** — CCM Aggressiveness、非對角係數雜訊放大與 OTP 白平衡
- **Gamma 不是把圖調亮：線性光到人眼感知的位元分配** — 線性處理邊界與暗部灰階分配
- **開銳化 (USM) 讓 MTF 破 1.0，解析力真的變強了嗎？** — USM 過衝、Monotone vs. LOESS 與 Information Capacity / SNRi
