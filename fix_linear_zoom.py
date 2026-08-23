import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Chart Configurations to use linear x-axis
scales_linear_x = r'''scales: {
                        x: { type: 'linear', title: { display: true, text: '理論輸入強度 (Theoretical RSSI, dBm)', font: { size: 11 } } },'''
snr_scales_linear_x = r'''scales: {
                        x: { type: 'linear', title: { display: true, text: '理論輸入強度 (Theoretical RSSI, dBm)', font: { size: 12, weight: 'bold' } } },'''

# Replace in linearityChart
html = re.sub(r"x: { title: { display: true, text: '理論輸入強度 \(Theoretical RSSI, dBm\)', font: { size: 11 } } },", 
              r"x: { type: 'linear', title: { display: true, text: '理論輸入強度 (Theoretical RSSI, dBm)', font: { size: 11 } } },", html)
# Replace in deltaChart
html = re.sub(r"x: { title: { display: true, text: '理論輸入強度 \(Theoretical RSSI, dBm\)', font: { size: 11 } } },", 
              r"x: { type: 'linear', title: { display: true, text: '理論輸入強度 (Theoretical RSSI, dBm)', font: { size: 11 } } },", html)
# Replace in snrChart
html = re.sub(r"x: { title: { display: true, text: '理論輸入強度 \(Theoretical RSSI, dBm\)', font: { size: 12, weight: 'bold' } } },", 
              r"x: { type: 'linear', title: { display: true, text: '理論輸入強度 (Theoretical RSSI, dBm)', font: { size: 12, weight: 'bold' } } },", html)

# 2. Update updateCharts() to pass {x, y} pairs
old_update_charts = r"""            const theoRssiValues = attenSteps.map(atten => {
                const totalLoss = fSpec.loss \+ atten;
                return Number\(\(fSpec.tx - totalLoss\).toFixed\(1\)\);
            });"""

new_update_charts = r"""            const theoRssiValues = attenSteps.map(atten => {
                const totalLoss = fSpec.loss + atten;
                return Number((fSpec.tx - totalLoss).toFixed(1));
            });
            // We use theoRssiValues as X coordinates for a linear scale now
            // xLabels array is no longer strictly needed for the scale, but we can set it to empty
"""
html = re.sub(old_update_charts, new_update_charts, html)

# Fix dataset generation to use {x, y}
old_data_theo = r"data: theoRssiValues,"
new_data_theo = r"data: theoRssiValues.map(v => ({x: v, y: v})),"
html = re.sub(old_data_theo, new_data_theo, html)

old_data_snr_lines = r"data: Array\(attenSteps.length\).fill\((\d+)\),"
new_data_snr_lines = r"data: theoRssiValues.map(v => ({x: v, y: \1})),"
html = re.sub(old_data_snr_lines, new_data_snr_lines, html)

old_dut_loop = r"""                const rssiVals = attenSteps\.map\(step => {
                    const row = dutData\.find\(r => r\.atten === step\);
                    return row \? \(isAnt1 \? row\.r1Val : row\.r2Val\) : null;
                }\);

                const deltaVals = attenSteps\.map\(step => {
                    const row = dutData\.find\(r => r\.atten === step\);
                    return row \? \(isAnt1 \? row\.delta1 : row\.delta2\) : null;
                }\);

                const snrVals = attenSteps\.map\(step => {
                    const row = dutData\.find\(r => r\.atten === step\);
                    return row \? \(isAnt1 \? row\.s1Val : row\.s2Val\) : null;
                }\);"""

new_dut_loop = r"""                const rssiVals = attenSteps.map((step, idx) => {
                    const row = dutData.find(r => r.atten === step);
                    const val = row ? (isAnt1 ? row.r1Val : row.r2Val) : null;
                    return { x: theoRssiValues[idx], y: val };
                });

                const deltaVals = attenSteps.map((step, idx) => {
                    const row = dutData.find(r => r.atten === step);
                    const val = row ? (isAnt1 ? row.delta1 : row.delta2) : null;
                    return { x: theoRssiValues[idx], y: val };
                });

                const snrVals = attenSteps.map((step, idx) => {
                    const row = dutData.find(r => r.atten === step);
                    const val = row ? (isAnt1 ? row.s1Val : row.s2Val) : null;
                    return { x: theoRssiValues[idx], y: val };
                });"""
html = re.sub(old_dut_loop, new_dut_loop, html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated to Linear X-Axis for accurate zooming.")
