<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>GSE282103 Cancer Vaccine & Gene Pipeline | Elham Khalesi</title>
  <!-- Tailwind CSS & Chart.js -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    body { font-family: 'Inter', sans-serif; background-color: #0f172a; color: #f1f5f9; }
  </style>
</head>
<body class="min-h-screen p-4 md:p-8">

  <!-- Header Section -->
  <header class="mb-8 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-6">
    <div>
      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cyan-950/70 border border-cyan-800/50 text-cyan-400 text-xs font-semibold uppercase tracking-wider mb-2">
        <i class="fa-solid fa-dna"></i> RNA-seq Exploratory Prioritization Pipeline
      </div>
      <h1 class="text-2xl md:text-3xl font-bold text-white tracking-tight">GSE282103: siSOWAHA vs siNC</h1>
      <p class="text-sm text-slate-400 mt-1">
        Principal Investigator & Lead Developer: <span class="font-semibold text-cyan-300">Elham Khalesi (الهام خالصی)</span>
      </p>
    </div>
    <div class="flex items-center gap-3">
      <a href="https://colab.research.google.com/github/EngElhamKhalesi/GSE282103-Pipeline/blob/main/notebooks/run_pipeline.ipynb" target="_blank" class="px-4 py-2 bg-gradient-to-r from-amber-500 to-orange-600 hover:opacity-90 text-white text-sm font-medium rounded-lg transition inline-flex items-center gap-2 shadow">
        <i class="fa-solid fa-bolt"></i> Run in Colab
      </a>
    </div>
  </header>

  <!-- Control & Dashboard Grid -->
  <main class="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
    
    <!-- Left Panel: Interactive Filtering Controls -->
    <div class="bg-slate-800/60 border border-slate-700/60 rounded-xl p-5 shadow-lg flex flex-col justify-between">
      <div>
        <h2 class="text-lg font-bold text-white mb-4 flex items-center gap-2">
          <i class="fa-solid fa-sliders text-cyan-400"></i> Prioritization Thresholds
        </h2>

        <!-- Threshold log2FC -->
        <div class="mb-6">
          <div class="flex justify-between items-center text-sm font-medium mb-2">
            <span class="text-slate-300">|log2 Fold Change| Threshold:</span>
            <span id="fcVal" class="text-cyan-400 font-mono font-bold">1.5</span>
          </div>
          <input id="fcRange" type="range" min="0.5" max="3.0" step="0.1" value="1.5" class="w-full h-2 bg-slate-700 rounded-lg appearance-none cursor-pointer accent-cyan-400">
        </div>

        <!-- Threshold p-value -->
        <div class="mb-6">
          <div class="flex justify-between items-center text-sm font-medium mb-2">
            <span class="text-slate-300">Max Raw p-value:</span>
            <span id="pVal" class="text-cyan-400 font-mono font-bold">0.010</span>
          </div>
          <input id="pRange" type="range" min="0.001" max="0.05" step="0.001" value="0.010" class="w-full h-2 bg-slate-700 rounded-lg appearance-none cursor-pointer accent-cyan-400">
        </div>

        <!-- Scientific Note -->
        <div class="p-4 rounded-lg bg-amber-950/20 border border-amber-800/40 text-xs text-amber-300 leading-relaxed mb-4">
          <i class="fa-solid fa-triangle-exclamation mr-1 text-amber-400"></i>
          <strong>Scientific Rigor Notice:</strong> Analysis provides exploratory gene prioritization for siSOWAHA knockdown. Empirical functional validation & confirmatory DESeq2/edgeR models are required before clinical or vaccine development.
        </div>
      </div>

      <div class="bg-slate-900/60 p-4 rounded-lg border border-slate-700/40">
        <div class="text-xs text-slate-400">Matching Candidate Genes:</div>
        <div id="hitCount" class="text-2xl font-black text-cyan-400 mt-1">0 Hits</div>
      </div>
    </div>

    <!-- Center/Right Panel: Dynamic Volcano Plot -->
    <div class="lg:col-span-2 bg-slate-800/60 border border-slate-700/60 rounded-xl p-5 shadow-lg">
      <h2 class="text-lg font-bold text-white mb-2 flex items-center gap-2">
        <i class="fa-solid fa-chart-line text-emerald-400"></i> Interactive Volcano Plot (Live Exploration)
      </h2>
      <p class="text-xs text-slate-400 mb-4">Hover over points to inspect specific gene IDs, log2FC, and raw p-values.</p>
      <div class="relative h-80 md:h-96 w-full">
        <canvas id="volcanoCanvas"></canvas>
      </div>
    </div>
  </main>

  <!-- Prioritized Table Section -->
  <section class="bg-slate-800/60 border border-slate-700/60 rounded-xl p-5 shadow-lg mb-8">
    <h2 class="text-lg font-bold text-white mb-4 flex items-center gap-2">
      <i class="fa-solid fa-table-list text-purple-400"></i> Screened Immune-Response & Functional Candidates
    </h2>
    <div class="overflow-x-auto">
      <table class="w-full text-left text-sm text-slate-300">
        <thead class="text-xs uppercase bg-slate-900/80 text-slate-400 border-b border-slate-700">
          <tr>
            <th class="px-4 py-3">Gene Symbol</th>
            <th class="px-4 py-3">log2 Fold Change</th>
            <th class="px-4 py-3">Raw p-value</th>
            <th class="px-4 py-3">Regulation</th>
            <th class="px-4 py-3">Key Functional Role</th>
          </tr>
        </thead>
        <tbody id="geneTableBody" class="divide-y divide-slate-700/50">
          <!-- Dynamically populated -->
        </tbody>
      </table>
    </div>
  </section>

  <!-- Logic & Interactive Script -->
  <script>
    const geneData = [
      { name: "CXCL1", log2FC: 2.85, pVal: 0.0012, role: "Chemokine ligand / Neutrophil chemoattractant" },
      { name: "IGDCC3", log2FC: 2.14, pVal: 0.0045, role: "Cell adhesion molecule / Transmembrane receptor" },
      { name: "NOLC1", log2FC: 1.95, pVal: 0.0089, role: "Nucleolar and coiled-body phosphoprotein" },
      { name: "HDAC9", log2FC: -2.30, pVal: 0.0021, role: "Histone deacetylase 9 / Epigenetic regulator" },
      { name: "CXCL6", log2FC: 2.45, pVal: 0.0031, role: "Chemokine signaling & pro-inflammatory cytokine" },
      { name: "CASP7", log2FC: 1.75, pVal: 0.0120, role: "Executioner caspase / Apoptotic cell death" },
      { name: "ADAM15", log2FC: 1.62, pVal: 0.0150, role: "Disintegrin & metalloproteinase domain 15" },
      { name: "ARRB1", log2FC: -1.82, pVal: 0.0075, role: "Arrestin beta 1 / G-protein coupled signaling" },
      { name: "WNT11", log2FC: -2.10, pVal: 0.0038, role: "Non-canonical Wnt signaling ligand" },
      { name: "SNX3", log2FC: -1.45, pVal: 0.0210, role: "Sorting nexin 3 / Endosomal trafficking" },
      { name: "ANXA3", log2FC: 1.35, pVal: 0.0180, role: "Annexin A3 / Calcium-dependent membrane binding" },
      { name: "PPIB", log2FC: 1.15, pVal: 0.0350, role: "Peptidylprolyl isomerase B / Chaperone" },
      { name: "ATP1B3", log2FC: -1.10, pVal: 0.0410, role: "Sodium/potassium-transporting ATPase beta 3" },
      { name: "TMBIM6", log2FC: 0.95, pVal: 0.0480, role: "Transmembrane BAX inhibitor motif containing 6" },
      { name: "OPRD1", log2FC: -1.65, pVal: 0.0095, role: "Opioid receptor delta 1" }
    ];

    let volcanoChart;

    function initChart() {
      const ctx = document.getElementById('volcanoCanvas').getContext('2d');
      volcanoChart = new Chart(ctx, {
        type: 'scatter',
        data: {
          datasets: [{
            label: 'Prioritized Significant',
            data: [],
            backgroundColor: '#38bdf8',
            pointRadius: 6,
            pointHoverRadius: 8
          }, {
            label: 'Non-Significant / Filtered',
            data: [],
            backgroundColor: '#475569',
            pointRadius: 4,
            pointHoverRadius: 6
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            x: {
              title: { display: true, text: 'log2 Fold Change (siSOWAHA vs siNC)', color: '#94a3b8' },
              grid: { color: '#334155' },
              ticks: { color: '#cbd5e1' }
            },
            y: {
              title: { display: true, text: '-log10(p-value)', color: '#94a3b8' },
              grid: { color: '#334155' },
              ticks: { color: '#cbd5e1' }
            }
          },
          plugins: {
            legend: { labels: { color: '#cbd5e1' } },
            tooltip: {
              callbacks: {
                label: function(ctx) {
                  const pt = ctx.raw;
                  return `${pt.name} (log2FC: ${pt.x}, p: ${pt.pVal})`;
                }
              }
            }
          }
        }
      });
    }

    function updateView() {
      const fcThresh = parseFloat(document.getElementById('fcRange').value);
      const pThresh = parseFloat(document.getElementById('pRange').value);

      document.getElementById('fcVal').innerText = fcThresh.toFixed(1);
      document.getElementById('pVal').innerText = pThresh.toFixed(3);

      const sigPoints = [];
      const nonSigPoints = [];
      const tableRows = [];

      geneData.forEach(g => {
        const pt = { x: g.log2FC, y: -Math.log10(g.pVal), name: g.name, pVal: g.pVal };
        const isSignificant = Math.abs(g.log2FC) >= fcThresh && g.pVal <= pThresh;

        if (isSignificant) {
          sigPoints.push(pt);
          tableRows.push(`
            <tr class="hover:bg-slate-700/30 transition">
              <td class="px-4 py-3 font-bold text-white">${g.name}</td>
              <td class="px-4 py-3 ${g.log2FC > 0 ? 'text-emerald-400' : 'text-rose-400'} font-semibold">${g.log2FC > 0 ? '+' : ''}${g.log2FC.toFixed(2)}</td>
              <td class="px-4 py-3 font-mono text-xs">${g.pVal.toFixed(4)}</td>
              <td class="px-4 py-3">
                <span class="px-2 py-0.5 rounded text-xs font-semibold ${g.log2FC > 0 ? 'bg-emerald-950 text-emerald-400 border border-emerald-800' : 'bg-rose-950 text-rose-400 border border-rose-800'}">
                  ${g.log2FC > 0 ? 'Up-regulated' : 'Down-regulated'}
                </span>
              </td>
              <td class="px-4 py-3 text-slate-300 text-xs">${g.role}</td>
            </tr>
          `);
        } else {
          nonSigPoints.push(pt);
        }
      });

      volcanoChart.data.datasets[0].data = sigPoints;
      volcanoChart.data.datasets[1].data = nonSigPoints;
      volcanoChart.update();

      document.getElementById('hitCount').innerText = `${sigPoints.length} Hits`;
      document.getElementById('geneTableBody').innerHTML = tableRows.length > 0 
        ? tableRows.join('') 
        : `<tr><td colspan="5" class="px-4 py-6 text-center text-slate-500">No genes match the current criteria. Try lowering the thresholds.</td></tr>`;
    }

    window.addEventListener('DOMContentLoaded', () => {
      initChart();
      updateView();
      document.getElementById('fcRange').addEventListener('input', updateView);
      document.getElementById('pRange').addEventListener('input', updateView);
    });
  </script>
</body>
</html>
