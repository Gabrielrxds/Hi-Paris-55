/* Parliaments in Perspective — static explorer of aggregated results.
   No speech text is loaded by this page. */

const SOURCES = { uk_commons: 'House of Commons (UK)', us_congress: 'Congress (US)' };
const TARGETS = {
  V: 'Valence',
  A: 'Arousal',
  Vres: 'Valence (residual)',
  Ares: 'Arousal (residual)'
};
const PARLIAMENTS = {
  'Communes (UK)': 'House of Commons (UK)',
  'Congrès (US)': 'Congress (US)',
  'Assemblée nationale': 'National Assembly (FR)',
  'Sénat': 'Senate (FR)'
};
const GROUPS = {
  uk: 'United Kingdom',
  us_pres: 'US presidential',
  us_mid: 'US midterms',
  us_all: 'US all elections'
};
const COLORS = { V: '#0f8b8d', A: '#d98a24', Vres: '#2f6f97', Ares: '#b3443c' };
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const MONTHS_LONG = [
  'January', 'February', 'March', 'April', 'May', 'June',
  'July', 'August', 'September', 'October', 'November', 'December'
];
const SERIES_FILE = { semester: 'series_semestre', month: 'series_mois' };
const cache = new Map();

const CONFIG = {
  responsive: true,
  displaylogo: false,
  modeBarButtonsToRemove: ['lasso2d', 'select2d', 'sendDataToCloud'],
  toImageButtonOptions: { format: 'png', scale: 2 }
};

async function load(name) {
  if (!cache.has(name)) {
    cache.set(name, fetch(`data/${name}.json`).then((r) => {
      if (!r.ok) throw new Error(`Could not load ${name}.json`);
      return r.json();
    }));
  }
  return cache.get(name);
}

function fmt(value, digits = 3) {
  if (value === null || value === undefined || Number.isNaN(Number(value))) return '—';
  return Number(value).toLocaleString('en-US', {
    minimumFractionDigits: digits,
    maximumFractionDigits: digits
  });
}

function fmtInt(value) {
  return Number(value).toLocaleString('en-US');
}

function fmtP(value) {
  if (value === null || value === undefined) return '—';
  const p = Number(value);
  return p < 0.0001 ? '< 0.0001' : fmt(p, 4);
}

function isValid(record) {
  return record.valide === true || record.valide === 1;
}

function baseLayout(extra = {}) {
  return Object.assign({
    margin: { l: 62, r: 18, t: 18, b: 52 },
    paper_bgcolor: '#ffffff',
    plot_bgcolor: '#ffffff',
    font: {
      family: '-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif',
      size: 12,
      color: '#60717d'
    },
    hovermode: 'closest',
    legend: { orientation: 'h', y: 1.14, x: 0, font: { size: 11 } },
    xaxis: { gridcolor: '#eef1f0', zeroline: false },
    yaxis: { gridcolor: '#eef1f0', zeroline: false }
  }, extra);
}

function plot(id, traces, layout) {
  const el = document.getElementById(id);
  if (!el) return;
  if (typeof Plotly === 'undefined') {
    el.innerHTML = '<p class="caption">Chart library unavailable (an Internet connection is required for the Plotly CDN).</p>';
    return;
  }
  Plotly.react(el, traces, layout, CONFIG);
}

/* ---------- 1. Data ---------- */

async function renderData() {
  const [manifest, eda] = await Promise.all([load('manifest'), load('eda')]);
  const tbody = document.querySelector('#eda-table tbody');
  tbody.innerHTML = eda.map((r) => `<tr>
    <td><strong>${PARLIAMENTS[r['parlement']] || r['parlement']}</strong></td>
    <td>${r['années']}</td>
    <td class="num">${fmtInt(r['discours (avec doublons)'])}</td>
    <td class="num">${fmt(r['part de doublons (%)'], 1)}%</td>
    <td class="num">${fmtInt(r['mots médiane'])}</td>
    <td class="num">${fmt(r['« ! » (% discours)'], 1)}%</td>
    <td class="num">${fmt(r['V moy.'])}</td>
    <td class="num">${fmt(r['A moy.'])}</td>
    <td class="num">${fmt(r['Vres moy.'])}</td>
    <td class="num">${fmt(r['Ares moy.'])}</td>
  </tr>`).join('');

  const dictionary = document.querySelector('#dictionary .dictionary-grid');
  dictionary.innerHTML = manifest
    .filter((m) => m.file && m.description && m.sheet !== 'LISEZ_MOI')
    .map((m) => `<div><code>${m.sheet}</code><span>${m.description}</span></div>`)
    .join('');

  const excluded = manifest.find((m) => m.sheet === '__exclus__');
  if (excluded) {
    document.getElementById('exclusions').textContent =
      `Not exported to this public site: ${excluded.description}. The full workbook is not published.`;
  }
}

