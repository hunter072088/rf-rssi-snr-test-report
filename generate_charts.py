import os
import matplotlib.pyplot as plt
import matplotlib
import numpy as np
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

# Configure matplotlib for Chinese font support
matplotlib.rcParams['font.sans-serif'] = ['Microsoft JhengHei', 'Microsoft YaHei', 'SimHei', 'sans-serif']
matplotlib.rcParams['axes.unicode_minus'] = False

# Output directory for charts
CHARTS_DIR = r"j:\AI Agent\rf_rssi_snr_test_report\charts"
os.makedirs(CHARTS_DIR, exist_ok=True)

# Define dataset
dut_ids = ["1001", "1002", "1004", "1005", "1006", "1008", "1010"]
freq_specs = [
    {"freq": 1340, "tx": 33.6, "base_loss": 90.5},
    {"freq": 1390, "tx": 33.7, "base_loss": 90.5},
    {"freq": 1440, "tx": 34.5, "base_loss": 90.5},
    {"freq": 1490, "tx": 34.8, "base_loss": 90.6},
    {"freq": 1540, "tx": 35.7, "base_loss": 91.0}
]
atten_steps = [0, 10, 20, 30, 35]

image_readings = {
    "1001": {
        1340: [ {"r1":"55","s1":"19","r2":"56~58","s2":"18~19"}, {"r1":"67","s1":"17","r2":"68","s2":"16~17"}, {"r1":"76","s1":"16","r2":"77","s2":"15~16"}, {"r1":"86","s1":"8~9","r2":"87","s2":"8~9"}, {"r1":"91","s1":"4~5","r2":"92","s2":"2~4"} ],
        1390: [ {"r1":"54~55","s1":"19~20","r2":"55","s2":"18~19"}, {"r1":"65","s1":"17~18","r2":"66","s2":"16~17"}, {"r1":"75","s1":"17~18","r2":"76","s2":"16~17"}, {"r1":"85","s1":"9~10","r2":"86","s2":"9~10"}, {"r1":"89","s1":"5~6","r2":"90~91","s2":"4~5"} ],
        1440: [ {"r1":"54~55","s1":"19~20","r2":"56","s2":"18~20"}, {"r1":"66","s1":"17~18","r2":"67~68","s2":"17~18"}, {"r1":"76","s1":"17~18","r2":"77","s2":"15~17"}, {"r1":"85~86","s1":"9~10","r2":"86~87","s2":"7~9"}, {"r1":"90","s1":"4~5","r2":"92","s2":"3~5"} ],
        1490: [ {"r1":"54~55","s1":"19~20","r2":"56","s2":"18~19"}, {"r1":"66","s1":"16~18","r2":"67","s2":"16~18"}, {"r1":"76","s1":"16~18","r2":"77","s2":"15~17"}, {"r1":"86","s1":"9~11","r2":"86~87","s2":"8~9"}, {"r1":"90~91","s1":"5","r2":"92","s2":"3~5"} ],
        1540: [ {"r1":"56~57","s1":"19~20","r2":"57~60","s2":"17~18"}, {"r1":"68","s1":"17~18","r2":"69","s2":"16~17"}, {"r1":"77","s1":"16~17","r2":"79","s2":"14~15"}, {"r1":"87","s1":"8~9","r2":"88","s2":"7~8"}, {"r1":"92","s1":"3~4","r2":"93","s2":"3~4"} ]
    },
    "1002": {
        1340: [ {"r1":"53","s1":"14","r2":"55","s2":"12~13"}, {"r1":"64","s1":"12~13","r2":"66","s2":"12~13"}, {"r1":"74","s1":"13~14","r2":"76","s2":"11~13"}, {"r1":"83~84","s1":"8~10","r2":"85~86","s2":"8~10"}, {"r1":"89","s1":"5~7","r2":"90~91","s2":"5~6"} ],
        1390: [ {"r1":"51~52","s1":"11~12","r2":"53","s2":"11~12"}, {"r1":"62~63","s1":"11~12","r2":"64","s2":"10~11"}, {"r1":"72~73","s1":"11~12","r2":"74","s2":"11~12"}, {"r1":"82","s1":"8~10","r2":"84","s2":"9~10"}, {"r1":"87","s1":"6~8","r2":"89","s2":"5~7"} ],
        1440: [ {"r1":"52~53","s1":"11","r2":"53~54","s2":"10~11"}, {"r1":"63","s1":"10~11","r2":"65","s2":"10~11"}, {"r1":"73","s1":"10~11","r2":"75","s2":"10~11"}, {"r1":"83","s1":"8~10","r2":"84~85","s2":"7~9"}, {"r1":"88","s1":"5~7","r2":"89","s2":"5~7"} ],
        1490: [ {"r1":"51~53","s1":"10~11","r2":"53","s2":"9~10"}, {"r1":"63","s1":"9~10","r2":"64~65","s2":"9~10"}, {"r1":"73","s1":"9~10","r2":"74","s2":"9~10"}, {"r1":"83","s1":"8~10","r2":"84","s2":"7~9"}, {"r1":"88","s1":"5~8","r2":"89","s2":"5~7"} ],
        1540: [ {"r1":"53~54","s1":"9~10","r2":"55","s2":"9"}, {"r1":"65","s1":"9~10","r2":"66","s2":"9"}, {"r1":"74","s1":"9~10","r2":"76","s2":"9"}, {"r1":"84","s1":"7~8","r2":"86","s2":"6~8"}, {"r1":"89","s1":"4~6","r2":"90~91","s2":"4~6"} ]
    },
    "1004": {
        1340: [ {"r1":"53","s1":"10","r2":"54","s2":"9-10"}, {"r1":"64","s1":"10","r2":"66","s2":"9-10"}, {"r1":"74","s1":"9-10","r2":"76","s2":"9-10"}, {"r1":"84","s1":"7-9","r2":"86","s2":"6-8"}, {"r1":"89","s1":"3-6","r2":"91","s2":"3-5"} ],
        1390: [ {"r1":"52","s1":"9","r2":"52-53","s2":"8"}, {"r1":"62-63","s1":"8-9","r2":"64","s2":"8"}, {"r1":"72","s1":"8-9","r2":"74","s2":"8"}, {"r1":"82","s1":"6-8","r2":"84","s2":"6-8"}, {"r1":"87","s1":"4-6","r2":"89","s2":"4-6"} ],
        1440: [ {"r1":"51-52","s1":"8","r2":"53","s2":"7-8"}, {"r1":"63","s1":"8","r2":"65","s2":"7-8"}, {"r1":"73","s1":"8","r2":"75","s2":"7-8"}, {"r1":"83","s1":"6-8","r2":"85","s2":"6-8"}, {"r1":"88","s1":"4-6","r2":"90","s2":"4-6"} ],
        1490: [ {"r1":"52-53","s1":"7-8","r2":"53","s2":"7-8"}, {"r1":"63","s1":"7-8","r2":"65","s2":"7-8"}, {"r1":"73-74","s1":"7-8","r2":"75","s2":"6-7"}, {"r1":"83","s1":"6-7","r2":"85","s2":"5-7"}, {"r1":"88","s1":"4-6","r2":"89","s2":"3-5"} ],
        1540: [ {"r1":"53-54","s1":"6-7","r2":"55","s2":"6-7"}, {"r1":"65","s1":"6-7","r2":"67","s2":"6-7"}, {"r1":"75","s1":"6-7","r2":"77","s2":"6-7"}, {"r1":"85","s1":"5-7","r2":"86","s2":"4-6"}, {"r1":"89","s1":"3-5","r2":"91","s2":"3-4"} ]
    },
    "1005": {
        1340: [ {"r1":"55","s1":"20","r2":"55","s2":"20"}, {"r1":"66","s1":"18~19","r2":"66","s2":"18~19"}, {"r1":"76","s1":"17~18","r2":"74~76","s2":"17~19"}, {"r1":"85","s1":"10~11","r2":"85~86","s2":"10~11"}, {"r1":"90","s1":"5~6","r2":"90","s2":"5~7"} ],
        1390: [ {"r1":"53","s1":"19~20","r2":"53","s2":"19~20"}, {"r1":"64","s1":"18","r2":"64","s2":"18~19"}, {"r1":"74","s1":"18","r2":"74","s2":"18~19"}, {"r1":"83","s1":"11~12","r2":"84","s2":"12~13"}, {"r1":"88~89","s1":"7~8","r2":"89","s2":"6~8"} ],
        1440: [ {"r1":"53~54","s1":"19~20","r2":"54","s2":"19~20"}, {"r1":"65","s1":"17~18","r2":"65","s2":"17~18"}, {"r1":"75","s1":"17~18","r2":"75","s2":"17~18"}, {"r1":"84","s1":"10~11","r2":"85","s2":"11~12"}, {"r1":"89","s1":"6~8","r2":"89","s2":"5~8"} ],
        1490: [ {"r1":"53~54","s1":"18~19","r2":"53~54","s2":"17~20"}, {"r1":"64","s1":"16~18","r2":"65","s2":"16~18"}, {"r1":"74","s1":"15~18","r2":"75","s2":"16~18"}, {"r1":"84","s1":"11~12","r2":"84~85","s2":"11~12"}, {"r1":"89","s1":"6~7","r2":"89","s2":"7~8"} ],
        1540: [ {"r1":"55","s1":"15~17","r2":"55","s2":"14~18"}, {"r1":"66~67","s1":"14~17","r2":"66~67","s2":"14~18"}, {"r1":"76","s1":"14~16","r2":"76","s2":"13~17"}, {"r1":"86","s1":"9~11","r2":"86","s2":"9~11"}, {"r1":"91","s1":"5~6","r2":"91","s2":"6~7"} ]
    },
    "1006": {
        1340: [ {"r1":"54","s1":"20","r2":"53~54","s2":"20"}, {"r1":"65","s1":"17","r2":"65","s2":"17~18"}, {"r1":"75","s1":"16~17","r2":"75","s2":"17~18"}, {"r1":"85","s1":"9~10","r2":"85","s2":"11~12"}, {"r1":"89~90","s1":"4~6","r2":"89","s2":"6~7"} ],
        1390: [ {"r1":"52~53","s1":"19~20","r2":"51~52","s2":"19~20"}, {"r1":"63","s1":"17~18","r2":"63","s2":"17~19"}, {"r1":"73","s1":"17~18","r2":"73","s2":"17~18"}, {"r1":"83","s1":"10~12","r2":"83","s2":"12~13"}, {"r1":"88","s1":"7","r2":"88","s2":"6~8"} ],
        1440: [ {"r1":"53","s1":"18~20","r2":"53~55","s2":"18~19"}, {"r1":"64","s1":"16~18","r2":"64","s2":"17~18"}, {"r1":"74","s1":"17","r2":"74","s2":"16~18"}, {"r1":"84","s1":"10~11","r2":"84","s2":"11~12"}, {"r1":"89","s1":"6~7","r2":"89","s2":"6~8"} ],
        1490: [ {"r1":"53","s1":"17~19","r2":"52","s2":"17~18"}, {"r1":"64","s1":"15~17","r2":"64","s2":"16~18"}, {"r1":"74","s1":"15~17","r2":"74","s2":"16~17"}, {"r1":"84","s1":"10~12","r2":"83","s2":"12~13"}, {"r1":"89","s1":"6~7","r2":"88","s2":"6~8"} ],
        1540: [ {"r1":"54","s1":"15~17","r2":"64","s2":"15~17"}, {"r1":"65~66","s1":"14~16","r2":"65","s2":"14~15"}, {"r1":"75","s1":"14~16","r2":"75","s2":"14~17"}, {"r1":"85","s1":"10~11","r2":"85","s2":"10~11"}, {"r1":"90","s1":"5~7","r2":"90","s2":"5~8"} ]
    },
    "1008": {
        1340: [ {"r1":"53~54","s1":"8","r2":"55","s2":"8"}, {"r1":"65","s1":"8","r2":"66","s2":"7~8"}, {"r1":"75","s1":"8","r2":"76","s2":"7~8"}, {"r1":"85","s1":"5~8","r2":"86","s2":"5~7"}, {"r1":"89","s1":"3~5","r2":"90","s2":"3~5"} ],
        1390: [ {"r1":"52","s1":"7","r2":"53","s2":"7"}, {"r1":"63","s1":"7","r2":"64","s2":"7"}, {"r1":"73","s1":"6~7","r2":"74","s2":"6~7"}, {"r1":"83","s1":"5~7","r2":"84","s2":"5~7"}, {"r1":"88","s1":"4~5","r2":"89","s2":"2~5"} ],
        1440: [ {"r1":"52~53","s1":"6","r2":"54","s2":"6"}, {"r1":"64","s1":"6","r2":"65","s2":"6"}, {"r1":"74","s1":"6","r2":"75","s2":"5~6"}, {"r1":"83","s1":"4~6","r2":"85","s2":"4~6"}, {"r1":"88","s1":"3~5","r2":"89","s2":"2~5"} ],
        1490: [ {"r1":"52","s1":"5~6","r2":"54","s2":"5~6"}, {"r1":"64","s1":"5~6","r2":"65","s2":"5~6"}, {"r1":"74","s1":"5~6","r2":"75","s2":"5~6"}, {"r1":"83","s1":"5~6","r2":"85","s2":"4~5"}, {"r1":"88","s1":"3~5","r2":"89","s2":"3~5"} ],
        1540: [ {"r1":"54","s1":"5","r2":"55","s2":"5"}, {"r1":"65","s1":"5","r2":"67","s2":"5"}, {"r1":"75","s1":"5","r2":"76","s2":"5"}, {"r1":"85","s1":"4~5","r2":"86","s2":"3~5"}, {"r1":"89~90","s1":"2~5","r2":"91","s2":"2~4"} ]
    },
    "1010": {
        1340: [ {"r1":"57~58","s1":"9~10","r2":"56","s2":"8~9"}, {"r1":"68","s1":"9~10","r2":"66~67","s2":"8"}, {"r1":"77~78","s1":"8~10","r2":"77","s2":"8~9"}, {"r1":"87","s1":"5~8","r2":"86","s2":"5~7"}, {"r1":"92","s1":"2~4","r2":"91","s2":"3~5"} ],
        1390: [ {"r1":"54~55","s1":"8~9","r2":"54~55","s2":"7~8"}, {"r1":"66","s1":"8~9","r2":"65","s2":"7~8"}, {"r1":"76","s1":"8~9","r2":"75","s2":"6~8"}, {"r1":"85~86","s1":"6~8","r2":"85","s2":"5~6"}, {"r1":"90~91","s1":"3~5","r2":"89","s2":"3~5"} ],
        1440: [ {"r1":"56","s1":"8","r2":"55","s2":"7"}, {"r1":"67","s1":"7~8","r2":"66~67","s2":"6~7"}, {"r1":"77","s1":"7~9","r2":"76","s2":"6~7"}, {"r1":"86","s1":"5~7","r2":"86","s2":"4~5"}, {"r1":"91","s1":"3~5","r2":"91","s2":"3~5"} ],
        1490: [ {"r1":"56","s1":"7","r2":"55","s2":"6"}, {"r1":"67","s1":"6~8","r2":"66~67","s2":"5~6"}, {"r1":"77","s1":"6~8","r2":"76","s2":"5~6"}, {"r1":"86","s1":"5~6","r2":"86","s2":"4~5"}, {"r1":"91~92","s1":"3~5","r2":"91","s2":"2~5"} ],
        1540: [ {"r1":"57~59","s1":"6","r2":"57~58","s2":"5~6"}, {"r1":"69","s1":"6~7","r2":"68","s2":"5~6"}, {"r1":"78","s1":"6~7","r2":"78","s2":"5~6"}, {"r1":"88~89","s1":"3~5","r2":"87~88","s2":"4~5"}, {"r1":"93","s1":"3","r2":"92","s2":"2~4"} ]
    }
}

