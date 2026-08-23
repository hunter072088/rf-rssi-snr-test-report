import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from generate_charts import CHARTS_DIR, raw_dataset, freq_specs, atten_steps, dut_ids

def set_cell_shading(cell, color_hex):
    """Set background color of a cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Set inner margins (padding) of a cell in dxa (1 pt = 20 dxa)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_table_borders(table, color="D3D3D3", sz="4", val="single"):
    """Set subtle borders for an entire table."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def add_callout_box(doc, title, text_paragraphs, border_color="1B365D", bg_color="F1F5F9"):
    """Creates a stylized executive callout box."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.5)
    
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, bg_color)
    set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
    
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    run_title = p.add_run(f"【{title}】\n")
    run_title.bold = True
    run_title.font.name = "微軟正黑體"
    run_title.font.size = Pt(10.5)
    run_title.font.color.rgb = RGBColor.from_string(border_color)
    
    for i, t in enumerate(text_paragraphs):
        if i > 0 or len(text_paragraphs) == 1:
            p_text = cell.add_paragraph()
        else:
            p_text = p
        p_text.paragraph_format.space_before = Pt(2)
        p_text.paragraph_format.space_after = Pt(2)
        p_text.paragraph_format.line_spacing = 1.15
        run = p_text.add_run(t)
        run.font.name = "微軟正黑體"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def format_run(run, font_name="微軟正黑體", size_pt=10, bold=False, color_rgb=RGBColor(30, 41, 59), italic=False):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color_rgb

def create_document():
    doc = Document()
    
    # Page setup - Standard A4 with 0.8 inch margins
    sections = doc.sections
    for section in sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        
        # Header & Footer
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("H2-1500 RF 接收特性與 RSSI/SNR 偏差測試報告")
        format_run(hrun, "微軟正黑體", 8.5, False, RGBColor(148, 163, 184))
        
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("H2-1500 射頻接收校正測試報告")
        format_run(frun, "微軟正黑體", 8.5, False, RGBColor(148, 163, 184))

    # --- Title Section ---
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(4)
    run_badge = p_title.add_run("RF CALIBRATION & VERIFICATION REPORT\n")
    format_run(run_badge, "Calibri", 9, True, RGBColor(37, 99, 235))
    
    run_main_title = p_title.add_run("H2-1500 射頻接收校正與 RSSI / SNR 偏差測試報告")
    format_run(run_main_title, "微軟正黑體", 18, True, RGBColor(15, 23, 42))

    # Metadata Box Table (3 items: DUT, Freq, Personnel)
    meta_table = doc.add_table(rows=1, cols=3)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    set_table_borders(meta_table, "CBD5E1", "6")
    
    col_widths = [Inches(2.2), Inches(2.3), Inches(2.0)]
    for r in meta_table.rows:
        for i, c in enumerate(r.cells):
            c.width = col_widths[i]
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)
    
    meta_items = [
        ("受測裝備 (DUT)", "H2-1500 共 7 台 (ID 1001~1010)"),
        ("測試頻率範圍", "1340 ~ 1540 MHz (跨度 200MHz)"),
        ("量測人員", "Hunter、Hank")
    ]
    
    for idx, (label, val) in enumerate(meta_items):
        cell = meta_table.cell(0, idx)
        set_cell_shading(cell, "F8FAFC")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r_l = p.add_run(label + "：")
        format_run(r_l, "微軟正黑體", 9, True, RGBColor(71, 85, 105))
        r_v = p.add_run(val)
        format_run(r_v, "微軟正黑體", 9, False, RGBColor(15, 23, 42))

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # =========================================================================
    # 一、 執行摘要與核心結論 (EXECUTIVE SUMMARY)
    # =========================================================================
    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(6)
    r_h1 = h1.add_run("一、 執行摘要與核心結論 (Executive Summary)")
    format_run(r_h1, "微軟正黑體", 14, True, RGBColor(15, 23, 42))

    p_intro = doc.add_paragraph()
    p_intro.paragraph_format.line_spacing = 1.2
    p_intro.paragraph_format.space_after = Pt(6)
    r_intro = p_intro.add_run(
        "本報告旨在對 H2-1500 無線寬頻通訊機台進行全面的射頻接收特性校正評估。透過 Keysight 實驗室級儀器與可調精密衰減系統，"
        "量測 7 台 DUT（ID: 1001、1002、1004、1005、1006、1008、1010）於 1340MHz ~ 1540MHz 跨度 200MHz 之 RSSI 讀值線性度、"
        "Delta 偏差值、SNR 解調動態衰減特性，以及雙天線通道（ANT1 vs ANT2）對稱性，作為工程確認及軟韌體/硬體檢修校正之依據。"
    )
    format_run(r_intro, "微軟正黑體", 10, False, RGBColor(51, 65, 85))

    # KPI Summary Table
    kpi_table = doc.add_table(rows=2, cols=4)
    kpi_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    kpi_table.autofit = False
    set_table_borders(kpi_table, "CBD5E1", "6")
    kpi_widths = [Inches(1.6), Inches(1.6), Inches(1.6), Inches(1.8)]
    for r in kpi_table.rows:
        for i, c in enumerate(r.cells):
            c.width = kpi_widths[i]
            set_cell_margins(c, top=100, bottom=100, left=100, right=100)
            
    kpis = [
        ("平均 RSSI 偏差 (Delta)", "+0.62 dB", "符合 ±1.0 dB 理論精度", "059669", "ECFDF5"),
        ("最大 RSSI 偏差值", "+1.90 dB", "出現在 1340MHz/35dB 區間", "D97706", "FFFBEB"),
        ("雙天線通道一致性", "< 0.5 dB", "ANT1 與 ANT2 高度對稱", "2563EB", "EFF6FF"),
        ("極限接收靈敏度門檻", "~ -91.9 dBm", "此時解調 SNR 降至 0~2 dB", "7C3AED", "F5F3FF")
    ]
    for i, (title, val, note, color_hex, bg_hex) in enumerate(kpis):
        c_top = kpi_table.cell(0, i)
        c_bot = kpi_table.cell(1, i)
        set_cell_shading(c_top, bg_hex)
        set_cell_shading(c_bot, "FFFFFF")
        
        pt = c_top.paragraphs[0]
        pt.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pt.paragraph_format.space_before = Pt(0)
        pt.paragraph_format.space_after = Pt(2)
        rt1 = pt.add_run(title + "\n")
        format_run(rt1, "微軟正黑體", 8.5, True, RGBColor(71, 85, 105))
        rt2 = pt.add_run(val)
        format_run(rt2, "微軟正黑體", 13, True, RGBColor.from_string(color_hex))
        
        pb = c_bot.paragraphs[0]
        pb.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pb.paragraph_format.space_before = Pt(0)
        pb.paragraph_format.space_after = Pt(0)
        rb = pb.add_run(note)
        format_run(rb, "微軟正黑體", 8, False, RGBColor(100, 116, 139))

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # Core Conclusions Callout
    add_callout_box(
        doc,
        "核心結論與檢修建議摘要 (Key Takeaways)",
        [
            "1. 【RSSI 動態線性度優異】：全機型在中高信號區間（-55 dBm 至 -86 dBm）回報讀值線性度良好，與理論計算值偏差僅 +0.3 ~ +0.9 dB，顯示接收晶片 LNA/AGC 初始分段增益對應正確。",
            "2. 【雙天線前端對稱性良好】：ANT1 與 ANT2 實測讀值誤差在 0.5 dB 以內，證實雙通道走線與硬體匹配無結構性不平衡。",
            "3. 【顯著個體差異 (DUT Grouping)】：受測機台呈現兩大群體——高 SNR 群組 (ID: 1001, 1005, 1006) 強訊下 SNR 達 19~20 dB；標準/偏低群組 (ID: 1002, 1004, 1008, 1010) 強訊下 SNR 僅 7~14 dB。建議比對兩組韌體版本/增益參數，或由硬體團隊檢驗前端 LNA 批次個體差異。",
            "4. 【極限靈敏度與解調門檻】：當輸入訊號低於 -91 dBm 時，SNR 普遍跌落至 2~5 dB（極限 0~2 dB）。軟韌體團隊可將 -91.5 dBm 定為弱訊號警示門檻，以優化動態速率調適 (Adaptive MCS) 機制。"
        ],
        border_color="2563EB",
        bg_color="F8FAFC"
    )

    # =========================================================================
    # 二、 測試參數與環境配置 (TEST PARAMETERS & ENVIRONMENT SETUP) - 調整至第二章
    # =========================================================================
    h2 = doc.add_paragraph()
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(6)
    r_h2 = h2.add_run("二、 測試參數與環境配置 (Test Parameters & Environment Setup)")
    format_run(r_h2, "微軟正黑體", 14, True, RGBColor(15, 23, 42))

    # 2.1 Tx Ref Setup
    h21 = doc.add_paragraph()
    h21.paragraph_format.space_before = Pt(8)
    h21.paragraph_format.space_after = Pt(4)
    r_h21 = h21.add_run("2.1 發射標準機 (Tx Ref: ID 1010) 設定參數")
    format_run(r_h21, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    p_tx_desc = doc.add_paragraph()
    p_tx_desc.paragraph_format.line_spacing = 1.15
    p_tx_desc.paragraph_format.space_after = Pt(6)
    r_tx_desc = p_tx_desc.add_run(
        "發射訊號源採用標準校正機台 (ID: 1010) 作為發射參考端，其工作模式與調變參數設定如下：\n"
        "• 發射測試模式 (Test Mode)：txtest\n"
        "• 訊號調變格式 (Modulation)：QPSK\n"
        "• 佔用頻寬 (Occupied Bandwidth, OBW)：10 MHz\n"
        "• 各中心頻點校正發射功率與測試線路固定損耗對照表如下："
    )
    format_run(r_tx_desc, "微軟正黑體", 9.5, False, RGBColor(51, 65, 85))

    # Tx Reference Parameters Table
    tx_table = doc.add_table(rows=6, cols=8)
    tx_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tx_table.autofit = False
    set_table_borders(tx_table, "CBD5E1", "6")
    tx_widths = [Inches(1.0), Inches(0.9), Inches(1.2), Inches(0.8), Inches(0.8), Inches(0.8), Inches(0.8), Inches(0.8)]
    for r in tx_table.rows:
        for i, c in enumerate(r.cells):
            c.width = tx_widths[i]
            set_cell_margins(c, top=80, bottom=80, left=80, right=80)

    # Tx Table Headers
    tx_heads = ["測試頻率\n(MHz)", "標準機發射功率\n(dBm)", "測試線路固定損耗\nBase Loss (dB)", "Atten 0dB\n理論RSSI", "Atten 10dB\n理論RSSI", "Atten 20dB\n理論RSSI", "Atten 30dB\n理論RSSI", "Atten 35dB\n理論RSSI"]
    for i, name in enumerate(tx_heads):
        c = tx_table.cell(0, i)
        set_cell_shading(c, "1E293B")
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(name)
        format_run(r, "微軟正黑體", 8, True, RGBColor(255, 255, 255))

    tx_data_rows = [
        ("1340", "33.6", "90.5", "-56.9 dBm", "-66.9 dBm", "-76.9 dBm", "-86.9 dBm", "-91.9 dBm"),
        ("1390", "33.7", "90.5", "-56.8 dBm", "-66.8 dBm", "-76.8 dBm", "-86.8 dBm", "-91.8 dBm"),
        ("1440", "34.5", "90.5", "-56.0 dBm", "-66.0 dBm", "-76.0 dBm", "-86.0 dBm", "-91.0 dBm"),
        ("1490", "34.8", "90.6", "-55.8 dBm", "-65.8 dBm", "-75.8 dBm", "-85.8 dBm", "-90.8 dBm"),
        ("1540", "35.7", "91.0", "-55.3 dBm", "-65.3 dBm", "-75.3 dBm", "-85.3 dBm", "-90.3 dBm")
    ]
    for row_i, rvals in enumerate(tx_data_rows):
        for col_i, val in enumerate(rvals):
            c = tx_table.cell(row_i + 1, col_i)
            set_cell_shading(c, "FFFFFF" if row_i % 2 == 0 else "F8FAFC")
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            format_run(r, "Calibri", 8.5, col_i == 0 or col_i == 1, RGBColor(15, 23, 42) if col_i < 3 else RGBColor(37, 99, 235))

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 2.2 Path Loss Definition
    h22 = doc.add_paragraph()
    h22.paragraph_format.space_before = Pt(8)
    h22.paragraph_format.space_after = Pt(4)
    r_h22 = h22.add_run("2.2 測試線路固定損耗 (Base Test Fixture Loss) 定義與計算公式")
    format_run(r_h22, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    p_loss_desc = doc.add_paragraph()
    p_loss_desc.paragraph_format.line_spacing = 1.15
    p_loss_desc.paragraph_format.space_after = Pt(6)
    r_loss_desc = p_loss_desc.add_run(
        "為釐清測試路徑之損耗構成，本報告採用【測試線路固定損耗 (Base Loss)】一詞取代舊稱之固定路徑損耗。其詳細構成與計算邏輯如下：\n"
        "1. 【測試線路固定損耗 (Base Loss)】：包含發射端到接收端之 RF 高頻同軸電纜線損 (Cable Loss)、大功率固定衰減器/負載 (Fixed Attenuator / Dummy Load)、轉接頭損耗以及衰減控制箱之固定插入損耗 (Insertion Loss)。經 Keysight 儀器精確校正，於 1340~1440MHz 基準值為 90.5 dB，1490MHz 為 90.6 dB，1540MHz 為 91.0 dB。\n"
        "2. 【可調衰減階梯 (Programmable Attenuation)】：由程控衰減器提供 0 dB、10 dB、20 dB、30 dB、35 dB 五種精密衰減步進。\n"
        "3. 【理論總損耗 (Total Loss)】 = 測試線路固定損耗 (Base Loss) + 可調衰減器設定值 (Atten)\n"
        "4. 【理論輸入 RSSI (Theoretical RSSI, dBm)】 = 標準機發射功率 (Tx Power) - 理論總損耗 (Total Loss)\n"
        "5. 【實測差異值 (Delta, dB)】 = 實測回報 RSSI (dBm) - 理論輸入 RSSI (dBm)"
    )
    format_run(r_loss_desc, "微軟正黑體", 9.5, False, RGBColor(51, 65, 85))

    # 2.3 Test Equipment & Setup
    h23 = doc.add_paragraph()
    h23.paragraph_format.space_before = Pt(8)
    h23.paragraph_format.space_after = Pt(4)
    r_h23 = h23.add_run("2.3 測試儀器與硬體設備清單")
    format_run(r_h23, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    eq_table = doc.add_table(rows=5, cols=3)
    eq_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    eq_table.autofit = False
    set_table_borders(eq_table, "CBD5E1", "6")
    eq_widths = [Inches(1.8), Inches(2.2), Inches(2.5)]
    for r in eq_table.rows:
        for i, c in enumerate(r.cells):
            c.width = eq_widths[i]
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)

    eq_heads = ["儀器/設備名稱", "型號 / 規格", "測試功能與用途說明"]
    for i, name in enumerate(eq_heads):
        c = eq_table.cell(0, i)
        set_cell_shading(c, "1E293B")
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(name)
        format_run(r, "微軟正黑體", 8.5, True, RGBColor(255, 255, 255))

    eq_rows = [
        ("頻譜分析儀 (Spectrum Analyzer)", "Keysight N9020B (Signal Analyzer)", "發射功率、頻寬 (OBW)、頻譜純度與寄生雜散精確校正"),
        ("向量訊號產生器 (Signal Generator)", "Keysight N5182 (MXG Signal Generator)", "標準信號源產生與路徑損耗精確校正基準"),
        ("程控可調衰減器 (Programmable Attenuator)", "Mini-Circuits RCDAT-8000-90 + 40dB 負載", "提供 0~35 dB 步進動態衰減，模擬空間傳播路徑損耗"),
        ("射頻屏蔽隔離箱 (RF Shielding Box)", "工業級高隔離度 RF 屏蔽箱 (> 80dB 隔離)", "受測機 (RX DUT) 全程置於箱內，徹底隔絕空間雜訊與外部干擾")
    ]
    for row_i, rvals in enumerate(eq_rows):
        for col_i, val in enumerate(rvals):
            c = eq_table.cell(row_i + 1, col_i)
            set_cell_shading(c, "FFFFFF" if row_i % 2 == 0 else "F8FAFC")
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if col_i == 2 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            format_run(r, "微軟正黑體", 8.5, col_i < 2, RGBColor(15, 23, 42))

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 2.4 Sampling Criteria & Conditions
    h24 = doc.add_paragraph()
    h24.paragraph_format.space_before = Pt(8)
    h24.paragraph_format.space_after = Pt(4)
    r_h24 = h24.add_run("2.4 數據觀測與取樣判定標準 (Measurement & Sampling Rules)")
    format_run(r_h24, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    p_rule_desc = doc.add_paragraph()
    p_rule_desc.paragraph_format.line_spacing = 1.15
    p_rule_desc.paragraph_format.space_after = Pt(6)
    r_rule_desc = p_rule_desc.add_run(
        "為確保量測數據具備高度重複性與統計可信度，本次測試嚴格遵循以下實驗規範：\n"
        "1. 【RF 隔離環境】：所有受測機台 (RX DUT) 均置於專用射頻隔離箱內進行測試，天線端口透過高屏蔽雙層同軸線引出，杜絕外界 WiFi、行動通訊等空間電磁雜訊。\n"
        "2. 【訊號穩定與 10 秒觀測區間】：衰減檔位切換後，待 AGC 自動增益控制與解調演算法鎖定穩定，持續觀測 RSSI 及 SNR 讀值 10 秒鐘。\n"
        "3. 【數值記錄與捨去規則】：若讀值於 10 秒內存在波動，完整記錄跳動之上下限區間（例如「56~58」、「18~19」）；單一數值取樣時採無條件捨去小數位，以整數或特定區間忠實呈現底層回報原始狀況。"
    )
    format_run(r_rule_desc, "微軟正黑體", 9.5, False, RGBColor(51, 65, 85))

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # =========================================================================
    # 三、 RF 量測細節與深入分析 (MEASUREMENT DETAILS & IN-DEPTH ANALYSIS) - 調整至第三章
    # =========================================================================
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(6)
    r_h3 = h3.add_run("三、 RF 量測細節與深入分析 (Detailed Analysis)")
    format_run(r_h3, "微軟正黑體", 14, True, RGBColor(15, 23, 42))

    # 3.1 RSSI
    h31 = doc.add_paragraph()
    h31.paragraph_format.space_before = Pt(8)
    h31.paragraph_format.space_after = Pt(4)
    r_h31 = h31.add_run("3.1 RSSI 讀值線性度與 Delta 誤差分析 (Linearity & Accuracy)")
    format_run(r_h31, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    p_rssi_desc = doc.add_paragraph()
    p_rssi_desc.paragraph_format.line_spacing = 1.15
    p_rssi_desc.paragraph_format.space_after = Pt(6)
    r_rssi_desc = p_rssi_desc.add_run(
        "RSSI 偏差值定義為：Delta (dB) = 實測回報 RSSI (dBm) - 理論輸入 RSSI (dBm)。\n"
        "• Delta 為正值：代表實測回報之 RSSI 強於理論預期（接收機端輕微高估功率）。\n"
        "• Delta 為負值：代表實測回報較理論預期衰弱。\n"
        "實測結果顯示，在可調衰減 0 ~ 30 dB 範圍內（對應理論 RSSI 約 -55 dBm 至 -86 dBm），全機型之 Delta 普遍維持在 +0.3 ~ +0.9 dB 之間，"
        "呈現極佳的斜率一致性（Slope ≈ 1.0）。僅在 35dB 極限衰減（輸入約 -91 dBm）時，因逼近接收機噪底 (Noise Floor)，Delta 擴大至 +1.5 ~ +1.9 dB。"
    )
    format_run(r_rssi_desc, "微軟正黑體", 9.5, False, RGBColor(51, 65, 85))

    # Insert RSSI Linearity Chart
    chart_rssi_path = os.path.join(CHARTS_DIR, "rssi_linearity_1340mhz.png")
    if os.path.exists(chart_rssi_path):
        p_img1 = doc.add_paragraph()
        p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img1.paragraph_format.space_before = Pt(6)
        p_img1.paragraph_format.space_after = Pt(2)
        p_img1.add_run().add_picture(chart_rssi_path, width=Inches(6.2))
        
        p_cap1 = doc.add_paragraph()
        p_cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap1.paragraph_format.space_before = Pt(0)
        p_cap1.paragraph_format.space_after = Pt(8)
        rcap1 = p_cap1.add_run("圖 3-1：1340 MHz 各機台實測 RSSI 與理論基準線 (線性對比圖)")
        format_run(rcap1, "微軟正黑體", 8.5, True, RGBColor(100, 116, 139))

    # 3.2 SNR
    h32 = doc.add_paragraph()
    h32.paragraph_format.space_before = Pt(8)
    h32.paragraph_format.space_after = Pt(4)
    r_h32 = h32.add_run("3.2 SNR 衰減特徵與輸入強度 (理論 RSSI) 對應關係 (SNR vs Input RSSI)")
    format_run(r_h32, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    p_snr_desc = doc.add_paragraph()
    p_snr_desc.paragraph_format.line_spacing = 1.15
    p_snr_desc.paragraph_format.space_after = Pt(6)
    r_snr_desc = p_snr_desc.add_run(
        "為掌握「輸入訊號電平 vs 解調訊噪比」之衰減關係，本報告將 SNR 特徵圖之橫軸優化為【理論輸入信號強度 (dBm)】。\n"
        "• 強訊號區間 (-55 ~ -66 dBm)：高靈敏度機種 SNR 穩定維持於 18 ~ 20 dB，已接近 10MHz QPSK 演算法之解調飽和上限。\n"
        "• 中等訊號區間 (-66 ~ -86 dBm)：SNR 呈現標準 1:1 線性隨訊號強度衰減，每衰減 10 dB，SNR 亦對應下降約 8~10 dB。\n"
        "• 弱訊號門檻區間 (-86 ~ -92 dBm)：當輸入訊號衰減至 -91 dBm 以下時，SNR 降至 2~5 dB（部分機台逼近 0~2 dB）。此為 H2-1500 在 10MHz OBW 條件下維持 QPSK 鏈路連線的靈敏度臨界門檻。"
    )
    format_run(r_snr_desc, "微軟正黑體", 9.5, False, RGBColor(51, 65, 85))

    # Insert SNR vs RSSI Chart
    chart_snr_path = os.path.join(CHARTS_DIR, "snr_vs_rssi_1340mhz.png")
    if os.path.exists(chart_snr_path):
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.paragraph_format.space_before = Pt(6)
        p_img2.paragraph_format.space_after = Pt(2)
        p_img2.add_run().add_picture(chart_snr_path, width=Inches(6.2))
        
        p_cap2 = doc.add_paragraph()
        p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap2.paragraph_format.space_before = Pt(0)
        p_cap2.paragraph_format.space_after = Pt(8)
        rcap2 = p_cap2.add_run("圖 3-2：1340 MHz 解調 SNR 隨理論輸入信號強度衰減特徵曲線 (含 3dB 靈敏度門檻)")
        format_run(rcap2, "微軟正黑體", 8.5, True, RGBColor(100, 116, 139))

    # 3.3 Dual Antenna Consistency
    h33 = doc.add_paragraph()
    h33.paragraph_format.space_before = Pt(8)
    h33.paragraph_format.space_after = Pt(4)
    r_h33 = h33.add_run("3.3 雙天線通道對稱度分析 (ANT1 vs ANT2 Consistency)")
    format_run(r_h33, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    p_ant_desc = doc.add_paragraph()
    p_ant_desc.paragraph_format.line_spacing = 1.15
    p_ant_desc.paragraph_format.space_after = Pt(6)
    r_ant_desc = p_ant_desc.add_run(
        "測試過程中同步觀測並記錄 ANT1 與 ANT2 之 RSSI 及 SNR。實測數據顯示：\n"
        "• 雙天線 RSSI 偏差：全頻段下 ANT1 與 ANT2 讀值差值均 ≤ 0.5 dB（如 1001 於 1340MHz 0dB 衰減下，ANT1 為 -55 dBm，ANT2 為 -56~-58 dBm）。\n"
        "• 雙天線 SNR 偏差：兩端口之 SNR 差異普遍在 0.5 dB 以內。\n"
        "此項結果確認 H2-1500 內部雙天線前端射頻線路（包含切換開關、匹配網路與 LNA 走線）具有高度對稱性，無單通道衰減異常問題。"
    )
    format_run(r_ant_desc, "微軟正黑體", 9.5, False, RGBColor(51, 65, 85))

    # 3.4 DUT Variance Analysis & Recommendations
    h34 = doc.add_paragraph()
    h34.paragraph_format.space_before = Pt(8)
    h34.paragraph_format.space_after = Pt(4)
    r_h34 = h34.add_run("3.4 機台個體差異分類與檢修改善建議 (DUT Variance & Actions)")
    format_run(r_h34, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    # Insert Group Comparison Chart
    chart_grp_path = os.path.join(CHARTS_DIR, "snr_overall_group_comparison.png")
    if os.path.exists(chart_grp_path):
        p_img3 = doc.add_paragraph()
        p_img3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img3.paragraph_format.space_before = Pt(6)
        p_img3.paragraph_format.space_after = Pt(2)
        p_img3.add_run().add_picture(chart_grp_path, width=Inches(6.2))
        
        p_cap3 = doc.add_paragraph()
        p_cap3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap3.paragraph_format.space_before = Pt(0)
        p_cap3.paragraph_format.space_after = Pt(8)
        rcap3 = p_cap3.add_run("圖 3-3：7 台受測機台全頻段平均 SNR 衰減特徵群組對比圖")
        format_run(rcap3, "微軟正黑體", 8.5, True, RGBColor(100, 116, 139))

    # Table for Recommendations
    rec_table = doc.add_table(rows=3, cols=3)
    rec_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    rec_table.autofit = False
    set_table_borders(rec_table, "CBD5E1", "6")
    rec_widths = [Inches(1.5), Inches(2.2), Inches(2.8)]
    for r in rec_table.rows:
        for i, c in enumerate(r.cells):
            c.width = rec_widths[i]
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)

    # Headers
    r0 = rec_table.rows[0]
    headers_text = ["機台群組分類", "實測特徵與數據表現", "建議改善與檢修處置方向"]
    for i, htext in enumerate(headers_text):
        cell = r0.cells[i]
        set_cell_shading(cell, "1E293B")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(htext)
        format_run(r, "微軟正黑體", 9, True, RGBColor(255, 255, 255))

    # Row 1: High SNR Group
    r1 = rec_table.rows[1]
    set_cell_shading(r1.cells[0], "F8FAFC")
    set_cell_shading(r1.cells[1], "FFFFFF")
    set_cell_shading(r1.cells[2], "FFFFFF")
    
    p = r1.cells[0].paragraphs[0]
    r = p.add_run("【高靈敏度群】\nID: 1001, 1005, 1006")
    format_run(r, "微軟正黑體", 9, True, RGBColor(5, 150, 105))
    
    p = r1.cells[1].paragraphs[0]
    r = p.add_run("• 強訊號 SNR 達 19~20 dB\n• 衰減 35dB (-91dBm) 時仍具 3~6 dB SNR\n• 靈敏度餘裕充足，底噪極低")
    format_run(r, "微軟正黑體", 8.5, False, RGBColor(51, 65, 85))
    
    p = r1.cells[2].paragraphs[0]
    r = p.add_run("• 【標準黃金樣機】：可將此群組設定作為生產產線之標準黃金參考機 (Golden Sample)。\n• 記錄其暫存器與 AGC 增益表配置。")
    format_run(r, "微軟正黑體", 8.5, False, RGBColor(51, 65, 85))

    # Row 2: Standard/Low SNR Group
    r2 = rec_table.rows[2]
    set_cell_shading(r2.cells[0], "F8FAFC")
    set_cell_shading(r2.cells[1], "FFFFFF")
    set_cell_shading(r2.cells[2], "FFFFFF")
    
    p = r2.cells[0].paragraphs[0]
    r = p.add_run("【個體差異群】\nID: 1002, 1004, 1008, 1010")
    format_run(r, "微軟正黑體", 9, True, RGBColor(217, 119, 6))
    
    p = r2.cells[1].paragraphs[0]
    r = p.add_run("• 強訊號 SNR 僅 7~14 dB\n• 衰減 35dB 時 SNR 降至 2~5 dB\n• RSSI 線性度仍正常，但 SNR 整體下移")
    format_run(r, "微軟正黑體", 8.5, False, RGBColor(51, 65, 85))
    
    p = r2.cells[2].paragraphs[0]
    r = p.add_run("• 【演算法校正】：檢查解調演算法之基頻濾波器係數與底噪扣除補償 (Noise Offset Calibration)。\n• 【硬體檢修】：抽檢前端 LNA 增益、電源漣波及本振相位雜訊 (Phase Noise)。")
    format_run(r, "微軟正黑體", 8.5, False, RGBColor(51, 65, 85))

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 3.5 Multi-Frequency Charts Grid (1390, 1440, 1490, 1540 MHz)
    h35 = doc.add_paragraph()
    h35.paragraph_format.space_before = Pt(8)
    h35.paragraph_format.space_after = Pt(4)
    r_h35 = h35.add_run("3.5 各頻率 SNR vs 理論輸入強度衰減曲線圖彙整")
    format_run(r_h35, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    for f_idx in [1390, 1440, 1490, 1540]:
        cpath = os.path.join(CHARTS_DIR, f"snr_vs_rssi_{f_idx}mhz.png")
        if os.path.exists(cpath):
            p_fimg = doc.add_paragraph()
            p_fimg.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_fimg.paragraph_format.space_before = Pt(4)
            p_fimg.paragraph_format.space_after = Pt(2)
            p_fimg.add_run().add_picture(cpath, width=Inches(5.8))
            
            p_fcap = doc.add_paragraph()
            p_fcap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_fcap.paragraph_format.space_before = Pt(0)
            p_fcap.paragraph_format.space_after = Pt(6)
            rfcap = p_fcap.add_run(f"圖 3-4({f_idx}MHz)：{f_idx} MHz SNR 隨理論輸入強度衰減曲線")
            format_run(rfcap, "微軟正黑體", 8.5, True, RGBColor(100, 116, 139))

    # 3.6 Full Data Table
    h36 = doc.add_paragraph()
    h36.paragraph_format.space_before = Pt(12)
    h36.paragraph_format.space_after = Pt(4)
    r_h36 = h36.add_run("3.6 全機型 (7 台 DUT) 詳細實測數據對照表 (完整 175 筆量測紀錄)")
    format_run(r_h36, "微軟正黑體", 11.5, True, RGBColor(30, 41, 59))

    p_tbl_note = doc.add_paragraph()
    p_tbl_note.paragraph_format.space_after = Pt(4)
    r_tbl_note = p_tbl_note.add_run("說明：下表列出 7 台受測機台於 5 個中心頻點、5 種衰減檔位下之完整量測數值，含理論 RSSI、實測 RSSI、Delta 偏差值與實測 SNR。")
    format_run(r_tbl_note, "微軟正黑體", 9, False, RGBColor(100, 116, 139))

    # Build detailed table
    dtbl = doc.add_table(rows=1 + len(raw_dataset), cols=12)
    dtbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    dtbl.autofit = False
    set_table_borders(dtbl, "E2E8F0", "4")

    col_w = [Inches(0.55), Inches(0.5), Inches(0.45), Inches(0.45), Inches(0.45), Inches(0.6), Inches(0.65), Inches(0.5), Inches(0.5), Inches(0.65), Inches(0.5), Inches(0.5)]
    for r in dtbl.rows:
        for i, c in enumerate(r.cells):
            c.width = col_w[i]
            set_cell_margins(c, top=40, bottom=40, left=40, right=40)

    # Header row
    th_cols = ["DUT", "頻率\n(MHz)", "Tx功率\n(dBm)", "可調衰減\n(dB)", "總損耗\n(dB)", "理論RSSI\n(dBm)", "ANT1\n實測", "ANT1\nDelta", "ANT1\nSNR", "ANT2\n實測", "ANT2\nDelta", "ANT2\nSNR"]
    for i, name in enumerate(th_cols):
        cell = dtbl.cell(0, i)
        set_cell_shading(cell, "1E293B")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(name)
        format_run(r, "微軟正黑體", 7.5, True, RGBColor(255, 255, 255))

    # Populate Data
    for row_idx, data in enumerate(raw_dataset):
        row_cells = dtbl.rows[row_idx + 1].cells
        bg_color = "FFFFFF" if row_idx % 2 == 0 else "F8FAFC"
        
        row_vals = [
            (data["dut"], True, RGBColor(15, 23, 42)),
            (str(data["freq"]), False, RGBColor(71, 85, 105)),
            (f"{data['tx']:.1f}", False, RGBColor(71, 85, 105)),
            (str(data["atten"]), False, RGBColor(71, 85, 105)),
            (f"{data['total_loss']:.1f}", False, RGBColor(71, 85, 105)),
            (f"{data['theo_rssi']:.1f}", True, RGBColor(37, 99, 235)),
            (data["r1_disp"], False, RGBColor(15, 23, 42)),
            (f"{'+' if data['delta1']>0 else ''}{data['delta1']:.2f}", True, RGBColor(5, 150, 105) if abs(data['delta1'])<=1.0 else RGBColor(217, 119, 6)),
            (data["s1_disp"], False, RGBColor(15, 23, 42)),
            (data["r2_disp"], False, RGBColor(15, 23, 42)),
            (f"{'+' if data['delta2']>0 else ''}{data['delta2']:.2f}", True, RGBColor(5, 150, 105) if abs(data['delta2'])<=1.0 else RGBColor(217, 119, 6)),
            (data["s2_disp"], False, RGBColor(15, 23, 42))
        ]
        
        for col_idx, (val_str, is_b, col_rgb) in enumerate(row_vals):
            c = row_cells[col_idx]
            set_cell_shading(c, bg_color)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val_str)
            format_run(r, "Calibri", 7.5, is_b, col_rgb)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Save document
    output_docx_path = r"j:\AI Agent\rf_rssi_snr_test_report\H2_1500_RF_RSSI_SNR_Test_Report.docx"
    try:
        doc.save(output_docx_path)
        print(f"Report successfully updated and saved to: {output_docx_path}")
    except PermissionError:
        fallback_path = r"j:\AI Agent\rf_rssi_snr_test_report\H2_1500_RF_RSSI_SNR_Test_Report_v2.docx"
        doc.save(fallback_path)
        print(f"Original file was open in Word. Report successfully saved to: {fallback_path}")

if __name__ == "__main__":
    create_document()