/* ---------- 2. Long-run trends ---------- */

async function renderTrends() {
  const source = document.getElementById('trend-source').value;
  const target = document.getElementById('trend-target').value;
  const gran = document.getElementById('trend-gran').value;
  const [rows, slopes] = await Promise.all([
    load(SERIES_FILE[gran] || 'series_semestre'),
    load('tendances')
  ]);

  const records = rows.filter((r) => r.source === source);
  const x = records.map((r) => r.t);
  const value = records.map((r) => r[`${target}_w`]);
  const se = records.map((r) => r[`${target}_se`]);
  const color = COLORS[target];
  const rgba = target.startsWith('A') ? 'rgba(217,138,36,.16)' : 'rgba(15,139,141,.16)';
  const traces = [
    {
      x,
      y: value.map((v, i) => v - se[i]),
      type: 'scatter',
      mode: 'lines',
      line: { color: 'transparent' },
      hoverinfo: 'skip',
      showlegend: false
    },
    {
      x,
      y: value.map((v, i) => v + se[i]),
      type: 'scatter',
      mode: 'lines',
      line: { color: 'transparent' },
      fill: 'tonexty',
      fillcolor: rgba,
      hoverinfo: 'skip',
      showlegend: false,
      name: '95% CI'
    },
    {
      x,
      y: value,
      type: 'scatter',
      mode: 'lines',
      line: { color, width: 2.2 },
      name: TARGETS[target],
      hovertemplate: '%{y:.4f}<extra></extra>'
    }
  ];

  const fit = slopes.find((s) =>
    s.source === source && s.cible === target && s.granularity === gran
  );
  if (fit && x.length) {
    const slope = fit.slope_per_decade / 10;
    const mid = (fit.t_start + fit.t_end) / 2;
    const ymid = (fit.first5 + fit.last5) / 2;
    const line = [x[0], x[x.length - 1]].map((t) => ymid + slope * (t - mid));
    traces.push({
      x: [x[0], x[x.length - 1]],
      y: line,
      type: 'scatter',
      mode: 'lines',
      line: { color: '#172733', width: 1.6, dash: 'dash' },
      name: 'Fitted slope'
    });
  }

  plot('chart-trend', traces, baseLayout({
    title: {
      text: `${SOURCES[source]} — ${TARGETS[target]} (${gran === 'month' ? 'monthly' : 'semester'})`,
      font: { size: 14 }
    },
    xaxis: { title: { text: 'Year' }, gridcolor: '#eef1f0' },
    yaxis: {
      title: { text: 'V / A (0–1)' },
      gridcolor: '#eef1f0',
      tickformat: '.3f'
    }
  }));

  const kpis = document.getElementById('trend-kpis');
  kpis.innerHTML = fit ? `
    <div class="kpi"><b>${fmt(fit.slope_per_decade * 1000, 2)} ‰</b> per decade</div>
    <div class="kpi"><b>${fmtP(fit.p_hac)}</b> p (HAC)</div>
    <div class="kpi"><b>${fmt(fit.first5, 4)} → ${fmt(fit.last5, 4)}</b> first 5 → last 5 years</div>
    <div class="kpi"><b>${fmt(fit.corr_series_dedup_vs_dups, 3)}</b> correlation with / without duplicates</div>
  ` : '';

  const targets = ['V', 'A', 'Vres', 'Ares'];
  const slopeTraces = Object.keys(SOURCES).map((src) => ({
    type: 'bar',
    name: SOURCES[src],
    x: targets.map((t) => TARGETS[t]),
    y: targets.map((t) => {
      const s = slopes.find((row) =>
        row.source === src && row.cible === t && row.granularity === gran
      );
      return s ? s.slope_per_decade * 1000 : null;
    }),
    error_y: {
      type: 'data',
      array: targets.map((t) => {
        const s = slopes.find((row) =>
          row.source === src && row.cible === t && row.granularity === gran
        );
        return s ? s.slope_se_hac * 1000 : 0;
      }),
      visible: true,
      color: '#172733',
      thickness: 1.2
    },
    marker: { color: src === 'uk_commons' ? '#2f6f97' : '#d98a24' },
    hovertemplate: '%{y:.2f} ‰/decade<extra>%{fullData.name}</extra>'
  }));
  plot('chart-slopes', slopeTraces, baseLayout({
    title: { text: 'Slope per decade (‰ on the 0–1 scale)', font: { size: 13 } },
    yaxis: { title: { text: '‰ / decade' }, gridcolor: '#eef1f0' },
    legend: { orientation: 'h', y: 1.2, x: 0 }
  }));
}

