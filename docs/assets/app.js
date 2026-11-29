/* Parliaments in Perspective — static explorer of aggregated results.
   No speech text is loaded by this page. */

const SOURCES = {
  uk_commons: 'House of Commons (UK)',
  us_congress: 'Congress (US)',
  assemblee: 'National Assembly (FR)',
  senat: 'Senate (FR)'
};
const SHORT = { uk_commons: 'UK', us_congress: 'US', assemblee: 'FR Assembly', senat: 'FR Senate' };
const CHAMBER_COLOR = { uk_commons: '#2f6f97', us_congress: '#d98a24', assemblee: '#0f8b8d', senat: '#8a4f9e' };
const TARGETS = {
  V: 'Valence',
  A: 'Arousal',
  Vres: 'Valence (adjusted)',
  Ares: 'Arousal (adjusted)'
};
const PARLIAMENTS = {
  'Communes (UK)': 'House of Commons (UK)',
  'Congrès (US)': 'Congress (US)',
  'Assemblée nationale': 'National Assembly (FR)',
  'Sénat': 'Senate (FR)'
};
const GROUPS = {
  uk: ['uk_commons', 'House of Commons — 8 general elections'],
  us_pres: ['us_congress', 'Congress — 8 presidential elections'],
  us_mid: ['us_congress', 'Congress — 8 midterms'],
  us_all: ['us_congress', 'Congress — 16 elections'],
  fr_an: ['assemblee', 'National Assembly — 4 legislative elections'],
  fr_se_pres: ['senat', 'Senate — 5 presidential elections'],
  fr_se_sen: ['senat', 'Senate — 9 Senate elections']
};
const COMPARE_GROUPS = ['uk', 'us_all', 'fr_an', 'fr_se_pres'];
const SUPPORT = {
  'text-supported': ['Confirmed by the words', '#0f8b8d'],
  'genre / procedure': ['Routine or procedure', '#d98a24'],
  presumed: ['Plausible event, not confirmed', '#8a9aa5'],
  'no event identified': ['No event identified', '#c9d1d3']
};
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
  modeBarButtonsToRemove: ['lasso2d', 'select2d', 'sendDataToCloud', 'autoScale2d'],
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

function fmtSigned(value, digits = 1) {
  const v = Number(value);
  return `${v > 0 ? '+' : v < 0 ? '−' : ''}${fmt(Math.abs(v), digits)}`;
}

function fmtChance(value) {
  if (value === null || value === undefined) return '—';
  const p = Number(value) * 100;
  if (p < 0.1) return '< 0.1%';
  return `${fmt(p, p < 10 ? 1 : 0)}%`;
}

function isValid(record) {
  return record.valide === true || record.valide === 1;
}

function rgba(hex, a) {
  const n = parseInt(hex.slice(1), 16);
  return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`;
}

function title(text, size = 13) {
  return { text, x: 0.01, xanchor: 'left', y: 0.98, yanchor: 'top', font: { size, color: '#172733' } };
}

function baseLayout(extra = {}) {
  return Object.assign({
    margin: { l: 64, r: 18, t: 78, b: 56 },
    paper_bgcolor: '#ffffff',
    plot_bgcolor: '#ffffff',
    font: {
      family: '-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif',
      size: 12,
      color: '#60717d'
    },
    hovermode: 'closest',
    legend: { orientation: 'h', x: 0, xanchor: 'left', y: 1.02, yanchor: 'bottom', font: { size: 11 } },
    xaxis: { gridcolor: '#eef1f0', zeroline: false },
    yaxis: { gridcolor: '#eef1f0', zeroline: false }
  }, extra);
}

function plot(id, traces, layout) {
  const el = document.getElementById(id);
  if (!el) return;
  if (typeof Plotly === 'undefined') {
    el.innerHTML = '<p class="caption chart-fallback">The chart library could not be loaded (an Internet connection is needed).</p>';
    return;
  }
  Plotly.react(el, traces, layout, CONFIG);
}

function band(x, lo, hi, color, name = '95% range') {
  return [
    { x, y: lo, type: 'scatter', mode: 'lines', line: { color: 'transparent' }, hoverinfo: 'skip', showlegend: false },
    {
      x, y: hi, type: 'scatter', mode: 'lines', line: { color: 'transparent' }, fill: 'tonexty',
      fillcolor: rgba(color, 0.16), hoverinfo: 'skip', showlegend: false, name
    }
  ];
}

/* ---------- 1. Chambers ---------- */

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
    <td class="num">${fmt(r['« ? » (% discours)'], 1)}%</td>
    <td class="num">${fmt(r['V moy.'])}</td>
    <td class="num">${fmt(r['A moy.'])}</td>
  </tr>`).join('');

  const dictionary = document.querySelector('#dictionary .dictionary-grid');
  dictionary.innerHTML = manifest
    .filter((m) => m.file && m.description && m.sheet !== 'LISEZ_MOI')
    .map((m) => `<div><code>${m.file}</code><span>${m.description}</span></div>`)
    .join('');

  const excluded = manifest.find((m) => m.sheet === '__exclus__');
  if (excluded) {
    document.getElementById('exclusions').textContent =
      `Deliberately not published: ${excluded.description}, and the full results workbook.`;
  }
}

