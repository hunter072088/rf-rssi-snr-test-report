import re

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Remove specific texts
html = html.replace('，說明接收晶片 LNA/AGC 初始分段增益對應準確', '')
html = html.replace('，證實 H2-1500 內部雙天線射頻前端通道高度對稱，硬體走線與匹配網路無明顯不平衡', '')
html = html.replace('，顯示系統在底層信號處理或前端硬體上可能有潛在變異，尚待釐清', '')

# Remove 4th block "軟韌體評估與後續行動"
block_regex = r'<div class="p-4 rounded-lg bg-slate-50 border border-slate-200">\s*<div class="flex items-center gap-2 font-semibold text-slate-800 mb-1\.5">\s*<span class="w-6 h-6 rounded-full bg-purple-100 text-purple-700 flex items-center justify-center text-xs font-bold">4</span>\s*軟韌體評估與後續行動\s*</div>\s*<p class="text-xs text-slate-600 leading-relaxed">[^<]*</p>\s*</div>'
html = re.sub(block_regex, '', html)

# Remove "存檔" download buttons
download_btn_regex = r'<button onclick="downloadChart\([^)]+\)"[^>]*>.*?存檔</button>'
html = re.sub(download_btn_regex, '', html)

# Hide WF3~5 by default
wf3_regex = r"label:\s*'WF3: QPSK 2/3 \(13 dB\)',\s*data: Array\(attenSteps.length\).fill\(13\),"
html = re.sub(wf3_regex, r"label: 'WF3: QPSK 2/3 (13 dB)',\n                    hidden: true,\n                    data: Array(attenSteps.length).fill(13),", html)

wf4_regex = r"label:\s*'WF4: 16QAM 1/2 \(16 dB\)',\s*data: Array\(attenSteps.length\).fill\(16\),"
html = re.sub(wf4_regex, r"label: 'WF4: 16QAM 1/2 (16 dB)',\n                    hidden: true,\n                    data: Array(attenSteps.length).fill(16),", html)

wf5_regex = r"label:\s*'WF5: 16QAM 2/3 \(20 dB\)',\s*data: Array\(attenSteps.length\).fill\(20\),"
html = re.sub(wf5_regex, r"label: 'WF5: 16QAM 2/3 (20 dB)',\n                    hidden: true,\n                    data: Array(attenSteps.length).fill(20),", html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)


# 2. Update build_word_report.py
with open('build_word_report.py', 'r', encoding='utf-8') as f:
    py_code = f.read()

py_code = py_code.replace('，說明接收晶片 LNA/AGC 初始分段增益對應準確', '')
py_code = py_code.replace('，證實內部雙天線射頻前端通道高度對稱，硬體走線與匹配網路無明顯不平衡', '')
py_code = py_code.replace('，顯示系統在底層信號處理或前端硬體上可能有潛在變異，尚待釐清', '')

# Remove 4th block logic in Python (lines 62-65 typically)
py_block_regex = r"p4_head = doc\.add_paragraph\(\)\s*p4_head\.add_run\('4\. 軟韌體評估與後續行動'\)\.bold = True\s*p4 = doc\.add_paragraph\(\)\s*p4\.add_run\('基於上述 SNR 的個體差異，建議交由軟韌體團隊進一步評估 AGC 增益表配置或底噪補償演算法。目前數據尚不足以斷定為單一硬體或軟體問題，需軟韌體團隊與硬體部門協同會診，以確保量產機台品質之一致性。'\)"
py_code = re.sub(py_block_regex, '', py_code)

with open('build_word_report.py', 'w', encoding='utf-8') as f:
    f.write(py_code)

print("Text and UI modifications applied.")