def format_rssi_display(text):
    if not text: return "-"
    s = str(text).strip()
    if s.startswith("-"): return s
    if "~" in s:
        parts = [p.strip() for p in s.split("~")]
        return " ~ ".join([p if p.startswith("-") else f"-{p}" for p in parts])
    elif "-" in s and not s.startswith("-"):
        parts = [p.strip() for p in s.split("-")]
        return " ~ ".join([p if p.startswith("-") else f"-{p}" for p in parts])
    return f"-{s}"

def parse_mid_value(str_val, is_rssi=False):
    if not str_val: return 0.0
    clean = str(str_val).replace("~", " ").replace("-", " ")
    parts = [abs(float(v)) for v in clean.split() if v.replace(".", "", 1).isdigit()]
    if not parts: return 0.0
    avg = sum(parts) / len(parts)
    if is_rssi:
        avg = -abs(avg)
    return avg

# Process dataset
raw_dataset = []
for dut in dut_ids:
    for fspec in freq_specs:
        freq = fspec["freq"]
        tx = fspec["tx"]
        base_loss = fspec["base_loss"]
        readings = image_readings[dut][freq]
        for idx, atten in enumerate(atten_steps):
            total_loss = base_loss + atten
            theo_rssi = round(tx - total_loss, 1)
            row = readings[idx]
            
            r1_disp = format_rssi_display(row["r1"])
            r2_disp = format_rssi_display(row["r2"])
            r1_val = parse_mid_value(row["r1"], is_rssi=True)
            r2_val = parse_mid_value(row["r2"], is_rssi=True)
            s1_val = parse_mid_value(row["s1"], is_rssi=False)
            s2_val = parse_mid_value(row["s2"], is_rssi=False)
            
            delta1 = round(r1_val - theo_rssi, 2)
            delta2 = round(r2_val - theo_rssi, 2)
            
            raw_dataset.append({
                "dut": dut,
                "freq": freq,
                "tx": tx,
                "base_loss": base_loss,
                "atten": atten,
                "total_loss": total_loss,
                "theo_rssi": theo_rssi,
                "r1_disp": r1_disp,
                "r1_val": r1_val,
                "delta1": delta1,
                "s1_disp": row["s1"],
                "s1_val": s1_val,
                "r2_disp": r2_disp,
                "r2_val": r2_val,
                "delta2": delta2,
                "s2_disp": row["s2"],
                "s2_val": s2_val
            })