/* ---------- 3. Interactive calendar ---------- */

const SCALE = [
  [-6, [27, 79, 114]], [-3, [91, 155, 180]], [-1, [188, 215, 222]],
  [0, [247, 245, 239]], [1, [242, 201, 160]], [3, [223, 138, 90]], [6, [156, 47, 47]]
];

function colorFor(z) {
  const v = Math.max(-6, Math.min(6, Number(z) || 0));
  for (let i = 0; i < SCALE.length - 1; i++) {
    const [a, ca] = SCALE[i];
    const [b, cb] = SCALE[i + 1];
    if (v <= b) {
      const k = (v - a) / (b - a);
      const rgb = ca.map((c, j) => Math.round(c + k * (cb[j] - c)));
      return `rgb(${rgb.join(',')})`;
    }
  }
  return 'rgb(156,47,47)';
}

function tooltipShow(event, html) {
  const tip = document.getElementById('tooltip');
  tip.innerHTML = html;
  tip.hidden = false;
  tooltipMove(event);
}

function tooltipMove(event) {
  const tip = document.getElementById('tooltip');
  if (tip.hidden) return;
  const x = Math.min(event.clientX + 14, window.innerWidth - tip.offsetWidth - 10);
  const y = Math.max(8, Math.min(event.clientY + 14, window.innerHeight - tip.offsetHeight - 10));
  tip.style.left = `${x}px`;
  tip.style.top = `${y}px`;
}

function tooltipHide() {
  document.getElementById('tooltip').hidden = true;
}

let calendarData = [];
let calendarAnomalies = [];

async function renderCalendar() {
  const [stl, anomalies] = await Promise.all([load('stl_mensuel'), load('anomalies')]);
  const source = document.getElementById('cal-source').value;
  const target = document.getElementById('cal-target').value;
  const mode = document.getElementById('cal-mode').value;
  const container = document.getElementById('calendar');

  calendarData = mode === 'stl'
    ? stl.filter((r) => r.source === source && r.cible === target)
    : anomalies
      .filter((r) => r.source === source && r.cible === target)
      .map((r) => ({
        mois: r.month,
        cible: r.cible,
        z_robuste: r.z,
        obs: r.moyenne_mois,
        residu: r['résidu_STL'],
        n_discours: r.n_discours,
        valide: true
      }));
  calendarAnomalies = anomalies.filter((r) => r.source === source);

  const byMonth = new Map(calendarData.map((r) => [r.mois, r]));
  const years = calendarData.map((r) => Number(r.mois.slice(0, 4)));
  const minYear = years.length ? Math.min(...years) : 1988;
  const maxYear = years.length ? Math.max(...years) : 2024;

  let html = '<div class="cal-head"></div>' +
    MONTHS.map((m) => `<div class="cal-head">${m}</div>`).join('');
  for (let year = minYear; year <= maxYear; year++) {
    html += `<div class="cal-year">${year}</div>`;
    for (let month = 1; month <= 12; month++) {
      const key = `${year}-${String(month).padStart(2, '0')}`;
      const record = byMonth.get(key);
      if (!record) {
        html += '<span class="cal-cell cal-empty" aria-hidden="true"></span>';
      } else if (!isValid(record)) {
        html += `<button type="button" class="cal-cell cal-missing" aria-label="${MONTHS_LONG[month - 1]} ${year}: fewer than 100 speeches" data-missing="1"></button>`;
      } else {
        html += `<button type="button" class="cal-cell" aria-label="${MONTHS_LONG[month - 1]} ${year}: z ${fmt(record.z_robuste, 2)}" data-key="${key}" style="background:${colorFor(record.z_robuste)}"></button>`;
      }
    }
  }
  container.innerHTML = html;

  document.getElementById('cal-title').textContent =
    `${SOURCES[source]} — ${TARGETS[target]} · ${mode === 'stl' ? 'all months' : 'anomalies only'}`;
  document.getElementById('cal-subtitle').textContent = mode === 'stl'
    ? `${calendarData.filter(isValid).length} valid months (at least 100 speeches). Click a cell for details.`
    : `${calendarData.length} months with |z| > 3. Click a cell for details.`;
  document.querySelector('#cal-detail').innerHTML =
    '<div class="cal-placeholder"><span aria-hidden="true">↖</span><p>Select a month on the map to see its score, composition check and proposed historical event.</p></div>';

  renderAnomaliesChart();
}

