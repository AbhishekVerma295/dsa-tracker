/**
 * views/analytics.js - the numbers behind the dashboard.
 *
 * Everything is derived from the store on render. The weekly velocity chart is
 * computed from the solve dates you already record, so unlike the spreadsheet
 * there is no velocity log to fill in by hand.
 */

import { store, STATUSES, formatDate, weekStart, today } from '../store.js';
import { updateHash } from '../app.js';

const TABLES = [
  { id: 'topics', label: 'Topics' },
  { id: 'patterns', label: 'Patterns' },
];

const state = { table: 'topics', sort: 'mastery', dir: 'asc', topic: '' };
let root = null;
let onChange = null;

const pct = n => `${Math.round(n * 100)}%`;
const esc = s => String(s).replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const VERDICT_LABEL = {
  strong: 'Strong', developing: 'Developing', weak: 'Weak',
  'not-started': 'Not started', none: '-',
};

/* ------------------------------------------------------------------ charts */

/** Weekly solve velocity as a plain SVG bar chart. */
function velocity(weeks) {
  const max = Math.max(1, ...weeks.map(w => w.count));
  const W = 520, H = 130, pad = 22;
  const bw = (W - pad * 2) / weeks.length;
  const total = weeks.reduce((a, w) => a + w.count, 0);
  const avg = total / weeks.length;

  const bars = weeks.map((w, i) => {
    const h = (w.count / max) * (H - pad * 2);
    const x = pad + i * bw + bw * 0.16;
    const y = H - pad - h;
    const isNow = w.week === weekStart(today());
    return `
      <rect class="vbar ${isNow ? 'now' : ''}" x="${x.toFixed(1)}" y="${y.toFixed(1)}"
            width="${(bw * 0.68).toFixed(1)}" height="${Math.max(h, w.count ? 2 : 0).toFixed(1)}" rx="2">
        <title>Week of ${formatDate(w.week)} - ${w.count} solved</title>
      </rect>
      ${w.count ? `<text class="vlabel" x="${(x + bw * 0.34).toFixed(1)}" y="${(y - 3).toFixed(1)}"
            text-anchor="middle">${w.count}</text>` : ''}`;
  }).join('');

  const avgY = H - pad - (avg / max) * (H - pad * 2);
  return `
    <svg class="velocity" viewBox="0 0 ${W} ${H}" role="img"
         aria-label="Questions solved per week over the last ${weeks.length} weeks">
      <line class="vaxis" x1="${pad}" y1="${H - pad}" x2="${W - pad}" y2="${H - pad}"/>
      ${total ? `<line class="vavg" x1="${pad}" y1="${avgY.toFixed(1)}" x2="${W - pad}" y2="${avgY.toFixed(1)}"/>` : ''}
      ${bars}
    </svg>
    <div class="velocity-foot">
      <span><strong>${total}</strong> solved in ${weeks.length} weeks</span>
      <span class="dim">average <strong>${avg.toFixed(1)}</strong> per week</span>
    </div>`;
}

/* ------------------------------------------------------------------ tables */

const TOPIC_COLS = [
  { key: 'name', label: 'Topic', align: 'left' },
  { key: 'total', label: 'Total' },
  { key: 'easy', label: 'E' }, { key: 'medium', label: 'M' }, { key: 'hard', label: 'H' },
  { key: 'solved', label: 'Solved' },
  { key: 'pct', label: 'Done', fmt: pct },
  { key: 'avgConf', label: 'Conf', fmt: v => (v ? v.toFixed(1) : '-') },
  { key: 'ready', label: 'Ready' },
  { key: 'mastery', label: 'Mastery', fmt: pct, bar: true },
  { key: 'verdict', label: 'Verdict', verdict: true },
];

