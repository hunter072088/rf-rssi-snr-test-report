
        // RAW MEASUREMENT DATA
        const rawDataset = [];
        const dutIDs = ["1001", "1002", "1004", "1005", "1006", "1008", "1010"];
        const freqSpecs = [
            { freq: 1340, tx: 33.6, loss: 90.5 },
            { freq: 1390, tx: 33.7, loss: 90.5 },
            { freq: 1440, tx: 34.5, loss: 90.5 },
            { freq: 1490, tx: 34.8, loss: 90.6 },
            { freq: 1540, tx: 35.7, loss: 91.0 }
        ];
        const attenSteps = [0, 10, 20, 30, 35];

        const imageReadings = {
            "1001": {
                1340: [ {r1:"55",s1:"19",r2:"56~58",s2:"18~19"}, {r1:"67",s1:"17",r2:"68",s2:"16~17"}, {r1:"76",s1:"16",r2:"77",s2:"15~16"}, {r1:"86",s1:"8~9",r2:"87",s2:"8~9"}, {r1:"91",s1:"4~5",r2:"92",s2:"2~4"} ],
                1390: [ {r1:"54~55",s1:"19~20",r2:"55",s2:"18~19"}, {r1:"65",s1:"17~18",r2:"66",s2:"16~17"}, {r1:"75",s1:"17~18",r2:"76",s2:"16~17"}, {r1:"85",s1:"9~10",r2:"86",s2:"9~10"}, {r1:"89",s1:"5~6",r2:"90~91",s2:"4~5"} ],
                1440: [ {r1:"54~55",s1:"19~20",r2:"56",s2:"18~20"}, {r1:"66",s1:"17~18",r2:"67~68",s2:"17~18"}, {r1:"76",s1:"17~18",r2:"77",s2:"15~17"}, {r1:"85~86",s1:"9~10",r2:"86~87",s2:"7~9"}, {r1:"90",s1:"4~5",r2:"92",s2:"3~5"} ],
                1490: [ {r1:"54~55",s1:"19~20",r2:"56",s2:"18~19"}, {r1:"66",s1:"16~18",r2:"67",s2:"16~18"}, {r1:"76",s1:"16~18",r2:"77",s2:"15~17"}, {r1:"86",s1:"9~11",r2:"86~87",s2:"8~9"}, {r1:"90~91",s1:"5",r2:"92",s2:"3~5"} ],
                1540: [ {r1:"56~57",s1:"19~20",r2:"57~60",s2:"17~18"}, {r1:"68",s1:"17~18",r2:"69",s2:"16~17"}, {r1:"77",s1:"16~17",r2:"79",s2:"14~15"}, {r1:"87",s1:"8~9",r2:"88",s2:"7~8"}, {r1:"92",s1:"3~4",r2:"93",s2:"3~4"} ]
            },
            "1002": {
                1340: [ {r1:"53",s1:"14",r2:"55",s2:"12~13"}, {r1:"64",s1:"12~13",r2:"66",s2:"12~13"}, {r1:"74",s1:"13~14",r2:"76",s2:"11~13"}, {r1:"83~84",s1:"8~10",r2:"85~86",s2:"8~10"}, {r1:"89",s1:"5~7",r2:"90~91",s2:"5~6"} ],
                1390: [ {r1:"51~52",s1:"11~12",r2:"53",s2:"11~12"}, {r1:"62~63",s1:"11~12",r2:"64",s2:"10~11"}, {r1:"72~73",s1:"11~12",r2:"74",s2:"11~12"}, {r1:"82",s1:"8~10",r2:"84",s2:"9~10"}, {r1:"87",s1:"6~8",r2:"89",s2:"5~7"} ],
                1440: [ {r1:"52~53",s1:"11",r2:"53~54",s2:"10~11"}, {r1:"63",s1:"10~11",r2:"65",s2:"10~11"}, {r1:"73",s1:"10~11",r2:"75",s2:"10~11"}, {r1:"83",s1:"8~10",r2:"84~85",s2:"7~9"}, {r1:"88",s1:"5~7",r2:"89",s2:"5~7"} ],
                1490: [ {r1:"51~53",s1:"10~11",r2:"53",s2:"9~10"}, {r1:"63",s1:"9~10",r2:"64~65",s2:"9~10"}, {r1:"73",s1:"9~10",r2:"74",s2:"9~10"}, {r1:"83",s1:"8~10",r2:"84",s2:"7~9"}, {r1:"88",s1:"5~8",r2:"89",s2:"5~7"} ],
                1540: [ {r1:"53~54",s1:"9~10",r2:"55",s2:"9"}, {r1:"65",s1:"9~10",r2:"66",s2:"9"}, {r1:"74",s1:"9~10",r2:"76",s2:"9"}, {r1:"84",s1:"7~8",r2:"86",s2:"6~8"}, {r1:"89",s1:"4~6",r2:"90~91",s2:"4~6"} ]
            },
            "1004": {
                1340: [ {r1:"53",s1:"10",r2:"54",s2:"9-10"}, {r1:"64",s1:"10",r2:"66",s2:"9-10"}, {r1:"74",s1:"9-10",r2:"76",s2:"9-10"}, {r1:"84",s1:"7-9",r2:"86",s2:"6-8"}, {r1:"89",s1:"3-6",r2:"91",s2:"3-5"} ],
                1390: [ {r1:"52",s1:"9",r2:"52-53",s2:"8"}, {r1:"62-63",s1:"8-9",r2:"64",s2:"8"}, {r1:"72",s1:"8-9",r2:"74",s2:"8"}, {r1:"82",s1:"6-8",r2:"84",s2:"6-8"}, {r1:"87",s1:"4-6",r2:"89",s2:"4-6"} ],
                1440: [ {r1:"51-52",s1:"8",r2:"53",s2:"7-8"}, {r1:"63",s1:"8",r2:"65",s2:"7-8"}, {r1:"73",s1:"8",r2:"75",s2:"7-8"}, {r1:"83",s1:"6-8",r2:"85",s2:"6-8"}, {r1:"88",s1:"4-6",r2:"90",s2:"4-6"} ],
                1490: [ {r1:"52-53",s1:"7-8",r2:"53",s2:"7-8"}, {r1:"63",s1:"7-8",r2:"65",s2:"7-8"}, {r1:"73-74",s1:"7-8",r2:"75",s2:"6-7"}, {r1:"83",s1:"6-7",r2:"85",s2:"5-7"}, {r1:"88",s1:"4-6",r2:"89",s2:"3-5"} ],
                1540: [ {r1:"53-54",s1:"6-7",r2:"55",s2:"6-7"}, {r1:"65",s1:"6-7",r2:"67",s2:"6-7"}, {r1:"75",s1:"6-7",r2:"77",s2:"6-7"}, {r1:"85",s1:"5-7",r2:"86",s2:"4-6"}, {r1:"89",s1:"3-5",r2:"91",s2:"3-4"} ]
            },
            "1005": {
                1340: [ {r1:"55",s1:"20",r2:"55",s2:"20"}, {r1:"66",s1:"18~19",r2:"66",s2:"18~19"}, {r1:"76",s1:"17~18",r2:"74~76",s2:"17~19"}, {r1:"85",s1:"10~11",r2:"85~86",s2:"10~11"}, {r1:"90",s1:"5~6",r2:"90",s2:"5~7"} ],
                1390: [ {r1:"53",s1:"19~20",r2:"53",s2:"19~20"}, {r1:"64",s1:"18",r2:"64",s2:"18~19"}, {r1:"74",s1:"18",r2:"74",s2:"18~19"}, {r1:"83",s1:"11~12",r2:"84",s2:"12~13"}, {r1:"88~89",s1:"7~8",r2:"89",s2:"6~8"} ],
                1440: [ {r1:"53~54",s1:"19~20",r2:"54",s2:"19~20"}, {r1:"65",s1:"17~18",r2:"65",s2:"17~18"}, {r1:"75",s1:"17~18",r2:"75",s2:"17~18"}, {r1:"84",s1:"10~11",r2:"85",s2:"11~12"}, {r1:"89",s1:"6~8",r2:"89",s2:"5~8"} ],
                1490: [ {r1:"53~54",s1:"18~19",r2:"53~54",s2:"17~20"}, {r1:"64",s1:"16~18",r2:"65",s2:"16~18"}, {r1:"74",s1:"15~18",r2:"75",s2:"16~18"}, {r1:"84",s1:"11~12",r2:"84~85",s2:"11~12"}, {r1:"89",s1:"6~7",r2:"89",s2:"7~8"} ],
                1540: [ {r1:"55",s1:"15~17",r2:"55",s2:"14~18"}, {r1:"66~67",s1:"14~17",r2:"66~67",s2:"14~18"}, {r1:"76",s1:"14~16",r2:"76",s2:"13~17"}, {r1:"86",s1:"9~11",r2:"86",s2:"9~11"}, {r1:"91",s1:"5~6",r2:"91",s2:"6~7"} ]
            },
            "1006": {
                1340: [ {r1:"54",s1:"20",r2:"53~54",s2:"20"}, {r1:"65",s1:"17",r2:"65",s2:"17~18"}, {r1:"75",s1:"16~17",r2:"75",s2:"17~18"}, {r1:"85",s1:"9~10",r2:"85",s2:"11~12"}, {r1:"89~90",s1:"4~6",r2:"89",s2:"6~7"} ],
                1390: [ {r1:"52~53",s1:"19~20",r2:"51~52",s2:"19~20"}, {r1:"63",s1:"17~18",r2:"63",s2:"17~19"}, {r1:"73",s1:"17~18",r2:"73",s2:"17~18"}, {r1:"83",s1:"10~12",r2:"83",s2:"12~13"}, {r1:"88",s1:"7",r2:"88",s2:"6~8"} ],
                1440: [ {r1:"53",s1:"18~20",r2:"53~55",s2:"18~19"}, {r1:"64",s1:"16~18",r2:"64",s2:"17~18"}, {r1:"74",s1:"17",r2:"74",s2:"16~18"}, {r1:"84",s1:"10~11",r2:"84",s2:"11~12"}, {r1:"89",s1:"6~7",r2:"89",s2:"6~8"} ],
                1490: [ {r1:"53",s1:"17~19",r2:"52",s2:"17~18"}, {r1:"64",s1:"15~17",r2:"64",s2:"16~18"}, {r1:"74",s1:"15~17",r2:"74",s2:"16~17"}, {r1:"84",s1:"10~12",r2:"83",s2:"12~13"}, {r1:"89",s1:"6~7",r2:"88",s2:"6~8"} ],
                1540: [ {r1:"54",s1:"15~17",r2:"64",s2:"15~17"}, {r1:"65~66",s1:"14~16",r2:"65",s2:"14~15"}, {r1:"75",s1:"14~16",r2:"75",s2:"14~17"}, {r1:"85",s1:"10~11",r2:"85",s2:"10~11"}, {r1:"90",s1:"5~7",r2:"90",s2:"5~8"} ]
            },
            "1008": {
                1340: [ {r1:"53~54",s1:"8",r2:"55",s2:"8"}, {r1:"65",s1:"8",r2:"66",s2:"7~8"}, {r1:"75",s1:"8",r2:"76",s2:"7~8"}, {r1:"85",s1:"5~8",r2:"86",s2:"5~7"}, {r1:"89",s1:"3~5",r2:"90",s2:"3~5"} ],
                1390: [ {r1:"52",s1:"7",r2:"53",s2:"7"}, {r1:"63",s1:"7",r2:"64",s2:"7"}, {r1:"73",s1:"6~7",r2:"74",s2:"6~7"}, {r1:"83",s1:"5~7",r2:"84",s2:"5~7"}, {r1:"88",s1:"4~5",r2:"89",s2:"2~5"} ],
                1440: [ {r1:"52~53",s1:"6",r2:"54",s2:"6"}, {r1:"64",s1:"6",r2:"65",s2:"6"}, {r1:"74",s1:"6",r2:"75",s2:"5~6"}, {r1:"83",s1:"4~6",r2:"85",s2:"4~6"}, {r1:"88",s1:"3~5",r2:"89",s2:"2~5"} ],
                1490: [ {r1:"52",s1:"5~6",r2:"54",s2:"5~6"}, {r1:"64",s1:"5~6",r2:"65",s2:"5~6"}, {r1:"74",s1:"5~6",r2:"75",s2:"5~6"}, {r1:"83",s1:"5~6",r2:"85",s2:"4~5"}, {r1:"88",s1:"3~5",r2:"89",s2:"3~5"} ],
                1540: [ {r1:"54",s1:"5",r2:"55",s2:"5"}, {r1:"65",s1:"5",r2:"67",s2:"5"}, {r1:"75",s1:"5",r2:"76",s2:"5"}, {r1:"85",s1:"4~5",r2:"86",s2:"3~5"}, {r1:"89~90",s1:"2~5",r2:"91",s2:"2~4"} ]
            },
            "1010": {
                1340: [ {r1:"57~58",s1:"9~10",r2:"56",s2:"8~9"}, {r1:"68",s1:"9~10",r2:"66~67",s2:"8"}, {r1:"77~78",s1:"8~10",r2:"77",s2:"8~9"}, {r1:"87",s1:"5~8",r2:"86",s2:"5~7"}, {r1:"92",s1:"2~4",r2:"91",s2:"3~5"} ],
                1390: [ {r1:"54~55",s1:"8~9",r2:"54~55",s2:"7~8"}, {r1:"66",s1:"8~9",r2:"65",s2:"7~8"}, {r1:"76",s1:"8~9",r2:"75",s2:"6~8"}, {r1:"85~86",s1:"6~8",r2:"85",s2:"5~6"}, {r1:"90~91",s1:"3~5",r2:"89",s2:"3~5"} ],
                1440: [ {r1:"56",s1:"8",r2:"55",s2:"7"}, {r1:"67",s1:"7~8",r2:"66~67",s2:"6~7"}, {r1:"77",s1:"7~9",r2:"76",s2:"6~7"}, {r1:"86",s1:"5~7",r2:"86",s2:"4~5"}, {r1:"91",s1:"3~5",r2:"91",s2:"3~5"} ],
                1490: [ {r1:"56",s1:"7",r2:"55",s2:"6"}, {r1:"67",s1:"6~8",r2:"66~67",s2:"5~6"}, {r1:"77",s1:"6~8",r2:"76",s2:"5~6"}, {r1:"86",s1:"5~6",r2:"86",s2:"4~5"}, {r1:"91~92",s1:"3~5",r2:"91",s2:"2~5"} ],
                1540: [ {r1:"57~59",s1:"6",r2:"57~58",s2:"5~6"}, {r1:"69",s1:"6~7",r2:"68",s2:"5~6"}, {r1:"78",s1:"6~7",r2:"78",s2:"5~6"}, {r1:"88~89",s1:"3~5",r2:"87~88",s2:"4~5"}, {r1:"93",s1:"3",r2:"92",s2:"2~4"} ]
            }
        };

        function formatRssiDisplay(text) {
            if (!text) return "-";
            let str = String(text).trim();
            if (str.startsWith("-")) return str;
            if (str.includes("~")) {
                return str.split("~").map(v => v.trim().startsWith("-") ? v.trim() : "-" + v.trim()).join(" ~ ");
            } else if (str.includes("-") && !str.startsWith("-")) {
                return str.split("-").map(v => v.trim().startsWith("-") ? v.trim() : "-" + v.trim()).join(" ~ ");
            }
            return "-" + str;
        }

        function parseMidValue(str, isRssi = false) {
            if (!str) return 0;
            const cleanStr = String(str).replace(/~/g, ' ').replace(/(\d+)\s*-\s*(\d+)/g, '$1 $2');
            const parts = cleanStr.trim().split(/\s+/).map(v => Math.abs(parseFloat(v))).filter(v => !isNaN(v));
            if (parts.length === 0) return 0;
            let avg = parts.reduce((a, b) => a + b, 0) / parts.length;
            if (isRssi) {
                avg = -Math.abs(avg);
            }
            return avg;
        }

        function initDataset() {
            rawDataset.length = 0;
            dutIDs.forEach(id => {
                freqSpecs.forEach(fSpec => {
                    const readList = imageReadings[id]?.[fSpec.freq];
                    if (!readList) return;
                    attenSteps.forEach((atten, idx) => {
                        const rowRead = readList[idx];
                        if (!rowRead) return;
                        const totalLoss = fSpec.loss + atten;
                        const theoRssi = Number((fSpec.tx - totalLoss).toFixed(1));

                        const r1TextDisp = formatRssiDisplay(rowRead.r1);
                        const r2TextDisp = formatRssiDisplay(rowRead.r2);

                        const r1Val = parseMidValue(rowRead.r1, true);
                        const r2Val = parseMidValue(rowRead.r2, true);
                        const s1Val = parseMidValue(rowRead.s1, false);
                        const s2Val = parseMidValue(rowRead.s2, false);

                        const delta1 = Number((r1Val - theoRssi).toFixed(2));
                        const delta2 = Number((r2Val - theoRssi).toFixed(2));

                        rawDataset.push({
                            id: id,
                            freq: fSpec.freq,
                            tx: fSpec.tx,
                            baseLoss: fSpec.loss,
                            atten: atten,
                            totalLoss: totalLoss,
                            theoRssi: theoRssi,
                            r1Text: r1TextDisp,
                            r1Val: r1Val,
                            delta1: delta1,
                            s1Text: rowRead.s1,
                            s1Val: s1Val,
                            r2Text: r2TextDisp,
                            r2Val: r2Val,
                            delta2: delta2,
                            s2Text: rowRead.s2,
                            s2Val: s2Val
                        });
                    });
                });
            });
        }

        let linearityChart, deltaChart, snrChart;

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


        const dutColors = {
            "1001": "#1f77b4",
            "1002": "#2ca02c",
            "1004": "#ff7f0e",
            "1005": "#9467bd",
            "1006": "#e377c2",
            "1008": "#17becf",
            "1010": "#d62728"
        };

        window.onload = function() {
            initDataset();
            renderTable(rawDataset);
            initCharts();
        };

        function switchTab(tabName) {
            document.querySelectorAll('.tab-btn').forEach(btn => {
                btn.classList.remove('border-blue-600', 'text-blue-600');
                btn.classList.add('border-transparent', 'text-slate-500');
            });
            document.querySelectorAll('.tab-content').forEach(content => {
                content.classList.add('hidden');
            });

            document.getElementById('tab-' + tabName).classList.add('border-blue-600', 'text-blue-600');
            document.getElementById('tab-' + tabName).classList.remove('border-transparent', 'text-slate-500');
            document.getElementById('content-' + tabName).classList.remove('hidden');

            if (tabName === 'charts') {
                updateCharts();
            }
        }

        function renderTable(data) {
            const tbody = document.getElementById('table-body');
            tbody.innerHTML = '';

            data.forEach((item, index) => {
                const tr = document.createElement('tr');
                tr.className = index % 2 === 0 ? 'bg-white hover:bg-slate-50' : 'bg-slate-50/60 hover:bg-slate-100';

                const delta1Class = Math.abs(item.delta1) <= 1.0 ? 'text-emerald-700 bg-emerald-100/70' : 'text-amber-700 bg-amber-100/70';
                const delta2Class = Math.abs(item.delta2) <= 1.0 ? 'text-emerald-700 bg-emerald-100/70' : 'text-amber-700 bg-amber-100/70';

                tr.innerHTML = `
                    <td class="py-2.5 px-3 font-semibold text-slate-900">${item.id}</td>
                    <td class="py-2.5 px-3 text-slate-700">${item.freq}</td>
                    <td class="py-2.5 px-3 text-slate-600">${item.tx}</td>
                    <td class="py-2.5 px-3 text-slate-600">${item.atten}</td>
                    <td class="py-2.5 px-3 text-slate-600">${item.totalLoss}</td>
                    <td class="py-2.5 px-3 font-semibold text-blue-700 bg-blue-50/50 border-l border-blue-100">${item.theoRssi}</td>
                    <td class="py-2.5 px-3 text-slate-800">${item.r1Text}</td>
                    <td class="py-2.5 px-3 bg-emerald-50/30"><span class="px-2 py-0.5 rounded text-[11px] font-semibold ${delta1Class}">${item.delta1 > 0 ? '+' : ''}${item.delta1}</span></td>
                    <td class="py-2.5 px-3 text-slate-700">${item.s1Text}</td>
                    <td class="py-2.5 px-3 text-slate-800">${item.r2Text}</td>
                    <td class="py-2.5 px-3 bg-emerald-50/30"><span class="px-2 py-0.5 rounded text-[11px] font-semibold ${delta2Class}">${item.delta2 > 0 ? '+' : ''}${item.delta2}</span></td>
                    <td class="py-2.5 px-3 text-slate-700">${item.s2Text}</td>
                `;
                tbody.appendChild(tr);
            });

            document.getElementById('data-count').innerText = `顯示 ${data.length} / ${rawDataset.length} 筆`;
        }

        function filterTable() {
            const searchVal = document.getElementById('table-search').value.toLowerCase();
            const dutVal = document.getElementById('table-dut-filter').value;
            const freqVal = document.getElementById('table-freq-filter').value;

            const filtered = rawDataset.filter(item => {
                const matchesSearch = item.id.includes(searchVal) || 
                                      String(item.freq).includes(searchVal) ||
                                      item.r1Text.includes(searchVal) ||
                                      item.r2Text.includes(searchVal);
                const matchesDUT = dutVal === 'ALL' || item.id === dutVal;
                const matchesFreq = freqVal === 'ALL' || String(item.freq) === freqVal;

                return matchesSearch && matchesDUT && matchesFreq;
            });

            renderTable(filtered);
        }

        function resetFilters() {
            document.getElementById('table-search').value = '';
            document.getElementById('table-dut-filter').value = 'ALL';
            document.getElementById('table-freq-filter').value = 'ALL';
            renderTable(rawDataset);
        }

        function exportCSV() {
            let csvContent = "data:text/csv;charset=utf-8,\uFEFF";
            csvContent += "DUT ID,Frequency (MHz),Tx Power (dBm),Atten (dB),Total Loss (dB),Theoretical RSSI (dBm),Measured RSSI ANT1 (dBm),ANT1 Delta (dB),SNR ANT1 (dB),Measured RSSI ANT2 (dBm),ANT2 Delta (dB),SNR ANT2 (dB)\n";

            rawDataset.forEach(r => {
                csvContent += `${r.id},${r.freq},${r.tx},${r.atten},${r.totalLoss},${r.theoRssi},"${r.r1Text}",${r.delta1},"${r.s1Text}","${r.r2Text}",${r.delta2},"${r.s2Text}"\n`;
            });

            const encodedUri = encodeURI(csvContent);
            const link = document.createElement("a");
            link.setAttribute("href", encodedUri);
            link.setAttribute("download", `H2_1500_RF_Test_Report.csv`);
            document.body.appendChild(link);
            link.click();
            document.body.removeChild(link);
        }

        const commonInteractionOptions = {
            interaction: {
                mode: 'index',
                intersect: false
            },
            plugins: {
                legend: {
                    position: 'top',
                    labels: { boxWidth: 12, font: { size: 11, family: 'Inter, sans-serif' }, padding: 12 }
                },
                tooltip: {
                    mode: 'index',
                    intersect: false,
                    position: 'nearest',
                    padding: 10,
                    boxPadding: 4,
                    usePointStyle: true,
                    backgroundColor: 'rgba(15, 23, 42, 0.92)',
                    titleFont: { size: 12, weight: 'bold' },
                    bodyFont: { size: 11, family: 'monospace' },
                    borderColor: 'rgba(255, 255, 255, 0.15)',
                    borderWidth: 1
                },
                zoom: {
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
                }
            }
        };

        function resetZoom() {
            if (linearityChart) linearityChart.resetZoom();
            if (deltaChart) deltaChart.resetZoom();
            if (snrChart) snrChart.resetZoom();
        }

        function initCharts() {
            // Chart 1: Linearity Chart
            const ctx1 = document.getElementById('linearityChart').getContext('2d');
            linearityChart = new Chart(ctx1, {
                type: 'line',
                data: { labels: [], datasets: [] },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    ...commonInteractionOptions,
                    scales: {
                        x: { type: 'linear', title: { display: true, text: '理論輸入強度 (Theoretical RSSI, dBm)', font: { size: 11 } } },
                        y: { title: { display: true, text: '實測 RSSI (dBm)', font: { size: 11 } }, suggestedMin: -96, suggestedMax: -50 }
                    }
                }
            });

            // Chart 2: Delta Chart
            const ctx2 = document.getElementById('deltaChart').getContext('2d');
            deltaChart = new Chart(ctx2, {
                type: 'line',
                data: { labels: [], datasets: [] },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    ...commonInteractionOptions,
                    scales: {
                        x: { type: 'linear', title: { display: true, text: '理論輸入強度 (Theoretical RSSI, dBm)', font: { size: 11 } } },
                        y: { 
                            title: { display: true, text: '偏差 Delta (dB)', font: { size: 11 } },
                            suggestedMin: -1,
                            suggestedMax: 4
                        }
                    }
                }
            });

            // Chart 3: SNR Chart (with threshold lines)
            const ctx3 = document.getElementById('snrChart').getContext('2d');
            snrChart = new Chart(ctx3, {
                type: 'line',
                data: { labels: [], datasets: [] },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    ...commonInteractionOptions,
                    scales: {
                        x: { type: 'linear', title: { display: true, text: '理論輸入強度 (Theoretical RSSI, dBm)', font: { size: 12, weight: 'bold' } } },
                        y: { title: { display: true, text: '實測解調 SNR (dB)', font: { size: 12, weight: 'bold' } }, min: 0, max: 24 }
                    }
                }
            });

            updateCharts();
        }

        function updateCharts() {
            if (!linearityChart) return;

            const selectedFreq = Number(document.getElementById('chart-freq-filter').value);
            const selectedAnt = document.getElementById('chart-ant-filter').value;
            const isAnt1 = selectedAnt === 'ANT1';

            const fSpec = freqSpecs.find(f => f.freq === selectedFreq);
            // Update X-axis labels to only show the theoretical RSSI value, not the attenuation
            const xLabels = attenSteps.map(atten => {
                const totalLoss = fSpec.loss + atten;
                const theoRssi = (fSpec.tx - totalLoss).toFixed(1);
                return `${theoRssi} dBm`;
            });

            const theoRssiValues = attenSteps.map(atten => {
                const totalLoss = fSpec.loss + atten;
                return Number((fSpec.tx - totalLoss).toFixed(1));
            });

            // Linearity Datasets
            const linearityDatasets = [
                {
                    label: '理論基準線',
                    data: theoRssiValues.map(v => ({x: v, y: v})),
                    borderColor: '#334155',
                    backgroundColor: '#334155',
                    borderWidth: 2.5,
                    borderDash: [6, 4],
                    pointRadius: 3,
                    fill: false
                }
            ];

            // Delta Datasets
            const deltaDatasets = [];

            // SNR Datasets - Add all Waveform threshold lines
            const snrDatasets = [
                {
                    label: '控制門檻 (4 dB)',
                    data: theoRssiValues.map(v => ({x: v, y: 4})),
                    borderColor: '#dc2626',
                    backgroundColor: '#dc2626',
                    borderWidth: 1.5,
                    borderDash: [4, 4],
                    pointRadius: 0,
                    fill: false
                },
                {
                    label: 'WF1: BPSK (6 dB)',
                    data: theoRssiValues.map(v => ({x: v, y: 6})),
                    borderColor: '#ea580c',
                    backgroundColor: '#ea580c',
                    borderWidth: 1.5,
                    borderDash: [4, 4],
                    pointRadius: 0,
                    fill: false
                },
                {
                    label: 'WF2: QPSK 1/2 (9 dB)',
                    data: theoRssiValues.map(v => ({x: v, y: 9})),
                    borderColor: '#0284c7',
                    backgroundColor: '#0284c7',
                    borderWidth: 1.5,
                    borderDash: [4, 4],
                    pointRadius: 0,
                    fill: false
                },
                {
                    label: 'WF3: QPSK 2/3 (13 dB)',
                    hidden: true,
                    data: theoRssiValues.map(v => ({x: v, y: 13})),
                    borderColor: '#8b5cf6',
                    backgroundColor: '#8b5cf6',
                    borderWidth: 1.5,
                    borderDash: [4, 4],
                    pointRadius: 0,
                    fill: false
                },
                {
                    label: 'WF4: 16QAM 1/2 (16 dB)',
                    hidden: true,
                    data: theoRssiValues.map(v => ({x: v, y: 16})),
                    borderColor: '#0d9488',
                    backgroundColor: '#0d9488',
                    borderWidth: 1.5,
                    borderDash: [4, 4],
                    pointRadius: 0,
                    fill: false
                },
                {
                    label: 'WF5: 16QAM 2/3 (20 dB)',
                    hidden: true,
                    data: theoRssiValues.map(v => ({x: v, y: 20})),
                    borderColor: '#475569',
                    backgroundColor: '#475569',
                    borderWidth: 1.5,
                    borderDash: [4, 4],
                    pointRadius: 0,
                    fill: false
                }
            ];

            dutIDs.forEach(id => {
                const color = dutColors[id] || '#64748b';
                const dutData = rawDataset.filter(r => r.id === id && r.freq === selectedFreq);

                const rssiVals = attenSteps.map((step, idx) => {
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
                });

                linearityDatasets.push({
                    label: `ID: ${id}`,
                    data: rssiVals,
                    borderColor: color,
                    backgroundColor: color,
                    borderWidth: 2,
                    pointRadius: 4,
                    pointHoverRadius: 6,
                    tension: 0.1
                });

                deltaDatasets.push({
                    label: `ID: ${id}`,
                    data: deltaVals,
                    borderColor: color,
                    backgroundColor: color,
                    borderWidth: 2,
                    pointRadius: 4,
                    pointHoverRadius: 6,
                    tension: 0.1
                });

                snrDatasets.push({
                    label: `ID: ${id}`,
                    data: snrVals,
                    borderColor: color,
                    backgroundColor: color,
                    borderWidth: 2.2,
                    pointRadius: 4,
                    pointHoverRadius: 6,
                    tension: 0.1
                });
            });

            // Update Linearity Chart
            linearityChart.data.labels = xLabels;
            linearityChart.data.datasets = linearityDatasets;
            linearityChart.update();

            // Update Delta Chart
            deltaChart.data.labels = xLabels;
            deltaChart.data.datasets = deltaDatasets;
            deltaChart.update();

            // Update SNR Chart
            snrChart.data.labels = xLabels;
            snrChart.data.datasets = snrDatasets;
            snrChart.update();
        }
    