function showCalendarDetail(key) {
  const record = calendarData.find((r) => r.mois === key);
  const detail = document.getElementById('cal-detail');
  if (!record) return;
  const [year, month] = key.split('-').map(Number);
  const anomaly = calendarAnomalies.find((r) =>
    r.month === key && r.cible === (record.cible || document.getElementById('cal-target').value)
  );
  let extra = '';
  if (anomaly) {
    const support = anomaly.support || 'unclassified';
    const cls = support.startsWith('text-supported') ? 'ok'
      : support.startsWith('genre') ? 'warn' : 'bad';
    extra = `<hr><h4>${anomaly.proposed_event || 'No event identified'}</h4>
      <p><span class="pill ${cls}">${support}</span></p>
      <p class="caption">${anomaly.composition_note === 'no'
        ? 'Composition check: not explained by length or punctuation alone.'
        : 'Composition check: explained by length / punctuation.'}</p>
      <p class="caption">Distinctive raw words are not published (internal data).</p>`;
  } else {
    extra = '<hr><p class="caption">This month is not classified as an anomaly (|z| ≤ 3).</p>';
  }
  detail.innerHTML = `
    <h4>${MONTHS_LONG[month - 1]} ${year}</h4>
    <p class="caption">${TARGETS[record.cible || document.getElementById('cal-target').value] || ''} · ${SOURCES[document.getElementById('cal-source').value]}</p>
    <dl>
      <dt>Robust z</dt><dd>${fmt(record.z_robuste, 2)}</dd>
      <dt>STL residual</dt><dd>${fmt(record.residu, 5)}</dd>
      <dt>Month value</dt><dd>${fmt(record.obs, 4)}</dd>
      <dt>Speeches</dt><dd>${fmtInt(record.n_discours)}</dd>
      ${anomaly ? `<dt>Composition z</dt><dd>${fmt(anomaly['z_résidu_composition'], 2)}</dd>` : ''}
    </dl>${extra}`;
  detail.querySelectorAll('.cal-cell.selected').forEach((el) => el.classList.remove('selected'));
  const cell = document.querySelector(`.cal-cell[data-key="${key}"]`);
  if (cell) cell.classList.add('selected');
}

function setupCalendarEvents() {
  const container = document.getElementById('calendar');
  container.addEventListener('mousemove', tooltipMove);
  container.addEventListener('mouseover', (event) => {
    const cell = event.target.closest('.cal-cell[data-key]');
    if (!cell) return;
    const record = calendarData.find((r) => r.mois === cell.dataset.key);
    if (!record) return;
    const [year, month] = cell.dataset.key.split('-').map(Number);
    tooltipShow(event, `<b>${MONTHS_LONG[month - 1]} ${year}</b><br>z = ${fmt(record.z_robuste, 2)}<br>${fmtInt(record.n_discours)} speeches`);
  });
  container.addEventListener('mouseout', (event) => {
    if (event.target.closest('.cal-cell')) tooltipHide();
  });
  container.addEventListener('focusin', (event) => {
    const cell = event.target.closest('.cal-cell[data-key]');
    if (!cell) return;
    const record = calendarData.find((r) => r.mois === cell.dataset.key);
    if (!record) return;
    const rect = cell.getBoundingClientRect();
    tooltipShow({ clientX: rect.left + rect.width / 2, clientY: rect.bottom }, `<b>${cell.dataset.key}</b><br>z = ${fmt(record.z_robuste, 2)}`);
  });
  container.addEventListener('focusout', tooltipHide);
  container.addEventListener('click', (event) => {
    const cell = event.target.closest('.cal-cell[data-key]');
    if (cell) showCalendarDetail(cell.dataset.key);
  });
}