print(f"Dataset generated with {len(raw_dataset)} rows.")

# Generate Charts
# Colors for DUTs
dut_colors = {
    "1001": "#1f77b4", # Blue
    "1002": "#2ca02c", # Green
    "1004": "#ff7f0e", # Orange
    "1005": "#9467bd", # Purple
    "1006": "#e377c2", # Pink
    "1008": "#17becf", # Cyan
    "1010": "#d62728"  # Red
}

# 1. Summary SNR Chart (SNR vs Theoretical Input RSSI) for 1340MHz and 1440MHz
for freq in [1340, 1390, 1440, 1490, 1540]:
    plt.figure(figsize=(10, 5.5), dpi=300)
    # Theoretical RSSI for x-axis
    theo_rssis = [round(next(f["tx"] for f in freq_specs if f["freq"] == freq) - (next(f["base_loss"] for f in freq_specs if f["freq"] == freq) + a), 1) for a in atten_steps]
    
    for dut in dut_ids:
        dut_rows = [r for r in raw_dataset if r["dut"] == dut and r["freq"] == freq]
        snr_vals = [r["s1_val"] for r in dut_rows]
        plt.plot(theo_rssis, snr_vals, marker='o', linewidth=2, label=f'ID: {dut}', color=dut_colors[dut])
        
    plt.title(f"{freq} MHz SNR 隨理論輸入 RSSI 衰減特徵曲線", fontsize=14, fontweight='bold', pad=12)
    plt.xlabel("理論輸入信號強度 (Theoretical RSSI, dBm)", fontsize=12, labelpad=8)
    plt.ylabel("實測解調訊噪比 SNR (dB)", fontsize=12, labelpad=8)
    plt.grid(True, linestyle="--", alpha=0.6)
    
    # Annotate sensitivity thresholds (Waveforms)
    plt.axhline(y=4, color='#dc2626', linestyle=':', alpha=0.7, label='控制門檻 (4 dB)')
    plt.axhline(y=6, color='#ea580c', linestyle=':', alpha=0.7, label='WF1: BPSK (6 dB)')
    plt.axhline(y=9, color='#0284c7', linestyle=':', alpha=0.7, label='WF2: QPSK 1/2 (9 dB)')
    plt.axhline(y=13, color='#8b5cf6', linestyle=':', alpha=0.7, label='WF3: QPSK 2/3 (13 dB)')
    plt.axhline(y=16, color='#0d9488', linestyle=':', alpha=0.7, label='WF4: 16QAM 1/2 (16 dB)')
    plt.axhline(y=20, color='#475569', linestyle=':', alpha=0.7, label='WF5: 16QAM 2/3 (20 dB)')
    
    plt.legend(loc="upper right", frameon=True, shadow=True, fontsize=8, ncol=2)
    plt.ylim(-1, 24)
    # Set explicitly string labels for x-ticks to not show Attenuation 
    plt.xticks(theo_rssis, [f"{v} dBm" for v in theo_rssis])
    plt.tight_layout()
    chart_path = os.path.join(CHARTS_DIR, f"snr_vs_rssi_{freq}mhz.png")
    plt.savefig(chart_path)
    plt.close()

