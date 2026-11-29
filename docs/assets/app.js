/* Parliaments in Perspective — static explorer of aggregated results.
   No speech text is loaded by this page. */

const SOURCES = {
  uk_commons: 'House of Commons (UK)',
  us_congress: 'Congress (US)',
  assemblee: 'National Assembly (FR)',
  senat: 'Senate (FR)'
};
const SHORT = { uk_commons: 'UK', us_congress: 'US', assemblee: 'FR Assembly', senat: 'FR Senate' };
const INK = '#1b2128';
const INK2 = '#4f5a63';
const GRID = '#ecedea';
const ZERO = '#b9bfc3';
const QUIET = '#c4c9cc';
const CHAMBER_COLOR = { uk_commons: '#1a7f5a', us_congress: '#2c5db3', assemblee: '#b0302b', senat: '#d6a21e' };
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
const SOURCE_OF = { 'Communes (UK)': 'uk_commons', 'Congrès (US)': 'us_congress', 'Assemblée nationale': 'assemblee', 'Sénat': 'senat' };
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
  'text-supported': ['Confirmed by the words', 'chamber', 'circle'],
  'genre / procedure': ['Routine or procedure', 'chamber', 'circle-open'],
  presumed: ['Plausible event, not confirmed', '#8b939a', 'circle'],
  'no event identified': ['No event identified', '#8b939a', 'circle-open']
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
  if (window.innerWidth < 640) return { text: '' };
  return { text, x: 0.01, xanchor: 'left', y: 0.98, yanchor: 'top', font: { size, color: INK } };
}

function baseLayout(extra = {}) {
  return Object.assign({
    margin: { l: 64, r: 18, t: 78, b: 56 },
    paper_bgcolor: '#ffffff',
    plot_bgcolor: '#ffffff',
    font: {
      family: '"Libre Franklin", "Helvetica Neue", Arial, sans-serif',
      size: 13,
      color: INK2
    },
    hovermode: 'closest',
    legend: { orientation: 'h', x: 0, xanchor: 'left', y: 1.02, yanchor: 'bottom', font: { size: 11 } },
    xaxis: { gridcolor: GRID, zeroline: false },
    yaxis: { gridcolor: GRID, zeroline: false }
  }, extra);
}

function plot(id, traces, layout) {
  const el = document.getElementById(id);
  if (!el) return;
  if (window.innerWidth < 640 && layout.margin) layout.margin = Object.assign({}, layout.margin, { t: Math.min(layout.margin.t || 40, 40), l: Math.min(layout.margin.l || 56, 52) });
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
    <td><strong><span class="chamber-dot" style="background:${CHAMBER_COLOR[SOURCE_OF[r['parlement']]] || INK2}"></span>${PARLIAMENTS[r['parlement']] || r['parlement']}</strong></td>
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
    line: { color: ZERO, width: 1, dash: 'dot' }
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
      dtick: 2, gridcolor: GRID, range: [-12.5, 6.5]
    },
    yaxis: {
      title: { text: 'Gap (0–1 scale)' }, gridcolor: GRID, zeroline: true, zerolinecolor: ZERO,
      tickformat: '.3f', range: [lo - pad, hi + pad]
    },
    shapes: windowShapes(),
    annotations: [{ x: -2, y: 1, yref: 'paper', yanchor: 'top', text: '3 months before', showarrow: false, font: { size: 11, color: INK2 } }]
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
    xaxis: { title: { text: 'Months relative to the election (0 = election month)' }, dtick: 2, gridcolor: GRID, range: [-12.5, 6.5] },
    yaxis: { title: { text: 'Gap (0–1 scale)' }, gridcolor: GRID, tickformat: '.3f', zeroline: true, zerolinecolor: ZERO },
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

  const narrow = window.innerWidth < 640;
  const positions = [
    ['discours mois -2', narrow ? '−2' : '2 months before'],
    ['discours mois -1', narrow ? '−1' : '1 month before'],
    ['discours mois +0', narrow ? 'vote' : 'election month'],
    ['discours mois +1', narrow ? '+1' : '1 month after'],
    ['discours mois +2', narrow ? '+2' : '2 months after']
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
        visible: true, color: INK2, thickness: 1, width: 3
      },
      marker: { color: CHAMBER_COLOR[src] },
      hovertemplate: '%{y:.0f} speeches on average<extra>%{fullData.name}</extra>'
    };
  });
  plot('chart-gaps', series, baseLayout({
    title: title('Speeches sampled around elections (whiskers: lowest–highest)', 12),
    margin: { l: 52, r: 8, t: 70, b: 70 },
    barmode: 'group',
    xaxis: { type: 'category', gridcolor: GRID, tickangle: 0 },
    yaxis: { title: { text: 'Speeches' }, gridcolor: GRID, rangemode: 'tozero' }
  }));
}

/* ---------- 3. Unusual months ---------- */

let eventRows = [];