async function renderAnomaliesChart() {
  const source = document.getElementById('cal-source').value;
  const rows = calendarAnomalies;
  const categories = [...new Set(rows.map((r) => r.support))];
  const palette = ['#0f8b8d', '#d98a24', '#60717d', '#2f6f97'];
  const traces = categories.map((cat, i) => {
    const subset = rows.filter((r) => r.support === cat);
    return {
      type: 'scatter',
      mode: 'markers',
      name: cat,
      x: subset.map((r) => r.month),
      y: subset.map((r) => r.z),
      marker: {
        color: palette[i % palette.length],
        size: 8,
        opacity: .82,
        line: { color: '#fff', width: .6 }
      },
      text: subset.map((r) => r.proposed_event || ''),
      hovertemplate: '<b>%{x}</b><br>z = %{y:.2f}<br>%{text}<extra></extra>'
    };
  });
  plot('chart-anomalies', traces, baseLayout({
    title: { text: `${SOURCES[source]} — 138 anomalous months in total, |z| > 3`, font: { size: 13 } },
    xaxis: {
      title: { text: 'Month' },
      type: 'category',
      tickangle: -45,
      nticks: 18,
      gridcolor: '#eef1f0'
    },
    yaxis: {
      title: { text: 'Robust z of STL residual' },
      gridcolor: '#eef1f0',
      zeroline: true,
      zerolinecolor: '#c9d1d3'
    },
    shapes: [3, -3].map((z) => ({
      type: 'line',
      xref: 'paper',
      x0: 0,
      x1: 1,
      y0: z,
      y1: z,
      line: { color: '#c9d1d3', width: 1, dash: 'dot' }
    })),
    hovermode: 'closest'
  }));
}

function setupCaseFilters() {
  const buttons = document.querySelectorAll('[data-case-filter]');
  const cases = document.querySelectorAll('.case');
  buttons.forEach((button) => {
    button.addEventListener('click', () => {
      const filter = button.dataset.caseFilter;
      buttons.forEach((b) => b.classList.remove('active'));
      button.classList.add('active');
      cases.forEach((card) => {
        card.hidden = filter !== 'all' && card.dataset.support !== filter;
      });
    });
  });
}

/* ---------- 4. Elections ---------- */

function electionSeries(rows, group, target) {
  return rows.filter((r) => r.group === group && r.cible === target);
}

function renderElectionCompare(rows, target) {
  const uk = electionSeries(rows, 'uk', target);
  const us = electionSeries(rows, 'us_all', target);
  const bounds = [...uk, ...us].map((r) => [r.lo, r.hi]).flat()
    .filter((v) => Number.isFinite(v));
  let yaxis = { title: { text: 'STL residual' }, gridcolor: '#eef1f0' };
  if (bounds.length) {
    const lo = Math.min(...bounds);
    const hi = Math.max(...bounds);
    const pad = Math.max((hi - lo) * .12, 1e-4);
    yaxis.range = [lo - pad, hi + pad];
  }
  const traces = [
    {
      x: uk.map((r) => r.k),
      y: uk.map((r) => r.mean),
      type: 'scatter',
      mode: 'lines+markers',
      name: SOURCES.uk_commons,
      line: { color: '#2f6f97', width: 2.6 },
      marker: { size: 5 },
      hovertemplate: 'k = %{x}<br>%{y:.4f}<extra>House of Commons</extra>'
    },
    {
      x: us.map((r) => r.k),
      y: us.map((r) => r.mean),
      type: 'scatter',
      mode: 'lines+markers',
      name: SOURCES.us_congress,
      line: { color: '#d98a24', width: 2.6, dash: 'dot' },
      marker: { size: 5 },
      hovertemplate: 'k = %{x}<br>%{y:.4f}<extra>Congress</extra>'
    }
  ];
  plot('chart-elections-compare', traces, baseLayout({
    title: {
      text: `Election event study — ${TARGETS[target]} · same scale for both chambers`,
      font: { size: 13 }
    },
    xaxis: {
      title: { text: 'Month relative to election (0 = election)' },
      dtick: 2,
      gridcolor: '#eef1f0',
      zeroline: true,
      zerolinecolor: '#c9d1d3'
    },
    yaxis,
    shapes: [{
      type: 'rect',
      xref: 'x',
      x0: -3,
      x1: -1,
      yref: 'paper',
      y0: 0,
      y1: 1,
      fillcolor: 'rgba(15,139,141,.07)',
      line: { width: 0 },
      layer: 'below'
    }],
    annotations: [{
      x: -2,
      y: 1.04,
      yref: 'paper',
      text: 'campaign',
      showarrow: false,
      font: { size: 10, color: '#60717d' }
    }],
    legend: { orientation: 'h', y: 1.16, x: 0 }
  }));
}

