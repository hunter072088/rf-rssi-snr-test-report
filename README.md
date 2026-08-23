# H2-1500 RF 接收特性與 RSSI / SNR 偏差測試報告 (RF Calibration Report)

本專案提供 **H2-1500 無線寬頻通訊機台** 之射頻接收特性校正評估報告、高解析度圖表與全機型（7 台 DUT）175 筆量測數據。供主管決策確認、軟韌體演算法校正及硬體產線檢修基準使用。

---

## 📑 報告目錄與架構

1. **一、 執行摘要與核心結論 (Executive Summary)**
   - 測試目的與關鍵 KPI 指標（平均偏差 +0.62 dB、最大偏差 +1.90 dB、靈敏度底限 ~ -91.9 dBm、雙天線對稱度 < 0.5 dB）
   - 核心結論與檢修建議摘要（高靈敏度黃金樣機 vs 個體差異群組分析）
2. **二、 測試參數與環境配置 (Test Parameters & Environment Setup)**
   - 發射標準機 (ID: 1010) 設定：`txtest` 模式、`QPSK` 調變、`OBW: 10MHz`
   - **測試線路固定損耗 (Base Test Fixture Loss)** 說明：包含線纜損耗 (Cable Loss) + 大功率固定負載衰減器 (Dummy Load) + 轉接頭損耗（基準值 90.5 ~ 91.0 dB）
   - 量測儀器：Keysight SA N9020B (頻譜儀)、Keysight SG N5182 (訊號源)、Mini-Circuits 程控衰減器
   - 測試環境：**RX DUT 全程置於專用 RF 隔離箱 (Shielding Box)** 內測試
   - 取樣標準：**訊號穩定觀測 10 秒後記錄區間值（無條件捨去）**
3. **三、 RF 量測細節與互動圖表 (Measurement Details & Interactive Charts)**
   - 3.1 RSSI 讀值線性度與 Delta 偏差分析 (Delta = 實測 - 理論)
   - 3.2 SNR 衰減特徵與理論輸入強度對應關係 (橫軸為理論輸入 RSSI，含 3dB 靈敏度門檻線)
   - 3.3 雙天線通道對稱度分析 (ANT1 vs ANT2 Consistency)
   - 3.4 機台個體差異分類與檢修處置建議 (高靈敏度群 1001/1005/1006 vs 個體差異群 1002/1004/1008/1010)
   - 3.5 各中心頻率 (1340, 1390, 1440, 1490, 1540 MHz) 視覺化圖表
   - 3.6 完整 175 筆量測紀錄對照表
4. **四、 詳細實測數據表 (Full 175-Row Dataset)**

---

## 🚀 專案檔案清單

- `index.html`：**互動式網頁報告**（支援 Chart.js 多機型懸停對比、頻率/天線切換、即時數據搜尋與 CSV 匯出）
- `H2_1500_RF_RSSI_SNR_Test_Report_v2.docx`：**正式 Word 報告**（主管審查與軟韌體/硬體檢修專用）
- `generate_charts.py`：自動生成靜態高解析度 Matplotlib 圖表與數據矩陣之腳本
- `build_word_report.py`：自動生成 Word 排版報告之 Python 腳本
- `charts/`：產出之高解析度圖表目錄 (300 DPI)

---

## 🌐 線上觀看 (GitHub Pages 部署說明)

本專案之 `index.html` 為純靜態現代化 Web 應用，可直接發布至 GitHub Pages：
1. 將本專案 Push 至 GitHub Repo。
2. 進入 Repo 的 **Settings** -> **Pages**。
3. 在 **Build and deployment** 下將 Source 選擇為 **Deploy from a branch**，Branch 選擇 `main` / `root`，點擊 **Save**。
4. 即可透過 GitHub Pages 網址線上直接觀看，並提供人員下載 Word 報告與 CSV。

---

## 📊 互動圖表特色

- **多曲線指標懸停 (Hover on Vertical Index)**：滑鼠移至圖表任意點時，會自動展開彈出視窗並**同時列出該 X 軸點下所有 7 台 DUT (ID: 1001~1010) 及理論基準線**之數值與顏色標示。
- **SNR vs 理論輸入 RSSI (dBm)**：橫軸直接對應理論輸入訊號強度（-55 dBm 至 -92 dBm），直觀掌握接收機靈敏度極限。