/* ---------- 2. Elections ---------- */

function electionSeries(rows, group, target) {
  return rows.filter((r) => r.group === group && r.cible === target).sort((a, b) => a.k - b.k);
}

function windowShapes() {
  return [{
    type: 'rect', xref: 'x', x0: -3.5, x1: -0.5, yref: 'paper', y0: 0, y1: 1,
    fillcolor: 'rgba(96,113,125,.08)', line: { width: 0 }, layer: 'below'
  }, {
    type: 'line', xref: 'x', x0: 0, x1: 0, yref: 'paper', y0: 0, y1: 1,
    line: { color: '#9aa7ae', width: 1, dash: 'dot' }
  }];
}

let compareGroup = 'uk';

function renderElectionCompare(rows, target) {
  const g = compareGroup;
  const src = GROUPS[g][0];
  const color = CHAMBER_COLOR[src];
  const s = electionSeries(rows, g, target);
  // common vertical scale across the four chambers, so amplitudes stay comparable
  const all = COMPARE_GROUPS.flatMap((k) => electionSeries(rows, k, target).map((r) => r.mean))
    .filter((v) => Number.isFinite(v));
  const lo = Math.min(...all);
  const hi = Math.max(...all);
  const pad = (hi - lo) * 0.12 || 0.001;
  const x = s.map((r) => r.k);
  plot('chart-elections-compare', [{
    x, y: s.map((r) => r.mean), type: 'scatter', mode: 'lines+markers', connectgaps: false,
    name: GROUPS[g][1], line: { color, width: 2.6 }, marker: { size: 6 },
    customdata: s.map((r) => r.n_elections),
    hovertemplate: 'month %{x}<br>gap %{y:.4f}<br>%{customdata} election(s) measured<extra></extra>'
  }], baseLayout({
    title: title(`${GROUPS[g][1]} · ${TARGETS[target]}: gap from the usual level`),
    showlegend: false,
    margin: { l: 64, r: 18, t: 48, b: 56 },
    xaxis: {
      title: { text: 'Months relative to the election (0 = election month)' },
      dtick: 2, gridcolor: '#eef1f0', range: [-12.5, 6.5]
    },
    yaxis: {
      title: { text: 'Gap (0–1 scale)' }, gridcolor: '#eef1f0', zeroline: true, zerolinecolor: '#c9d1d3',
      tickformat: '.3f', range: [lo - pad, hi + pad]
    },
    shapes: windowShapes(),
    annotations: [{ x: -2, y: 1, yref: 'paper', yanchor: 'top', text: '3 months before', showarrow: false, font: { size: 10, color: '#60717d' } }]
  }));
}

function setupElectionTabs() {
  const tabs = document.querySelectorAll('#elec-tabs [data-group]');
  tabs.forEach((tab) => {
    tab.addEventListener('click', async () => {
      compareGroup = tab.dataset.group;
      tabs.forEach((t) => {
        const on = t === tab;
        t.classList.toggle('active', on);
        t.setAttribute('aria-selected', on ? 'true' : 'false');
      });
      const rows = await load('elections_fenetre');
      renderElectionCompare(rows, document.getElementById('elec-target').value);
    });
  });
}