async function renderElections() {
  const [windowRows, placebo, trous] = await Promise.all([
    load('elections_fenetre'),
    load('elections_placebo'),
    load('elections_trous')
  ]);
  const group = document.getElementById('elec-group').value;
  const target = document.getElementById('elec-target').value;
  const rows = electionSeries(windowRows, group, target);
  const color = COLORS[target];
  const rgba = target.startsWith('A') ? 'rgba(217,138,36,.16)' : 'rgba(15,139,141,.16)';

  renderElectionCompare(windowRows, target);

  plot('chart-elections', [
    {
      x: rows.map((r) => r.k),
      y: rows.map((r) => r.lo),
      type: 'scatter',
      mode: 'lines',
      line: { color: 'transparent' },
      hoverinfo: 'skip',
      showlegend: false
    },
    {
      x: rows.map((r) => r.k),
      y: rows.map((r) => r.hi),
      type: 'scatter',
      mode: 'lines',
      line: { color: 'transparent' },
      fill: 'tonexty',
      fillcolor: rgba,
      hoverinfo: 'skip',
      showlegend: false,
      name: '95% CI'
    },
    {
      x: rows.map((r) => r.k),
      y: rows.map((r) => r.mean),
      type: 'scatter',
      mode: 'lines+markers',
      line: { color, width: 2.4 },
      marker: { size: 6 },
      name: TARGETS[target]
    }
  ], baseLayout({
    title: {
      text: `Mean STL residual by month relative to the election — ${GROUPS[group] || group} · ${TARGETS[target]}`,
      font: { size: 13 }
    },
    xaxis: {
      title: { text: 'Month relative to election (0 = election)' },
      dtick: 2,
      gridcolor: '#eef1f0',
      zeroline: true,
      zerolinecolor: '#c9d1d3'
    },
    yaxis: { title: { text: 'STL residual' }, gridcolor: '#eef1f0', tickformat: '.4f' },
    annotations: [{
      x: 0,
      y: 0,
      yref: 'paper',
      text: 'election',
      showarrow: false,
      font: { size: 10, color: '#60717d' }
    }]
  }));

  const tbody = document.querySelector('#placebo-table tbody');
  tbody.innerHTML = placebo
    .filter((r) => r.group === group)
    .sort((a, b) =>
      Number(a['p placebo (bilatéral)']) - Number(b['p placebo (bilatéral)'])
    )
    .map((r) => {
      const p = Number(r['p placebo (bilatéral)']);
      const cls = p < 0.01 ? 'ok' : p < 0.05 ? 'warn' : '';
      return `<tr><td>${TARGETS[r.cible]}</td><td>${r['fenêtre']}</td><td class="num">${fmt(r['effet'], 4)}</td>
        <td class="num"><span class="pill ${cls}">${fmtP(p)}</span></td></tr>`;
    }).join('');

  const positions = [
    ['discours mois -2', '−2'],
    ['discours mois -1', '−1'],
    ['discours mois +0', '0'],
    ['discours mois +1', '+1'],
    ['discours mois +2', '+2']
  ];
  const series = ['uk_commons', 'us_congress'].map((src, i) => {
    const subset = trous.filter((r) => r.source === src);
    const values = positions.map(([key]) => subset.map((r) => Number(r[key])));
    const means = values.map((v) => v.reduce((a, b) => a + b, 0) / (v.length || 1));
    return {
      type: 'bar',
      name: SOURCES[src],
      x: positions.map((p) => p[1]),
      y: means,
      error_y: {
        type: 'array',
        array: values.map((v, j) => Math.max(...v) - means[j]),
        visible: true,
        color: '#60717d',
        thickness: 1
      },
      marker: { color: i === 0 ? '#2f6f97' : '#d98a24' },
      hovertemplate: '%{y:.0f} speeches on average<extra>%{fullData.name}</extra>'
    };
  });
  plot('chart-trous', series, baseLayout({
    title: { text: 'Mean speech counts around elections (bars: min–max)', font: { size: 12 } },
    margin: { l: 48, r: 8, t: 34, b: 40 },
    barmode: 'group',
    xaxis: { title: { text: 'Month relative to election' }, gridcolor: '#eef1f0' },
    yaxis: { title: { text: 'Speeches' }, gridcolor: '#eef1f0' }
  }));
}

/* ---------- 5. Seasonality ---------- */