async function renderEvents() {
  const anomalies = await load('anomalies');
  const source = document.getElementById('cal-source').value;
  const target = document.getElementById('cal-target').value;
  const all = anomalies.filter((r) => r.source === source);
  eventRows = all.filter((r) => r.cible === target);

  document.getElementById('anomalies-title').textContent =
    `${SOURCES[source]}: ${eventRows.length} unusual months in ${TARGETS[target].toLowerCase()} ` +
    `(${all.length} in total for this chamber)`;

  const traces = Object.entries(SUPPORT).map(([key, [label, color, symbol]]) => {
    const subset = eventRows.filter((r) => r.support === key);
    const c = color === 'chamber' ? CHAMBER_COLOR[source] : color;
    return {
      type: 'scatter',
      mode: 'markers',
      name: `${label} (${subset.length})`,
      x: subset.map((r) => `${r.month}-15`),
      y: subset.map((r) => r.z),
      customdata: subset.map((r) => r.month),
      marker: { color: c, symbol, size: 11, opacity: 0.95, line: { color: symbol === 'circle-open' ? c : '#fff', width: symbol === 'circle-open' ? 2 : 1.5 } },
      text: subset.map((r) => r.proposed_event || 'No event identified'),
      hovertemplate: '<b>%{x|%B %Y}</b><br>%{y:+.1f} typical deviations<br>%{text}<extra></extra>'
    };
  });
  plot('chart-anomalies', traces, baseLayout({
    margin: { l: 64, r: 18, t: 40, b: 56 },
    xaxis: { title: { text: 'Year' }, type: 'date', gridcolor: GRID },
    yaxis: { title: { text: 'Typical deviations from usual' }, gridcolor: GRID, zeroline: true, zerolinecolor: ZERO },
    shapes: [3, -3].map((z) => ({
      type: 'line', xref: 'paper', x0: 0, x1: 1, y0: z, y1: z,
      line: { color: ZERO, width: 1, dash: 'dot' }
    }))
  }));

  document.getElementById('cal-detail').innerHTML =
    '<div class="cal-placeholder"><p>Click a dot to see the month, how unusual it was and the event behind it.</p></div>';
  const el = document.getElementById('chart-anomalies');
  if (el && el.on && !el.dataset.bound) {
    el.on('plotly_click', (ev) => {
      const p = ev.points && ev.points[0];
      if (p) showEventDetail(p.customdata);
    });
    el.dataset.bound = '1';
  }
}