function sortRows(rows) {
  const { sort, dir } = state;
  const mul = dir === 'asc' ? 1 : -1;
  return [...rows].sort((a, b) => {
    const x = a[sort], y = b[sort];
    if (typeof x === 'string') return mul * x.localeCompare(y);
    return mul * ((x ?? 0) - (y ?? 0)) || a.name.localeCompare(b.name);
  });
}

function table(rows, showTopic) {
  const cols = showTopic
    ? [TOPIC_COLS[0], { key: 'topic', label: 'Topic', align: 'left' }, ...TOPIC_COLS.slice(1)]
    : TOPIC_COLS;

  const head = cols.map(c => `
    <th class="${c.align === 'left' ? 'ta-l' : ''} ${state.sort === c.key ? 'sorted' : ''}"
        data-sort="${c.key}" tabindex="0" role="button"
        aria-sort="${state.sort === c.key ? (state.dir === 'asc' ? 'ascending' : 'descending') : 'none'}">
      ${c.label}<span class="sort-caret">${state.sort === c.key ? (state.dir === 'asc' ? '▲' : '▼') : '↕'}</span>
    </th>`).join('');

  const body = sortRows(rows).map(r => `
    <tr>
      ${cols.map(c => {
        const raw = r[c.key];
        if (c.verdict) {
          return `<td><span class="verdict v-${raw}">${VERDICT_LABEL[raw] ?? raw}</span></td>`;
        }
        if (c.bar) {
          return `<td class="ta-r"><span class="minibar" title="${pct(raw)}">
                    <i style="width:${Math.round(raw * 100)}%"></i></span>
                  <span class="minibar-n">${pct(raw)}</span></td>`;
        }
        const val = c.fmt ? c.fmt(raw) : raw;
        const name = c.key === 'name' || c.key === 'topic';
        const link = c.key === 'name'
          ? `<a href="#/questions?${showTopic ? 'pattern' : 'topic'}=${encodeURIComponent(r.name)}">${esc(val)}</a>`
          : esc(val);
        return `<td class="${name ? 'ta-l' : 'ta-r'}">${link}</td>`;
      }).join('')}
    </tr>`).join('');

  return `<div class="an-table-wrap"><table class="an-table">
            <thead><tr>${head}</tr></thead><tbody>${body}</tbody>
          </table></div>`;
}

/* ------------------------------------------------------------------ render */