# 2. Linearity & Delta Charts for 1340 and 1440 MHz
for freq in [1340, 1440]:
    # RSSI Linearity
    plt.figure(figsize=(10, 5.5), dpi=300)
    theo_rssis = [round(next(f["tx"] for f in freq_specs if f["freq"] == freq) - (next(f["base_loss"] for f in freq_specs if f["freq"] == freq) + a), 1) for a in atten_steps]
    plt.plot(theo_rssis, theo_rssis, 'k--', linewidth=2.5, label='理論基準值 (Ideal Linear)')
    
    for dut in dut_ids:
        dut_rows = [r for r in raw_dataset if r["dut"] == dut and r["freq"] == freq]
        r1_vals = [r["r1_val"] for r in dut_rows]
        plt.plot(theo_rssis, r1_vals, marker='s', markersize=6, linewidth=1.8, label=f'ID: {dut}', color=dut_colors[dut])
        
    plt.title(f"{freq} MHz 接收機 RSSI 實測值 vs 理論輸入強度線性圖", fontsize=14, fontweight='bold', pad=12)
    plt.xlabel("理論輸入信號強度 (Theoretical RSSI, dBm)", fontsize=12, labelpad=8)
    plt.ylabel("實測回報 RSSI (dBm)", fontsize=12, labelpad=8)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend(loc="upper left", frameon=True, shadow=True, fontsize=10)
    plt.ylim(-96, -50)
    plt.yticks(np.arange(-95, -45, 5))
    plt.xticks(theo_rssis, [f"{v} dBm" for v in theo_rssis])
    plt.tight_layout()
    chart_path = os.path.join(CHARTS_DIR, f"rssi_linearity_{freq}mhz.png")
    plt.savefig(chart_path)
    plt.close()

    # Delta Linearity
    plt.figure(figsize=(10, 5.5), dpi=300)
    for dut in dut_ids:
        dut_rows = [r for r in raw_dataset if r["dut"] == dut and r["freq"] == freq]
        delta_vals = [r["delta1"] for r in dut_rows]
        plt.plot(theo_rssis, delta_vals, marker='^', markersize=6, linewidth=1.8, label=f'ID: {dut}', color=dut_colors[dut])
        
    plt.title(f"{freq} MHz RSSI 偏差值 Delta (實測 - 理論) 分布圖", fontsize=14, fontweight='bold', pad=12)
    plt.xlabel("理論輸入信號強度 (Theoretical RSSI, dBm)", fontsize=12, labelpad=8)
    plt.ylabel("RSSI 偏差值 Delta (dB)", fontsize=12, labelpad=8)
    plt.axhline(y=0, color='black', linestyle='-', alpha=0.4)
    plt.axhline(y=1.0, color='green', linestyle=':', alpha=0.7, label='±1.0 dB 理想誤差帶')
    plt.axhline(y=-1.0, color='green', linestyle=':', alpha=0.7)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend(loc="upper left", frameon=True, shadow=True, fontsize=10)
    plt.xticks(theo_rssis, [f"{v} dBm" for v in theo_rssis])
    plt.tight_layout()
    chart_path = os.path.join(CHARTS_DIR, f"rssi_delta_{freq}mhz.png")
    plt.savefig(chart_path)
    plt.close()