async function renderSeason() {
  const [profil, periodicite, acf] = await Promise.all([
    load('profil_saisonnier'),
    load('periodicite'),
    load('autocorrelation')
  ]);
  const source = document.getElementById('seas-source').value;
  const target = document.getElementById('seas-target').value;

  const rows = profil.filter((r) => r.source === source && r.cible === target);
  const rgba = target.startsWith('A') ? 'rgba(217,138,36,.16)' : 'rgba(15,139,141,.16)';
  plot('chart-season', [
    {
      x: rows.map((r) => r.mois),
      y: rows.map((r) => r.lo),
      type: 'scatter',
      mode: 'lines',
      line: { color: 'transparent' },
      hoverinfo: 'skip',
      showlegend: false
    },
    {
      x: rows.map((r) => r.mois),
      y: rows.map((r) => r.hi),
      type: 'scatter',
      mode: 'lines',
      line: { color: 'transparent' },
      fill: 'tonexty',
      fillcolor: rgba,
      hoverinfo: 'skip',
      showlegend: false,
      name: '95% CI'
    },
    {
      x: rows.map((r) => r.mois),
      y: rows.map((r) => r['écart moyen']),
      type: 'scatter',
      mode: 'lines+markers',
      line: { color: COLORS[target], width: 2.2 },
      marker: { size: 6 },
      name: TARGETS[target]
    }
  ], baseLayout({
    title: {
      text: `${SOURCES[source]} — deviation from trend by calendar month`,
      font: { size: 13 }
    },
    xaxis: {
      title: { text: 'Calendar month' },
      tickmode: 'array',
      tickvals: [1, 4, 7, 10, 12],
      ticktext: ['Jan', 'Apr', 'Jul', 'Oct', 'Dec'],
      gridcolor: '#eef1f0'
    },
    yaxis: {
      title: { text: 'Deviation' },
      gridcolor: '#eef1f0',
      zeroline: true,
      zerolinecolor: '#c9d1d3',
      tickformat: '.4f'
    }
  }));

  const expected = ['12 mois', '24 mois', '48 mois', '60 mois'];
  const expectedLabels = ['12 mo', '24 mo', '48 mo', '60 mo'];
  const per = periodicite.filter((r) => r.source === source && r.cible === target);
  plot('chart-periodo', [{
    type: 'bar',
    x: expectedLabels,
    y: expected.map((label) => {
      const row = per.find((r) => r['période attendue'] === label);
      return row ? row['puissance LS'] : null;
    }),
    marker: {
      color: expected.map((label) => {
        const row = per.find((r) => r['période attendue'] === label);
        return row && Number(row['p (null adapté)']) < 0.05 ? '#0f8b8d' : '#cbd3d6';
      })
    },
    text: expected.map((label) => {
      const row = per.find((r) => r['période attendue'] === label);
      return row ? `p = ${fmtP(row['p (null adapté)'])}` : '';
    }),
    textposition: 'outside',
    cliponaxis: false,
    hovertemplate: '%{x}<br>power %{y:.3f}<br>%{text}<extra></extra>'
  }], baseLayout({
    title: { text: 'Lomb–Scargle power — green if significant (p < 0.05)', font: { size: 13 } },
    yaxis: { title: { text: 'Power' }, gridcolor: '#eef1f0' },
    margin: { l: 52, r: 12, t: 34, b: 48 }
  }));

  const acfRows = acf.filter((r) => r.source === source && r.cible === target);
  plot('chart-acf', [{
    type: 'scatter',
    mode: 'lines',
    x: acfRows.map((r) => r.lag),
    y: acfRows.map((r) => r.acf),
    line: { color: '#2f6f97', width: 2 },
    name: 'ACF'
  }], baseLayout({
    title: { text: `${SOURCES[source]} — ${TARGETS[target]}`, font: { size: 13 } },
    xaxis: { title: { text: 'Lag (months)' }, dtick: 6, gridcolor: '#eef1f0' },
    yaxis: {
      title: { text: 'Autocorrelation' },
      gridcolor: '#eef1f0',
      zeroline: true,
      zerolinecolor: '#c9d1d3'
    },
    shapes: [0.105, -0.105].map((y) => ({
      type: 'line',
      xref: 'paper',
      x0: 0,
      x1: 1,
      y0: y,
      y1: y,
      line: { color: '#c9d1d3', width: 1, dash: 'dot' }
    }))
  }));
}

/* ---------- 6. Measurement check ---------- */

