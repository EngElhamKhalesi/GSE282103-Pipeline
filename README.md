<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>GSE282103: siSOWAHA vs siNC</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    body {
      font-family: Arial, sans-serif;
      margin: 0;
      padding: 20px;
      background: #f5f7fa;
      color: #1f2937;
    }
    .container {
      max-width: 1100px;
      margin: 0 auto;
      background: #ffffff;
      padding: 24px;
      border-radius: 10px;
      box-shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
    }
    h1 {
      margin-top: 0;
      font-size: 24px;
    }
    .controls {
      display: flex;
      flex-wrap: wrap;
      gap: 24px;
      margin-bottom: 20px;
      padding: 14px;
      background: #f9fafb;
      border-radius: 8px;
      border: 1px solid #e5e7eb;
    }
    .control-group {
      display: flex;
      flex-direction: column;
      min-width: 220px;
    }
    .chart-box {
      position: relative;
      height: 420px;
      margin-bottom: 24px;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 14px;
    }
    th, td {
      border: 1px solid #e5e7eb;
      padding: 8px 10px;
      text-align: left;
    }
    th {
      background: #f3f4f6;
    }
    .note {
      margin-top: 16px;
      font-size: 12px;
      color: #6b7280;
    }
  </style>
</head>
<body>
  <div class="container">
    <h1>GSE282103: siSOWAHA vs siNC</h1>

    <div class="controls">
      <div class="control-group">
        <label for="lfcSlider">|log2FC| threshold: <strong id="lfcVal">1.0</strong></label>
        <input id="lfcSlider" type="range" min="0" max="4" step="0.2" value="1.0" />
      </div>
      <div class="control-group">
        <label for="pvalSlider">Max p-value: <strong id="pvalVal">0.05</strong></label>
        <input id="pvalSlider" type="range" min="0.001" max="0.1" step="0.001" value="0.05" />
      </div>
    </div>

    <div class="chart-box">
      <canvas id="volcanoChart"></canvas>
    </div>

    <table>
      <thead>
        <tr>
          <th>Gene</th>
          <th>log2FC</th>
          <th>p-value</th>
          <th>-log10(p)</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody id="geneTableBody"></tbody>
    </table>

    <p class="note">
      Prepared by Elham Khalesi. Exploratory RNA-seq comparison of siSOWAHA vs siNC (sample display dataset; does not run Python pipelines or predict neoantigens/vaccines/therapeutic efficacy).
    </p>
  </div>

  <script>
    const genes = [
      { gene: "GENE1", log2FC: 2.8, pval: 0.0002 },
      { gene: "GENE2", log2FC: -2.4, pval: 0.0008 },
      { gene: "GENE3", log2FC: 1.9, pval: 0.003 },
      { gene: "GENE4", log2FC: -1.7, pval: 0.006 },
      { gene: "GENE5", log2FC: 1.4, pval: 0.015 },
      { gene: "GENE6", log2FC: -1.2, pval: 0.025 },
      { gene: "GENE7", log2FC: 0.8, pval: 0.01 },
      { gene: "GENE8", log2FC: -0.6, pval: 0.04 },
      { gene: "GENE9", log2FC: 1.6, pval: 0.08 },
      { gene: "GENE10", log2FC: -1.5, pval: 0.09 },
      { gene: "GENE11", log2FC: 0.4, pval: 0.2 },
      { gene: "GENE12", log2FC: -0.3, pval: 0.5 },
      { gene: "GENE13", log2FC: 2.1, pval: 0.001 },
      { gene: "GENE14", log2FC: -2.0, pval: 0.002 },
      { gene: "GENE15", log2FC: 0.1, pval: 0.8 }
    ];

    const lfcSlider = document.getElementById("lfcSlider");
    const pvalSlider = document.getElementById("pvalSlider");
    const lfcVal = document.getElementById("lfcVal");
    const pvalVal = document.getElementById("pvalVal");
    const tbody = document.getElementById("geneTableBody");

    const ctx = document.getElementById("volcanoChart").getContext("2d");
    const chart = new Chart(ctx, {
      type: "scatter",
      data: {
        datasets: [{
          label: "Genes",
          data: [],
          backgroundColor: []
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          tooltip: {
            callbacks: {
              label: (context) => {
                const d = context.raw;
                return `${d.gene}: log2FC=${d.x}, p=${d.pval}`;
              }
            }
          }
        },
        scales: {
          x: { title: { display: true, text: "log2 Fold Change (siSOWAHA vs siNC)" } },
          y: { title: { display: true, text: "-log10(p-value)" } }
        }
      }
    });

    function updateDashboard() {
      const lfcThresh = parseFloat(lfcSlider.value);
      const pThresh = parseFloat(pvalSlider.value);
      lfcVal.textContent = lfcThresh.toFixed(1);
      pvalVal.textContent = pThresh.toFixed(3);

      const points = [];
      const colors = [];
      tbody.innerHTML = "";

      genes.forEach((g) => {
        const negLog10P = -Math.log10(g.pval);
        const isSig = Math.abs(g.log2FC) >= lfcThresh && g.pval <= pThresh;
        const status = isSig ? (g.log2FC > 0 ? "Up" : "Down") : "Not Significant";

        points.push({ x: g.log2FC, y: Number(negLog10P.toFixed(2)), gene: g.gene, pval: g.pval });
        colors.push(isSig ? (g.log2FC > 0 ? "#dc2626" : "#2563eb") : "#9ca3af");

        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td>${g.gene}</td>
          <td>${g.log2FC}</td>
          <td>${g.pval}</td>
          <td>${negLog10P.toFixed(2)}</td>
          <td>${status}</td>
        `;
        tbody.appendChild(tr);
      });

      chart.data.datasets[0].data = points;
      chart.data.datasets[0].backgroundColor = colors;
      chart.update();
    }

    lfcSlider.addEventListener("input", updateDashboard);
    pvalSlider.addEventListener("input", updateDashboard);
    updateDashboard();
  </script>
</body>
</html>