# 3. Overall SNR Group Comparison Chart (All frequencies averaged)
plt.figure(figsize=(10, 5.5), dpi=300)
for dut in dut_ids:
    avg_snrs = []
    for atten in atten_steps:
        snr_list = [r["s1_val"] for r in raw_dataset if r["dut"] == dut and r["atten"] == atten]
        avg_snrs.append(sum(snr_list) / len(snr_list))
    plt.plot(atten_steps, avg_snrs, marker='o', linewidth=2.2, label=f'ID: {dut}', color=dut_colors[dut])

plt.title("7 台受測機台全頻段平均 SNR 衰減特徵總對比 (個體群組分析)", fontsize=14, fontweight='bold', pad=12)
plt.xlabel("可調衰減器設定 Attenuation (dB)", fontsize=12, labelpad=8)
plt.ylabel("全頻段平均實測 SNR (dB)", fontsize=12, labelpad=8)
plt.grid(True, linestyle="--", alpha=0.6)
plt.axhspan(15, 21, color='purple', alpha=0.1, label='高 SNR 群組 (1001, 1005, 1006)')
plt.axhspan(0, 14, color='orange', alpha=0.1, label='標準/個體差異群組 (1002, 1004, 1008, 1010)')
plt.legend(loc="upper right", frameon=True, shadow=True, fontsize=10)
plt.xticks(atten_steps, [f"{a} dB" for a in atten_steps])
plt.tight_layout()
chart_path = os.path.join(CHARTS_DIR, "snr_overall_group_comparison.png")
plt.savefig(chart_path)
plt.close()

print("All charts generated successfully.")
