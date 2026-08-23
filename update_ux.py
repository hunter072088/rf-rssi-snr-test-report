import re
import os

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Chart 1 Header
ch1_old = '<span class="text-xs text-purple-700 bg-purple-50 px-2 py-1 rounded font-semibold">滑鼠懸停顯示數值 / 滾輪縮放</span>'
ch1_new = '''<div class="flex items-center gap-2">
                            <span class="text-[10px] text-slate-500 hidden sm:inline-block">可拖曳平移 / 滾輪縮放</span>
                            <button onclick="resetSpecificZoom('snrChart')" class="text-xs bg-slate-100 hover:bg-slate-200 text-slate-700 px-2.5 py-1 rounded border border-slate-300 transition shadow-sm flex items-center gap-1" title="重設縮放區間"><i class="fa-solid fa-expand"></i> 復歸</button>
                            <button onclick="downloadChart('snrChart')" class="text-xs bg-blue-50 hover:bg-blue-100 text-blue-700 px-2.5 py-1 rounded border border-blue-200 transition shadow-sm flex items-center gap-1" title="下載圖表"><i class="fa-solid fa-download"></i> 存檔</button>
                        </div>'''
content = content.replace(ch1_old, ch1_new)

# 2. Update Chart 2 Header
ch2_old = '<span class="text-xs text-blue-700 bg-blue-50 px-2 py-1 rounded font-semibold">滾輪縮放</span>'
ch2_new = '''<div class="flex items-center gap-2">
                            <button onclick="resetSpecificZoom('linearityChart')" class="text-xs bg-slate-100 hover:bg-slate-200 text-slate-700 px-2.5 py-1 rounded border border-slate-300 transition shadow-sm flex items-center gap-1" title="重設縮放區間"><i class="fa-solid fa-expand"></i> 復歸</button>
                            <button onclick="downloadChart('linearityChart')" class="text-xs bg-blue-50 hover:bg-blue-100 text-blue-700 px-2.5 py-1 rounded border border-blue-200 transition shadow-sm flex items-center gap-1" title="下載圖表"><i class="fa-solid fa-download"></i> 存檔</button>
                        </div>'''
content = content.replace(ch2_old, ch2_new)

# 3. Update Chart 3 Header
ch3_old = '<span class="text-xs text-emerald-700 bg-emerald-50 px-2 py-1 rounded font-semibold">滾輪縮放</span>'
ch3_new = '''<div class="flex items-center gap-2">
                            <button onclick="resetSpecificZoom('deltaChart')" class="text-xs bg-slate-100 hover:bg-slate-200 text-slate-700 px-2.5 py-1 rounded border border-slate-300 transition shadow-sm flex items-center gap-1" title="重設縮放區間"><i class="fa-solid fa-expand"></i> 復歸</button>
                            <button onclick="downloadChart('deltaChart')" class="text-xs bg-blue-50 hover:bg-blue-100 text-blue-700 px-2.5 py-1 rounded border border-blue-200 transition shadow-sm flex items-center gap-1" title="下載圖表"><i class="fa-solid fa-download"></i> 存檔</button>
                        </div>'''
content = content.replace(ch3_old, ch3_new)

# 4. Update Zoom Limits and Pan Config
zoom_old = '''zoom: {
                    zoom: {
                        wheel: {
                            enabled: true,
                        },
                        pinch: {
                            enabled: true
                        },
                        mode: 'xy',
                    },
                    pan: {
                        enabled: true,
                        mode: 'xy',
                    }
                }'''
zoom_new = '''zoom: {
                    limits: {
                        x: {min: 'original', max: 'original'},
                        y: {min: 'original', max: 'original'}
                    },
                    zoom: {
                        wheel: { enabled: true, speed: 0.1 },
                        pinch: { enabled: true },
                        mode: 'xy',
                    },
                    pan: {
                        enabled: true,
                        mode: 'xy',
                        threshold: 10
                    }
                }'''
content = content.replace(zoom_old, zoom_new)

# 5. Inject background color plugin & new functions
script_start = 'let linearityChart, deltaChart, snrChart;'
new_script = '''let linearityChart, deltaChart, snrChart;

        // Custom plugin to ensure white background when saving charts
        Chart.register({
            id: 'customCanvasBackgroundColor',
            beforeDraw: (chart, args, options) => {
                const {ctx} = chart;
                ctx.save();
                ctx.globalCompositeOperation = 'destination-over';
                ctx.fillStyle = options.color || '#ffffff';
                ctx.fillRect(0, 0, chart.width, chart.height);
                ctx.restore();
            }
        });

        function resetSpecificZoom(chartId) {
            if (chartId === 'snrChart' && snrChart) snrChart.resetZoom();
            if (chartId === 'linearityChart' && linearityChart) linearityChart.resetZoom();
            if (chartId === 'deltaChart' && deltaChart) deltaChart.resetZoom();
        }

        function downloadChart(chartId) {
            const canvas = document.getElementById(chartId);
            if (!canvas) return;
            const link = document.createElement('a');
            link.download = chartId + '_' + Date.now() + '.png';
            link.href = canvas.toDataURL('image/png', 1.0);
            link.click();
        }
'''
content = content.replace(script_start, new_script)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Modifications applied.")
