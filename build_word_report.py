import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from generate_charts import raw_dataset, dut_ids, freq_specs, atten_steps

def set_cell_margins(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m in ["top", "start", "bottom", "end"]:
        if m in kwargs:
            node = OxmlElement(f"w:{m}")
            node.set(qn('w:w'), str(kwargs[m]))
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_background(cell, fill_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_color)
    tcPr.append(shd)

doc = Document()
style = doc.styles['Normal']
style.font.name = 'Microsoft JhengHei'
style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')

# Title
title = doc.add_heading('H2-1500 射頻接收校正與 RSSI / SNR 偏差測試報告', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in title.runs:
    run.font.name = 'Microsoft JhengHei'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Microsoft JhengHei')

# --- 一、 執行摘要與核心結論 ---
doc.add_heading('一、 執行摘要與核心結論', level=1)
doc.add_paragraph('本次針對 H2-1500 專案共計 7 台設備 (ID: 1001~1010) 進行 RF 接收端校正與性能普查，涵蓋 1340MHz 至 1540MHz 頻段。')

doc.add_heading('H2-1500 RF 測試核心結論與檢修建議', level=2)

p1 = doc.add_paragraph()
p1.add_run('1. RSSI 讀值線性度優異 (Linearity)：\n').bold = True
p1.add_run('7 台 DUT 在中高信號區間（-55 dBm 至 -86 dBm）表現出高度一致的線性度。實測 RSSI 與理論值的平均偏差僅在 +0.3 ~ +0.9 dB 之間，說明接收晶片 LNA/AGC 初始分段增益對應準確。')

p2 = doc.add_paragraph()
p2.add_run('2. 雙天線通道對稱性良好 (ANT1 vs ANT2)：\n').bold = True
p2.add_run('ANT1 與 ANT2 端口在相同輸入功率下的 RSSI 與 SNR 讀值差異平均均小於 0.5 dB，證實內部雙天線射頻前端通道高度對稱，硬體走線與匹配網路無明顯不平衡。')

p3 = doc.add_paragraph()
p3.add_run('3. SNR 個體誤差問題 (SNR Variance)：\n').bold = True
r_warn = p3.add_run('不同機台在相同衰減條件下的解調 SNR 出現顯著差異。部分機台（如 1001, 1005, 1006）SNR 表現良好；而另部分機台（如 1002, 1004, 1008, 1010）SNR 整體偏低，顯示系統在底層信號處理或前端硬體上可能有潛在變異，尚待釐清。')
r_warn.font.color.rgb = RGBColor(0x8B, 0x00, 0x00)

p4 = doc.add_paragraph()
p4.add_run('4. 軟韌體評估與後續行動：\n').bold = True
p4.add_run('基於上述 SNR 的個體差異，建議交由軟韌體團隊進一步評估 AGC 增益表配置或底噪補償演算法。目前數據尚不足以斷定為單一硬體或軟體問題，需軟韌體團隊與硬體部門協同會診，以確保量產機台品質之一致性。')

# SNR Threshold Table
doc.add_heading('SNR 門檻對應波形 (Waveform) 參考表', level=2)
table_snr = doc.add_table(rows=1, cols=3)
table_snr.style = 'Table Grid'
table_snr.alignment = WD_TABLE_ALIGNMENT.CENTER
hdr_cells = table_snr.rows[0].cells
hdr_cells[0].text = 'SNR 區間 (dB)'
hdr_cells[1].text = '對應調變與編碼率 (Waveform)'
hdr_cells[2].text = '備註'
for c in hdr_cells:
    set_cell_background(c, 'D9D9D9')

snr_data = [
    ("< 4", "控制 (Control)", "臨界連線或斷線風險"),
    ("4 ~ 6", "Waveform 1: BPSK", "最低速率資料傳輸"),
    ("7 ~ 9", "Waveform 2: QPSK 1/2", "⭐ 本次標準機重點觀測區間"),
    ("10 ~ 13", "Waveform 3: QPSK 2/3", "中等速率傳輸"),
    ("14 ~ 16", "Waveform 4: 16QAM 1/2", "較高速率傳輸"),
    ("17 ~ 20", "Waveform 5: 16QAM 2/3", "最高速率傳輸（接近飽和）")
]
for row_data in snr_data:
    row_cells = table_snr.add_row().cells
    for i, text in enumerate(row_data):
        row_cells[i].text = text
        if "7 ~ 9" in row_data[0]:
            row_cells[i].paragraphs[0].runs[0].font.bold = True
            row_cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(0x00, 0x00, 0xFF)
            set_cell_background(row_cells[i], 'E6F0FF')
        elif "< 4" in row_data[0]:
            row_cells[i].paragraphs[0].runs[0].font.bold = True
            row_cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0x00, 0x00)

doc.add_page_break()


# --- 二、 測試參數與環境配置 ---
doc.add_heading('二、 測試參數與環境配置', level=1)

p_tx = doc.add_paragraph()
p_tx.add_run('發射功率校正條件 (Tx Ref: ID 1010)：\n').bold = True
p_tx.add_run('發射測試模式: txtest\n')
p_tx.add_run('訊號調變格式: QPSK\n')
p_tx.add_run('佔用頻寬 (OBW): 10 MHz\n')
p_tx.add_run('各頻點發射功率: 33.6 ~ 35.7 dBm\n')

p_env = doc.add_paragraph()
p_env.add_run('量測儀器與測試環境配置：\n').bold = True
p_env.add_run('頻譜分析儀 (SA): Keysight N9020B\n')
p_env.add_run('向量訊號產生器 (SG): Keysight N5182\n')
p_env.add_run('射頻隔離設施: RX DUT 置於專用隔離箱內\n')
p_env.add_run('衰減控制系統: 電子可調衰減器RCDAT-8000-90(衰減階梯 0, 10, 20, 30, 35 dB) + 40dB 負載*2\n')
p_env.add_run('數據取樣規範: 穩定觀測 10 秒後記錄區間 (捨去)')

doc.add_heading('理論 RSSI 與差異值 (Delta) 計算邏輯及損耗對照表', level=2)
p_calc = doc.add_paragraph()
p_calc.add_run('1. 理論總損耗 = 測試線路固定損耗 (Base Loss) + 可調衰減器設定值 (Atten)\n')
p_calc.add_run('2. 理論輸入 RSSI (dBm) = 標準機發射功率 (Tx Power) - 理論總損耗\n')
p_calc.add_run('3. 實測差異值 Delta (dB) = 實測回報 RSSI (dBm) - 理論輸入 RSSI (dBm)\n')
p_calc.add_run('* 註：測試線路固定損耗 (Base Loss) 包含 RF 高頻線纜損耗 + 40dB 負載*2 + 轉接頭與衰減器插入損耗。').font.size = Pt(9)


table_base = doc.add_table(rows=1, cols=8)
table_base.style = 'Table Grid'
table_base.alignment = WD_TABLE_ALIGNMENT.CENTER
hdr_cells = table_base.rows[0].cells
hdrs = ['頻率 (MHz)', 'Tx功率 (dBm)', 'Base Loss (dB)', '0dB RSSI', '10dB RSSI', '20dB RSSI', '30dB RSSI', '35dB RSSI']
for idx, h in enumerate(hdrs):
    hdr_cells[idx].text = h
    set_cell_background(hdr_cells[idx], 'D9D9D9')

for fs in freq_specs:
    row_cells = table_base.add_row().cells
    row_cells[0].text = str(fs["freq"])
    row_cells[1].text = str(fs["tx"])
    row_cells[2].text = str(fs["base_loss"])
    for i, a in enumerate(atten_steps):
        row_cells[3+i].text = f"{(fs['tx'] - fs['base_loss'] - a):.1f}"

doc.add_page_break()


# --- 三、 RF 量測細節與圖表 ---
doc.add_heading('三、 RF 量測細節與圖表', level=1)

CHARTS_DIR = r"j:\AI Agent\rf_rssi_snr_test_report\charts"

doc.add_heading('3.1 全頻段個體 SNR 特徵總覽', level=2)
chart_path = os.path.join(CHARTS_DIR, "snr_overall_group_comparison.png")
if os.path.exists(chart_path):
    doc.add_picture(chart_path, width=Inches(6.0))
else:
    doc.add_paragraph("[請先執行 generate_charts.py 產生圖表]")

doc.add_heading('3.2 各頻段 RSSI 線性度與 SNR 衰減特徵', level=2)
for freq in [1340, 1440]:
    doc.add_heading(f'{freq} MHz 測試結果', level=3)
    c1 = os.path.join(CHARTS_DIR, f"rssi_linearity_{freq}mhz.png")
    c2 = os.path.join(CHARTS_DIR, f"snr_vs_rssi_{freq}mhz.png")
    c3 = os.path.join(CHARTS_DIR, f"rssi_delta_{freq}mhz.png")
    
    if os.path.exists(c1):
        doc.add_picture(c1, width=Inches(5.5))
    if os.path.exists(c2):
        doc.add_picture(c2, width=Inches(5.5))
    if os.path.exists(c3):
        doc.add_picture(c3, width=Inches(5.5))
        
doc.add_page_break()

# --- 四、 詳細量測數據表 ---
doc.add_heading('四、 詳細量測數據表 (全體)', level=1)

table = doc.add_table(rows=1, cols=8)
table.style = 'Table Grid'
table.alignment = WD_TABLE_ALIGNMENT.CENTER

hdr_cells = table.rows[0].cells
hdrs = ['DUT ID', '頻率 (MHz)', '理論 RSSI (dBm)', '實測 RSSI (ANT1)', 'Delta1 (dB)', '實測 SNR (ANT1)', 'Delta2 (dB)', '實測 SNR (ANT2)']
for i, h in enumerate(hdrs):
    hdr_cells[i].text = h
    set_cell_background(hdr_cells[i], 'D9D9D9')

for row in raw_dataset:
    row_cells = table.add_row().cells
    row_cells[0].text = str(row["dut"])
    row_cells[1].text = str(row["freq"])
    row_cells[2].text = str(row["theo_rssi"])
    row_cells[3].text = str(row["r1_disp"])
    row_cells[4].text = f"{row['delta1']:+.2f}"
    
    if abs(row['delta1']) > 1.0:
        row_cells[4].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 0, 0)
        
    row_cells[5].text = str(row["s1_disp"])
    row_cells[6].text = f"{row['delta2']:+.2f}"
    
    if abs(row['delta2']) > 1.0:
        row_cells[6].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 0, 0)
        
    row_cells[7].text = str(row["s2_disp"])

# Handling Save Permission Error
output_path = r"j:\AI Agent\rf_rssi_snr_test_report\H2_1500_RF_RSSI_SNR_Test_Report.docx"
output_path_alt = r"j:\AI Agent\rf_rssi_snr_test_report\H2_1500_RF_RSSI_SNR_Test_Report_v2.docx"

try:
    doc.save(output_path)
    print(f"Report successfully saved to {output_path}")
except PermissionError:
    print(f"File is locked. Saving alternative version to {output_path_alt}")
    doc.save(output_path_alt)
    print(f"Report successfully saved to {output_path_alt}")