async function renderElections() {
  const [windowRows, placebo, gaps] = await Promise.all([
    load('elections_fenetre'),
    load('elections_placebo'),
    load('elections_trous')
  ]);
  const group = document.getElementById('elec-group').value;
  const target = document.getElementById('elec-target').value;
  const rows = electionSeries(windowRows, group, target);
  const color = CHAMBER_COLOR[GROUPS[group][0]];

  renderElectionCompare(windowRows, target);

  const x = rows.map((r) => r.k);
  plot('chart-elections', [
    ...band(x, rows.map((r) => r.lo), rows.map((r) => r.hi), color),
    {
      x, y: rows.map((r) => r.mean), type: 'scatter', mode: 'lines+markers', connectgaps: false,
      line: { color, width: 2.4 }, marker: { size: 6 }, name: TARGETS[target],
      customdata: rows.map((r) => r.n_elections),
      hovertemplate: 'month %{x}<br>gap %{y:.4f}<br>%{customdata} election(s) measured<extra></extra>'
    }
  ], baseLayout({
    title: title(`${GROUPS[group][1]} · ${TARGETS[target]} (band: 95% range)`),
    showlegend: false,
    xaxis: { title: { text: 'Months relative to the election (0 = election month)' }, dtick: 2, gridcolor: '#eef1f0', range: [-12.5, 6.5] },
    yaxis: { title: { text: 'Gap (0–1 scale)' }, gridcolor: '#eef1f0', tickformat: '.3f', zeroline: true, zerolinecolor: '#c9d1d3' },
    shapes: windowShapes()
  }));

  const windows = { '[-3,-1]': '3 months before', '[0,+2]': 'election month + 2' };
  const tbody = document.querySelector('#placebo-table tbody');
  if (tbody) tbody.innerHTML = placebo
    .filter((r) => r.group === group)
    .sort((a, b) => Number(a['p placebo (bilatéral)']) - Number(b['p placebo (bilatéral)']))
    .map((r) => {
      const p = Number(r['p placebo (bilatéral)']);
      const cls = p < 0.01 ? 'ok' : p < 0.05 ? 'warn' : '';
      return `<tr><td>${TARGETS[r.cible]}</td><td>${windows[r['fenêtre']] || r['fenêtre']}</td>
        <td class="num">${fmtSigned(r['effet'] * 1000, 1)}‰</td>
        <td class="num"><span class="pill ${cls}">${fmtChance(p)}</span></td></tr>`;
    }).join('');

  const positions = [
    ['discours mois -2', '2 months before'],
    ['discours mois -1', '1 month before'],
    ['discours mois +0', 'election month'],
    ['discours mois +1', '1 month after'],
    ['discours mois +2', '2 months after']
  ];
  const series = Object.keys(SOURCES).map((src) => {
    const subset = gaps.filter((r) => r.source === src);
    const values = positions.map(([key]) => subset.map((r) => Number(r[key]) || 0));
    const means = values.map((v) => v.reduce((a, b) => a + b, 0) / (v.length || 1));
    return {
      type: 'bar',
      name: SHORT[src],
      x: positions.map((p) => p[1]),
      y: means,
      error_y: {
        type: 'data', symmetric: false,
        array: values.map((v, j) => Math.max(...v) - means[j]),
        arrayminus: values.map((v, j) => means[j] - Math.min(...v)),
        visible: true, color: '#60717d', thickness: 1, width: 3
      },
      marker: { color: CHAMBER_COLOR[src] },
      hovertemplate: '%{y:.0f} speeches on average<extra>%{fullData.name}</extra>'
    };
  });
  plot('chart-gaps', series, baseLayout({
    title: title('Speeches sampled around elections (whiskers: lowest–highest)', 12),
    margin: { l: 52, r: 8, t: 70, b: 70 },
    barmode: 'group',
    xaxis: { type: 'category', gridcolor: '#eef1f0', tickangle: 0 },
    yaxis: { title: { text: 'Speeches' }, gridcolor: '#eef1f0', rangemode: 'tozero' }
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

function unusualLabel(z) {
  const v = Number(z);
  const a = Math.abs(v);
  const word = a > 3 ? 'unusual' : a > 2 ? 'notable' : 'ordinary';
  return `${fmtSigned(v, 1)} typical deviations · ${word}`;
}

async function renderCalendar() {
  const [stl, anomalies] = await Promise.all([load('stl_mensuel'), load('anomalies')]);
  const source = document.getElementById('cal-source').value;
  const target = document.getElementById('cal-target').value;
  const mode = document.getElementById('cal-mode').value;
  const container = document.getElementById('calendar');
  const baseTarget = target.replace('res', '');

  const allMonths = stl.filter((r) => r.source === source && r.cible === target);
  calendarAnomalies = anomalies.filter((r) => r.source === source);
  const flagged = new Set(calendarAnomalies.filter((r) => r.cible === baseTarget).map((r) => r.month));
  calendarData = mode === 'stl' ? allMonths : allMonths.filter((r) => flagged.has(r.mois));

  const byMonth = new Map(calendarData.map((r) => [r.mois, r]));
  const years = allMonths.map((r) => Number(r.mois.slice(0, 4)));
  const minYear = years.length ? Math.min(...years) : 1988;
  const maxYear = years.length ? Math.max(...years) : 2024;

  let html = '<div class="cal-head"></div>' + MONTHS.map((m) => `<div class="cal-head">${m}</div>`).join('');
  for (let year = minYear; year <= maxYear; year++) {
    html += `<div class="cal-year">${year}</div>`;
    for (let month = 1; month <= 12; month++) {
      const key = `${year}-${String(month).padStart(2, '0')}`;
      const record = byMonth.get(key);
      if (!record) {
        html += '<span class="cal-cell cal-empty" aria-hidden="true"></span>';
      } else if (!isValid(record)) {
        html += `<span class="cal-cell cal-missing" title="${MONTHS_LONG[month - 1]} ${year}: not sitting"></span>`;
      } else {
        const ring = flagged.has(key) ? ' flagged' : '';
        html += `<button type="button" class="cal-cell${ring}" aria-label="${MONTHS_LONG[month - 1]} ${year}: ${unusualLabel(record.z_robuste)}" data-key="${key}" style="background:${colorFor(record.z_robuste)}"></button>`;
      }
    }
  }
  container.innerHTML = html;

  document.getElementById('cal-title').textContent = `${SOURCES[source]} — ${TARGETS[target]}`;
  document.getElementById('cal-subtitle').textContent = mode === 'stl'
    ? `${calendarData.filter(isValid).length} months measured; outlined squares are the unusual months we examined. Click a month for details.`
    : `${calendarData.length} unusual months. Click a month for details.`;
  document.getElementById('cal-detail').innerHTML =
    '<div class="cal-placeholder"><p>Select a month to see how unusual it was and the event behind it.</p></div>';

  renderAnomaliesChart();
}

function showCalendarDetail(key) {
  const record = calendarData.find((r) => r.mois === key);
  const detail = document.getElementById('cal-detail');
  if (!record) return;
  const [year, month] = key.split('-').map(Number);
  const target = document.getElementById('cal-target').value;
  const baseTarget = target.replace('res', '');
  const anomaly = calendarAnomalies.find((r) => r.month === key && r.cible === baseTarget);
  let extra;
  if (anomaly) {
    const [label, color] = SUPPORT[anomaly.support] || [anomaly.support, '#c9d1d3'];
    extra = `<hr><h4>${anomaly.proposed_event || 'No event identified'}</h4>
      <p><span class="pill" style="background:${rgba(color, 0.16)};color:#172733">${label}</span></p>
      <p class="caption">${anomaly.composition_note === 'no'
        ? 'Not explained by speech length or punctuation.'
        : 'Largely explained by speech length or punctuation in that month.'}</p>`;
  } else {
    extra = '<hr><p class="caption">Not among the unusual months (beyond three typical deviations) for this measure.</p>';
  }
  detail.innerHTML = `
    <h4>${MONTHS_LONG[month - 1]} ${year}</h4>
    <p class="caption">${TARGETS[target]} · ${SOURCES[document.getElementById('cal-source').value]}</p>
    <dl>
      <dt>How unusual</dt><dd>${fmtSigned(record.z_robuste, 1)} typical deviations</dd>
      <dt>Month average</dt><dd>${fmt(record.obs, 4)}</dd>
      <dt>Speeches</dt><dd>${fmtInt(record.n_discours)}</dd>
    </dl>${extra}`;
  document.querySelectorAll('.cal-cell.selected').forEach((el) => el.classList.remove('selected'));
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
    tooltipShow(event, `<b>${MONTHS_LONG[month - 1]} ${year}</b><br>${unusualLabel(record.z_robuste)}<br>${fmtInt(record.n_discours)} speeches`);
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
    tooltipShow({ clientX: rect.left + rect.width / 2, clientY: rect.bottom }, `<b>${cell.dataset.key}</b><br>${unusualLabel(record.z_robuste)}`);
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
  const traces = Object.entries(SUPPORT).map(([key, [label, color]]) => {
    const subset = rows.filter((r) => r.support === key);
    return {
      type: 'scatter',
      mode: 'markers',
      name: `${label} (${subset.length})`,
      x: subset.map((r) => `${r.month}-15`),
      y: subset.map((r) => r.z),
      marker: {
        color, size: 9, opacity: 0.9,
        symbol: subset.map((r) => (r.cible === 'A' ? 'diamond' : 'circle')),
        line: { color: '#fff', width: 0.8 }
      },
      text: subset.map((r) => `${TARGETS[r.cible]} · ${r.proposed_event || 'no event identified'}`),
      hovertemplate: '<b>%{x|%B %Y}</b><br>%{y:+.1f} typical deviations<br>%{text}<extra></extra>'
    };
  });
  document.getElementById('anomalies-title').textContent =
    `${SOURCES[source]}: the ${rows.length} unusual months over time`;
  plot('chart-anomalies', traces, baseLayout({
    title: title('Circles = valence, diamonds = arousal · above the line = higher than usual, below = lower'),
    xaxis: { title: { text: 'Year' }, type: 'date', gridcolor: '#eef1f0' },
    yaxis: { title: { text: 'Typical deviations from usual' }, gridcolor: '#eef1f0', zeroline: true, zerolinecolor: '#c9d1d3' },
    shapes: [3, -3].map((z) => ({
      type: 'line', xref: 'paper', x0: 0, x1: 1, y0: z, y1: z,
      line: { color: '#c9d1d3', width: 1, dash: 'dot' }
    }))
  }));
}

async function renderAnomalySummary() {
  const anomalies = await load('anomalies');
  const confirmed = anomalies.filter((r) => r.support === 'text-supported').length;
  const routine = anomalies.filter((r) => r.support === 'genre / procedure').length;
  document.getElementById('anomalies-summary').textContent =
    `Across the four chambers, ${anomalies.length} unusual months: ${confirmed} confirmed by the words of the month, ` +
    `${routine} explained by routine or procedure, the rest plausible but unconfirmed. ` +
    'Event labels are our own summaries of each month’s distinctive words; no speech excerpt is published.';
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

/* ---------- 4. Long-run trends ---------- */

async function renderTrends() {
  const source = document.getElementById('trend-source').value;
  const target = document.getElementById('trend-target').value;
  const gran = document.getElementById('trend-gran').value;
  const [rows, slopes] = await Promise.all([load(SERIES_FILE[gran]), load('tendances')]);

  const records = rows.filter((r) => r.source === source && r.n_speeches >= (gran === 'month' ? 100 : 30))
    .sort((a, b) => a.t - b.t);
  const x = records.map((r) => r.t);
  const value = records.map((r) => r[`${target}_w`]);
  const se = records.map((r) => r[`${target}_se`]);
  const color = CHAMBER_COLOR[source];
  const traces = [
    ...band(x, value.map((v, i) => v - 1.96 * se[i]), value.map((v, i) => v + 1.96 * se[i]), color),
    {
      x, y: value, type: 'scatter', mode: 'lines', line: { color, width: 2.2 },
      name: TARGETS[target], hovertemplate: '%{x:.1f}<br>%{y:.4f}<extra></extra>'
    }
  ];

  const fit = slopes.find((s) => s.source === source && s.cible === target && s.granularity === gran);
  if (fit && x.length) {
    const slope = fit.slope_per_decade / 10;
    const mid = (fit.t_start + fit.t_end) / 2;
    const ymid = (fit.first5 + fit.last5) / 2;
    traces.push({
      x: [x[0], x[x.length - 1]],
      y: [x[0], x[x.length - 1]].map((t) => ymid + slope * (t - mid)),
      type: 'scatter', mode: 'lines', line: { color: '#172733', width: 1.6, dash: 'dash' },
      name: 'Average change', hoverinfo: 'skip'
    });
  }

  plot('chart-trend', traces, baseLayout({
    title: title(`${SOURCES[source]} — ${TARGETS[target]}, by ${gran === 'month' ? 'month' : 'semester'} (band: 95% range)`),
    xaxis: { title: { text: 'Year' }, gridcolor: '#eef1f0' },
    yaxis: { title: { text: `${TARGETS[target]} (0–1)` }, gridcolor: '#eef1f0', tickformat: '.3f' }
  }));

  const kpis = document.getElementById('trend-kpis');
  const clear = fit && fit.p_hac < 0.05;
  kpis.innerHTML = fit ? `
    <div class="kpi"><b>${fmtSigned(fit.slope_per_decade * 1000, 1)}‰</b> per decade</div>
    <div class="kpi"><b>${clear ? 'clear' : 'not clear'}</b> ${clear ? 'unlikely to be chance' : 'could be chance'}</div>
    <div class="kpi"><b>${fmt(fit.first5, 3)} → ${fmt(fit.last5, 3)}</b> first 5 → last 5 years</div>
  ` : '';

  const targets = ['V', 'A', 'Vres', 'Ares'];
  const slopeTraces = Object.keys(SOURCES).map((src) => {
    const get = (t) => slopes.find((row) => row.source === src && row.cible === t && row.granularity === gran);
    return {
      type: 'bar',
      name: SHORT[src],
      x: targets.map((t) => TARGETS[t]),
      y: targets.map((t) => (get(t) ? get(t).slope_per_decade * 1000 : null)),
      error_y: {
        type: 'data', array: targets.map((t) => (get(t) ? 1.96 * get(t).slope_se_hac * 1000 : 0)),
        visible: true, color: '#172733', thickness: 1.1, width: 3
      },
      marker: { color: CHAMBER_COLOR[src] },
      hovertemplate: '%{y:+.1f}‰ per decade<extra>%{fullData.name}</extra>'
    };
  });
  plot('chart-slopes', slopeTraces, baseLayout({
    title: title('Change per decade (thousandths of the 0–1 scale)'),
    barmode: 'group',
    yaxis: { title: { text: '‰ per decade' }, gridcolor: '#eef1f0', zeroline: true, zerolinecolor: '#9aa7ae' }
  }));
}

/* ---------- 5. Seasonality ---------- */

async function renderSeason() {
  const [profil, periodicite] = await Promise.all([load('profil_saisonnier'), load('periodicite')]);
  const source = document.getElementById('seas-source').value;
  const target = document.getElementById('seas-target').value;
  const color = CHAMBER_COLOR[source];

  const rows = profil.filter((r) => r.source === source && r.cible === target).sort((a, b) => a.mois - b.mois);
  const x = rows.map((r) => MONTHS[r.mois - 1]);
  plot('chart-season', [
    ...band(x, rows.map((r) => r.lo), rows.map((r) => r.hi), color),
    {
      x, y: rows.map((r) => r['écart moyen']), type: 'scatter', mode: 'lines+markers',
      connectgaps: false, line: { color, width: 2.2 }, marker: { size: 6 }, name: TARGETS[target],
      hovertemplate: '%{x}: %{y:+.4f}<extra></extra>'
    }
  ], baseLayout({
    title: title(`${SHORT[source]} — ${TARGETS[target]}: gap from trend by month`),
    showlegend: false,
    xaxis: { type: 'category', gridcolor: '#eef1f0' },
    yaxis: { title: { text: 'Gap (0–1 scale)' }, gridcolor: '#eef1f0', zeroline: true, zerolinecolor: '#c9d1d3', tickformat: '.3f' }
  }));

  const expected = ['12 mois', '24 mois', '48 mois', '60 mois'];
  const labels = ['1 year', '2 years', '4 years', '5 years'];
  const per = periodicite.filter((r) => r.source === source && r.cible === target);
  const find = (label) => per.find((r) => r['période attendue'] === label);
  plot('chart-periodo', [{
    type: 'bar',
    x: labels,
    y: expected.map((l) => (find(l) ? find(l)['puissance LS'] : null)),
    marker: { color: expected.map((l) => (find(l) && Number(find(l)['p (null adapté)']) < 0.05 ? '#0f8b8d' : '#cbd3d6')) },
    text: expected.map((l) => (find(l) ? `chance ${fmtChance(find(l)['p (null adapté)'])}` : '')),
    textposition: 'outside',
    cliponaxis: false,
    hovertemplate: '%{x} cycle<br>strength %{y:.3f}<br>%{text}<extra></extra>'
  }], baseLayout({
    title: title(`${SHORT[source]} — strength of repeating cycles (green: unlikely to be chance)`),
    showlegend: false,
    yaxis: { title: { text: 'Cycle strength' }, gridcolor: '#eef1f0', rangemode: 'tozero' }
  }));
}

/* ---------- 6. Word list vs model ---------- */

async function renderNrc() {
  const [gap, semester] = await Promise.all([load('nrc_ecart'), load('nrc_ecart_semestre')]);
  const labels = ['UK · valence', 'UK · arousal', 'US · valence', 'US · arousal'];
  const keys = [['uk_commons', 'V'], ['uk_commons', 'A'], ['us_congress', 'V'], ['us_congress', 'A']];
  const find = (src, cible) => gap.find((r) => r.source === src && r.cible === cible);
  plot('chart-nrc-bars', [
    {
      type: 'bar', name: 'as measured', x: labels,
      y: keys.map(([s, c]) => find(s, c)?.['Spearman NRC / modèle']),
      marker: { color: '#0f8b8d' }, hovertemplate: '%{y:.2f}<extra>as measured</extra>'
    },
    {
      type: 'bar', name: 'adjusted for length and punctuation', x: labels,
      y: keys.map(([s, c]) => find(s, c)?.['Spearman NRC / modèle résidu']),
      marker: { color: '#d98a24' }, hovertemplate: '%{y:.2f}<extra>adjusted</extra>'
    }
  ], baseLayout({
    title: title('Rank agreement (0 = none, 1 = perfect)'),
    barmode: 'group',
    yaxis: { title: { text: 'Agreement' }, range: [0, 1], gridcolor: '#eef1f0' }
  }));

  plot('chart-nrc-scatter', ['uk_commons', 'us_congress'].map((src) => {
    const rows = semester.filter((r) => r.source === src);
    return {
      type: 'scatter', mode: 'markers', name: SOURCES[src],
      x: rows.map((r) => r.z_nrc_V), y: rows.map((r) => r.z_mod_V),
      marker: { size: 7, opacity: 0.75, color: CHAMBER_COLOR[src] },
      text: rows.map((r) => r.semester),
      hovertemplate: '%{text}<extra>%{fullData.name}</extra>'
    };
  }).concat([{
    type: 'scatter', mode: 'lines', name: 'perfect agreement', x: [-0.5, 0.5], y: [-0.5, 0.5],
    line: { color: '#c9d1d3', dash: 'dash', width: 1 }, hoverinfo: 'skip'
  }]), baseLayout({
    title: title('Each dot = one semester (standardised averages)'),
    xaxis: { title: { text: 'Word list' }, gridcolor: '#eef1f0', zeroline: true, zerolinecolor: '#c9d1d3' },
    yaxis: { title: { text: 'Our model' }, gridcolor: '#eef1f0', zeroline: true, zerolinecolor: '#c9d1d3', scaleanchor: 'x' }
  }));

  await renderContrib();
}

async function renderContrib() {
  const name = document.getElementById('nrc-source').value;
  const rows = await load(name);
  const diff = name.endsWith('moins_us');
  const key = diff ? 'uk_minus_us' : 'contribution';
  const sorted = rows.slice().sort((a, b) => Math.abs(b[key]) - Math.abs(a[key])).slice(0, 12)
    .sort((a, b) => a[key] - b[key]);
  plot('chart-contrib', [{
    type: 'bar',
    orientation: 'h',
    y: sorted.map((r) => r.term),
    x: sorted.map((r) => r[key] * 1000),
    marker: { color: sorted.map((r) => (Number(r.protocole) ? '#d98a24' : '#0f8b8d')) },
    text: sorted.map((r) => fmtSigned(r[key] * 1000, 2)),
    textposition: 'outside',
    cliponaxis: false,
    hovertemplate: '%{y}<br>%{x:+.2f}‰<extra></extra>'
  }], baseLayout({
    title: title(diff
      ? 'Words behind the UK − US gap in word-list valence (orange = courtesy formula)'
      : 'The 12 words that weigh most in word-list valence (orange = courtesy formula)'),
    showlegend: false,
    margin: { l: 120, r: 60, t: 60, b: 52 },
    xaxis: { title: { text: 'Contribution (thousandths)' }, gridcolor: '#eef1f0', zeroline: true, zerolinecolor: '#9aa7ae' },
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
  setupElectionTabs();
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

  const tasks = [renderData, renderElections, renderCalendar, renderAnomalySummary, renderTrends, renderSeason, renderNrc];
  for (const task of tasks) {
    try {
      await task();
    } catch (error) {
      console.error('Rendering error:', error);
    }
  }
}

document.addEventListener('DOMContentLoaded', () => { init().catch(console.error); });