function html() {
  const s = store.stats();
  const coverage = store.sheetCoverage();
  const weeks = store.weeklyVelocity(12);
  const matrix = store.difficultyStatusMatrix();
  const usedStatuses = STATUSES.filter(st =>
    ['Easy', 'Medium', 'Hard'].some(d => matrix[d][st.id] > 0));

  const topics = store.topicStats();
  const patterns = store.patternStats();
  const topicNames = [...new Set(patterns.map(p => p.topic))].sort();
  const shown = state.table === 'topics'
    ? topics
    : patterns.filter(p => !state.topic || p.topic === state.topic);

  return `
  <section class="an">

    <div class="dash-grid">
      <div class="card">
        <h2 class="card-title">Curated sheet coverage</h2>
        ${coverage.map(c => `
          <div class="meter">
            <div class="meter-head">
              <span class="meter-label">${c.label}
                ${c.accuracy ? `<em>${c.accuracy}</em>` : ''}</span>
              <span class="meter-num">${c.solved}<span class="dim"> / ${c.total}</span></span>
            </div>
            <div class="bar"><i class="tone-p3" style="width:${c.pct * 100}%"></i></div>
          </div>`).join('')}
        <p class="card-foot">
          Blind 75 and NeetCode 150 are exact. Grind 169 and Striver are indicative -
          those lists change, so treat them as a strong signal rather than a checklist.
        </p>
      </div>

      <div class="card">
        <h2 class="card-title">Weekly velocity <small class="card-note">from your solve dates</small></h2>
        ${velocity(weeks)}
      </div>
    </div>

    <div class="card">
      <h2 class="card-title">Difficulty and status</h2>
      <div class="an-table-wrap">
        <table class="an-table matrix">
          <thead><tr><th class="ta-l">Difficulty</th>
            ${usedStatuses.map(st => `<th>${st.label}</th>`).join('')}
            <th>Total</th><th>Solved</th><th>Done</th></tr></thead>
          <tbody>
            ${['Easy', 'Medium', 'Hard'].map(d => `
              <tr>
                <td class="ta-l"><span class="tag tag-${d.toLowerCase()}">${d}</span></td>
                ${usedStatuses.map(st => `<td class="ta-r ${matrix[d][st.id] ? '' : 'zero'}">${matrix[d][st.id]}</td>`).join('')}
                <td class="ta-r"><strong>${s.difficulty[d].t}</strong></td>
                <td class="ta-r"><strong>${s.difficulty[d].s}</strong></td>
                <td class="ta-r">${pct(s.difficulty[d].t ? s.difficulty[d].s / s.difficulty[d].t : 0)}</td>
              </tr>`).join('')}
          </tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <h2 class="card-title">
        Mastery breakdown
        <small class="card-note">click a column to sort &middot; click a name to open it filtered</small>
      </h2>
      <div class="an-controls">
        <div class="rev-strip an-tabs">
          ${TABLES.map(t => `
            <button class="rev-tab ${t.id === state.table ? 'active' : ''}" data-table="${t.id}">
              <span class="rev-tab-n">${t.id === 'topics' ? topics.length : patterns.length}</span>
              <span>${t.label}</span>
            </button>`).join('')}
        </div>
        ${state.table === 'patterns' ? `
          <label class="field">
            <span>Topic</span>
            <select id="anTopic">
              <option value="">All topics</option>
              ${topicNames.map(t => `<option value="${esc(t)}" ${t === state.topic ? 'selected' : ''}>${esc(t)}</option>`).join('')}
            </select>
          </label>` : ''}
      </div>
      ${table(shown, state.table === 'patterns')}
    </div>

  </section>`;
}

function paint() {
  if (!root) return;
  const y = window.scrollY;
  root.innerHTML = html();
  window.scrollTo(0, y);
}

function syncHash() {
  const p = new URLSearchParams();
  if (state.table !== 'topics') p.set('table', state.table);
  if (state.topic) p.set('topic', state.topic);
  if (state.sort !== 'mastery') p.set('sort', state.sort);
  if (state.dir !== 'asc') p.set('dir', state.dir);
  updateHash('analytics', p);
}

export function render(container, params) {
  root = container;
  state.table = TABLES.some(t => t.id === params.get('table')) ? params.get('table') : 'topics';
  state.topic = params.get('topic') || '';
  state.sort = params.get('sort') || 'mastery';
  state.dir = params.get('dir') === 'desc' ? 'desc' : 'asc';
  paint();

  const sortBy = key => {
    if (state.sort === key) state.dir = state.dir === 'asc' ? 'desc' : 'asc';
    else { state.sort = key; state.dir = key === 'name' || key === 'topic' ? 'asc' : 'desc'; }
    syncHash();
    paint();
  };

  root.addEventListener('click', e => {
    const tab = e.target.closest('[data-table]');
    if (tab) { state.table = tab.dataset.table; state.topic = ''; syncHash(); paint(); return; }
    const th = e.target.closest('[data-sort]');
    if (th) sortBy(th.dataset.sort);
  });

  root.addEventListener('keydown', e => {
    const th = e.target.closest('[data-sort]');
    if (th && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); sortBy(th.dataset.sort); }
  });

  root.addEventListener('change', e => {
    if (e.target.id === 'anTopic') { state.topic = e.target.value; syncHash(); paint(); }
  });

  onChange = () => paint();
  store.addEventListener('change', onChange);
}

export function destroy() {
  if (onChange) store.removeEventListener('change', onChange);
  onChange = null;
  root = null;
}