function showEventDetail(month) {
  const r = eventRows.find((x) => x.month === month);
  if (!r) return;
  const [year, m] = month.split('-').map(Number);
  const [label, color0] = SUPPORT[r.support] || [r.support, '#8b939a'];
  const color = color0 === 'chamber' ? CHAMBER_COLOR[document.getElementById('cal-source').value] : color0;
  const source = document.getElementById('cal-source').value;
  document.getElementById('cal-detail').innerHTML = `
    <h4>${MONTHS_LONG[m - 1]} ${year}</h4>
    <p class="caption">${TARGETS[r.cible]} · ${SOURCES[source]}</p>
    <dl>
      <dt>How unusual</dt><dd>${fmtSigned(r.z, 1)} typical deviations (${r.z > 0 ? 'higher' : 'lower'} than usual)</dd>
      <dt>Month average</dt><dd>${fmt(r.moyenne_mois, 4)}</dd>
      <dt>Speeches</dt><dd>${fmtInt(r.n_discours)}</dd>
    </dl>
    <hr><h4>${r.proposed_event || 'No event identified'}</h4>
    <p><span class="pill" style="background:${rgba(color, 0.18)};color:#172733">${label}</span></p>
    <p class="caption">${r.composition_note === 'no'
      ? 'Not explained by speech length or punctuation.'
      : 'Largely explained by speech length or punctuation in that month.'}</p>`;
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
      type: 'scatter', mode: 'lines', line: { color: INK, width: 1.5, dash: 'dash' },
      name: 'Average change', hoverinfo: 'skip'
    });
  }

  plot('chart-trend', traces, baseLayout({
    title: title(`${SOURCES[source]} — ${TARGETS[target]}, by ${gran === 'month' ? 'month' : 'semester'} (band: 95% range)`),
    xaxis: { title: { text: 'Year' }, gridcolor: GRID },
    yaxis: { title: { text: `${TARGETS[target]} (0–1)` }, gridcolor: GRID, tickformat: '.3f' }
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
        visible: true, color: INK, thickness: 1.1, width: 3
      },
      marker: { color: CHAMBER_COLOR[src] },
      hovertemplate: '%{y:+.1f}‰ per decade<extra>%{fullData.name}</extra>'
    };
  });
  plot('chart-slopes', slopeTraces, baseLayout({
    title: title('Change per decade (thousandths of the 0–1 scale)'),
    barmode: 'group',
    xaxis: { automargin: true, tickangle: 0, gridcolor: GRID },
    yaxis: { title: { text: '‰ per decade' }, gridcolor: GRID, zeroline: true, zerolinecolor: ZERO }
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
    xaxis: { type: 'category', gridcolor: GRID },
    yaxis: { title: { text: 'Gap (0–1 scale)' }, gridcolor: GRID, zeroline: true, zerolinecolor: ZERO, tickformat: '.3f' }
  }));

  const expected = ['12 mois', '24 mois', '48 mois', '60 mois'];
  const labels = ['1 year', '2 years', '4 years', '5 years'];
  const per = periodicite.filter((r) => r.source === source && r.cible === target);
  const find = (label) => per.find((r) => r['période attendue'] === label);
  plot('chart-periodo', [{
    type: 'bar',
    x: labels,
    y: expected.map((l) => (find(l) ? find(l)['puissance LS'] : null)),
    marker: { color: expected.map((l) => (find(l) && Number(find(l)['p (null adapté)']) < 0.05 ? CHAMBER_COLOR[source] : QUIET)) },
    text: expected.map((l) => (find(l) ? `chance ${fmtChance(find(l)['p (null adapté)'])}` : '')),
    textposition: 'outside',
    cliponaxis: false,
    hovertemplate: '%{x} cycle<br>strength %{y:.3f}<br>%{text}<extra></extra>'
  }], baseLayout({
    title: title(`${SHORT[source]} — strength of repeating cycles (coloured: unlikely to be chance)`),
    showlegend: false,
    yaxis: { title: { text: 'Cycle strength' }, gridcolor: GRID, rangemode: 'tozero' }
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
      marker: { color: keys.map(([src]) => CHAMBER_COLOR[src]) }, hovertemplate: '%{y:.2f}<extra>as measured</extra>'
    },
    {
      type: 'bar', name: 'adjusted for length and punctuation', x: labels,
      y: keys.map(([s, c]) => find(s, c)?.['Spearman NRC / modèle résidu']),
      marker: { color: keys.map(([src]) => CHAMBER_COLOR[src]), opacity: 0.45 }, hovertemplate: '%{y:.2f}<extra>adjusted</extra>'
    }
  ], baseLayout({
    title: title('Rank agreement, 0 = none, 1 = perfect · solid: as measured, light: adjusted for length and punctuation'),
    showlegend: false,
    barmode: 'group',
    yaxis: { title: { text: 'Agreement' }, range: [0, 1], gridcolor: GRID }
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
    line: { color: ZERO, dash: 'dash', width: 1 }, hoverinfo: 'skip'
  }]), baseLayout({
    title: title('Each dot = one semester (standardised averages)'),
    xaxis: { title: { text: 'Word list' }, gridcolor: GRID, zeroline: true, zerolinecolor: ZERO },
    yaxis: { title: { text: 'Our model' }, gridcolor: GRID, zeroline: true, zerolinecolor: ZERO, scaleanchor: 'x' }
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
    marker: { color: sorted.map((r) => (Number(r.protocole) ? INK : '#a3abb1')) },
    text: sorted.map((r) => fmtSigned(r[key] * 1000, 2)),
    textposition: 'outside',
    cliponaxis: false,
    hovertemplate: '%{y}<br>%{x:+.2f}‰<extra></extra>'
  }], baseLayout({
    title: title(diff
      ? 'Words behind the UK − US gap in word-list valence (dark = courtesy formula)'
      : 'The 12 words that weigh most in word-list valence (dark = courtesy formula)'),
    showlegend: false,
    margin: { l: 120, r: 60, t: 60, b: 52 },
    xaxis: { title: { text: 'Contribution (thousandths)' }, gridcolor: GRID, zeroline: true, zerolinecolor: ZERO },
    yaxis: { gridcolor: GRID, automargin: true }
  }));
}

/* ---------- Initialisation ---------- */

function bind(id, handler) {
  document.getElementById(id).addEventListener('change', () => handler().catch(console.error));
}

async function init() {
  setupCaseFilters();
  setupElectionTabs();
  bind('trend-source', renderTrends);
  bind('trend-target', renderTrends);
  bind('trend-gran', renderTrends);
  bind('cal-source', renderEvents);
  bind('cal-target', renderEvents);
  bind('elec-group', renderElections);
  bind('elec-target', renderElections);
  bind('seas-source', renderSeason);
  bind('seas-target', renderSeason);
  bind('nrc-source', renderContrib);

  // Draw each section when it comes near the viewport, so the page opens fast.
  const tasks = [
    ['chambers', renderData], ['references', renderData], ['elections', renderElections], ['events', renderEvents],
    ['events', renderAnomalySummary], ['trends', renderTrends], ['trends', renderSeason], ['words', renderNrc]
  ];
  const run = (task) => task().catch((error) => console.error('Rendering error:', error));
  if (!('IntersectionObserver' in window)) { tasks.forEach(([, t]) => run(t)); return; }
  const pending = new Map();
  tasks.forEach(([id, t]) => { if (!pending.has(id)) pending.set(id, []); pending.get(id).push(t); });
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      (pending.get(entry.target.id) || []).forEach(run);
      pending.delete(entry.target.id);
      io.unobserve(entry.target);
    });
  }, { rootMargin: '600px 0px' });
  pending.forEach((_, id) => { const el = document.getElementById(id); if (el) io.observe(el); });
}

document.addEventListener('DOMContentLoaded', () => { init().catch(console.error); });