async function renderNrc() {
  const [gap, semester] = await Promise.all([
    load('nrc_ecart'),
    load('nrc_ecart_semestre')
  ]);
  const labels = ['UK · V', 'UK · A', 'US · V', 'US · A'];
  const keys = [
    ['uk_commons', 'V'],
    ['uk_commons', 'A'],
    ['us_congress', 'V'],
    ['us_congress', 'A']
  ];
  const find = (src, cible) => gap.find((r) => r.source === src && r.cible === cible);
  plot('chart-nrc-bars', [
    {
      type: 'bar',
      name: 'raw',
      x: labels,
      y: keys.map(([s, c]) => find(s, c)?.['Spearman NRC / modèle']),
      marker: { color: '#0f8b8d' },
      hovertemplate: '%{y:.2f}<extra>raw</extra>'
    },
    {
      type: 'bar',
      name: 'residual',
      x: labels,
      y: keys.map(([s, c]) => find(s, c)?.['Spearman NRC / modèle résidu']),
      marker: { color: '#d98a24' },
      hovertemplate: '%{y:.2f}<extra>residual</extra>'
    }
  ], baseLayout({
    title: { text: 'Spearman NRC / model (speech by speech)', font: { size: 13 } },
    barmode: 'group',
    yaxis: { title: { text: 'Spearman ρ' }, range: [0, 1], gridcolor: '#eef1f0' }
  }));

  plot('chart-nrc-scatter', ['uk_commons', 'us_congress'].map((src) => {
    const rows = semester.filter((r) => r.source === src);
    return {
      type: 'scatter',
      mode: 'markers',
      name: SOURCES[src],
      x: rows.map((r) => r.z_nrc_V),
      y: rows.map((r) => r.z_mod_V),
      marker: {
        size: 6,
        opacity: .7,
        color: src === 'uk_commons' ? '#2f6f97' : '#d98a24'
      },
      text: rows.map((r) => `${r.semester} · ρ ${fmt(r.spearman_V, 2)}`),
      hovertemplate: '%{text}<extra>%{fullData.name}</extra>'
    };
  }).concat([{
    type: 'scatter',
    mode: 'lines',
    name: 'y = x',
    x: [-1.2, 1.2],
    y: [-1.2, 1.2],
    line: { color: '#c9d1d3', dash: 'dash', width: 1 },
    hoverinfo: 'skip'
  }]), baseLayout({
    title: { text: 'Semester-level z-means — valence', font: { size: 13 } },
    xaxis: { title: { text: 'NRC z' }, gridcolor: '#eef1f0' },
    yaxis: { title: { text: 'Model z' }, gridcolor: '#eef1f0' }
  }));

  await renderContrib();
}

async function renderContrib() {
  const name = document.getElementById('nrc-source').value;
  const rows = await load(name);
  const diff = name.endsWith('moins_us');
  const key = diff ? 'uk_minus_us' : 'contribution';
  const sorted = rows.slice().sort((a, b) => b[key] - a[key]).slice(0, 12).reverse();
  plot('chart-contrib', [{
    type: 'bar',
    orientation: 'h',
    y: sorted.map((r) => r.term),
    x: sorted.map((r) => r[key] * 1000),
    marker: { color: sorted.map((r) => Number(r.protocole) ? '#d98a24' : '#0f8b8d') },
    text: sorted.map((r) => `${r[key] >= 0 ? '+' : ''}${fmt(r[key] * 1000, 2)}`),
    textposition: 'outside',
    cliponaxis: false,
    hovertemplate: '%{y}<br>%{x:.2f} ‰<extra></extra>'
  }], baseLayout({
    title: {
      text: diff
        ? 'Terms explaining the UK − US gap (orange = procedural formula)'
        : 'Top 12 lexical contributors to valence (orange = procedural formula)',
      font: { size: 13 }
    },
    margin: { l: 130, r: 55, t: 40, b: 48 },
    xaxis: { title: { text: 'Contribution (‰)' }, gridcolor: '#eef1f0' },
    yaxis: { gridcolor: '#eef1f0', automargin: true }
  }));
}

/* ---------- Initialisation ---------- */

function bind(id, handler) {
  document.getElementById(id).addEventListener('change', () => handler().catch(console.error));
}

async function init() {
  setupCalendarEvents();
  setupCaseFilters();
  bind('trend-source', renderTrends);
  bind('trend-target', renderTrends);
  bind('trend-gran', renderTrends);
  bind('cal-source', renderCalendar);
  bind('cal-target', renderCalendar);
  bind('cal-mode', renderCalendar);
  bind('elec-group', renderElections);
  bind('elec-target', renderElections);
  bind('seas-source', renderSeason);
  bind('seas-target', renderSeason);
  bind('nrc-source', renderContrib);

  const tasks = [renderData, renderTrends, renderCalendar, renderElections, renderSeason, renderNrc];
  for (const task of tasks) {
    try {
      await task();
    } catch (error) {
      console.error('Rendering error:', error);
    }
  }
}

document.addEventListener('DOMContentLoaded', () => { init().catch(console.error); });
