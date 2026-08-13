/**
 * views/questions.js - the main question browser.
 *
 * 620 rows is small enough to filter synchronously on every keystroke, but too
 * many to put in the DOM at once on a phone, so rows are appended in chunks as
 * the user scrolls. All filter state round-trips through the URL hash, which
 * makes any view bookmarkable and shareable.
 */

import {
  store, STATUSES, STATUS_MAP, SOLVED_STATES, LADDER_FULL,
  today, formatDate, addDays, daysBetween,
} from '../store.js';
import { toast, updateHash } from '../app.js';

const CHUNK = 60;
const DIFF_RANK = { Easy: 0, Medium: 1, Hard: 2 };
const SHEET_LABEL = {
  blind75: 'Blind 75', neetcode150: 'NeetCode 150',
  grind169: 'Grind 169', striver: 'Striver',
};

const state = {
  q: '', topic: '', pattern: '', diff: '', status: '',
  prio: '', sheet: '', company: '', premium: '', due: '',
  sort: 'default', dir: 'asc',
};

let root = null;
let filtered = [];
let shown = 0;
let cursor = -1;
let openId = null;

/* ---------------------------------------------------------------- helpers */

const esc = s => String(s).replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const $ = sel => root.querySelector(sel);

function matches(q) {
  if (state.topic && q.topic !== state.topic) return false;
  if (state.pattern && q.pattern !== state.pattern) return false;
  if (state.diff && q.difficulty !== state.diff) return false;
  if (state.prio && q.priority !== state.prio) return false;
  if (state.sheet && !q.sheets.includes(state.sheet)) return false;
  if (state.company && !q.companies.includes(state.company)) return false;
  if (state.premium === 'yes' && !q.premium) return false;
  if (state.premium === 'no' && q.premium) return false;

  if (state.status) {
    const s = store.get(q.id).s;
    if (state.status === 'unsolved' ? SOLVED_STATES.has(s) : s !== state.status) return false;
  }

  if (state.due) {
    const d = store.dueState(q.id);
    if (state.due === 'due' ? !(d === 'overdue' || d === 'today') : d !== state.due) return false;
  }

  if (state.q) {
    const needle = state.q.toLowerCase();
    const hay = `${q.lc} ${q.name} ${q.topic} ${q.pattern} ${q.companies.join(' ')}`.toLowerCase();
    if (!hay.includes(needle)) return false;
  }
  return true;
}

function sortList(list) {
  const dir = state.dir === 'desc' ? -1 : 1;
  const keyed = {
    default: q => q.id,
    lc: q => q.lc,
    name: q => q.name.toLowerCase(),
    difficulty: q => DIFF_RANK[q.difficulty],
    topic: q => `${q.topic}|${q.pattern}|${DIFF_RANK[q.difficulty]}`,
    status: q => STATUSES.findIndex(s => s.id === store.get(q.id).s),
    confidence: q => store.get(q.id).c,
    due: q => store.nextReview(q.id) || '9999-99-99',
  }[state.sort] || (q => q.id);

  return [...list].sort((a, b) => {
    const ka = keyed(a), kb = keyed(b);
    if (ka < kb) return -1 * dir;
    if (ka > kb) return 1 * dir;
    return a.id - b.id;
  });
}

/* ------------------------------------------------------------------ chrome */

function optionList(values, selected, blankLabel) {
  return [`<option value="">${esc(blankLabel)}</option>`]
    .concat(values.map(v => {
      const value = typeof v === 'string' ? v : v.value;
      const label = typeof v === 'string' ? v : v.label;
      return `<option value="${esc(value)}"${value === selected ? ' selected' : ''}>${esc(label)}</option>`;
    }))
    .join('');
}

function patternOptions() {
  const map = store.meta.patternsByTopic;
  const list = state.topic ? (map[state.topic] || [])
    : [...new Set(Object.values(map).flat())].sort();
  return optionList(list, state.pattern, state.topic ? 'All patterns' : 'All patterns (pick a topic)');
}

function shell() {
  const m = store.meta;
  const companies = m.companies.slice(0, 16).map(c => ({ value: c.name, label: `${c.name} (${c.count})` }));

  return `
  <div class="page-head">
    <h1>Questions</h1>
    <p>${m.counts.total} questions across ${m.counts.topics} topics and ${m.counts.patterns} interview
       patterns, ordered topic &rarr; pattern &rarr; easy &rarr; medium &rarr; hard.</p>
  </div>

  <div class="stat-strip" id="statStrip"></div>

  <section class="filters" aria-label="Filters">
    <div class="filter-row">
      <div class="field">
        <label for="fTopic">Topic</label>
        <select id="fTopic">${optionList(m.topics, state.topic, 'All topics')}</select>
      </div>
      <div class="field">
        <label for="fPattern">Pattern</label>
        <select id="fPattern">${patternOptions()}</select>
      </div>
      <div class="field">
        <label for="fDiff">Difficulty</label>
        <select id="fDiff">${optionList(['Easy', 'Medium', 'Hard'], state.diff, 'Any')}</select>
      </div>
      <div class="field">
        <label for="fStatus">Status</label>
        <select id="fStatus">${optionList(
          [{ value: 'unsolved', label: 'Not solved yet' },
           ...STATUSES.map(s => ({ value: s.id, label: s.label }))], state.status, 'Any status')}</select>
      </div>
      <div class="field">
        <label for="fCompany">Company</label>
        <select id="fCompany">${optionList(companies, state.company, 'Any company')}</select>
      </div>
      <div class="field">
        <label for="fSort">Sort by</label>
        <select id="fSort">${optionList([
          { value: 'default', label: 'Curriculum order' },
          { value: 'lc', label: 'LeetCode number' },
          { value: 'name', label: 'Name' },
          { value: 'difficulty', label: 'Difficulty' },
          { value: 'status', label: 'Status' },
          { value: 'confidence', label: 'Confidence' },
          { value: 'due', label: 'Next review' },
        ], state.sort, null).replace(/^<option value="">.*?<\/option>/, '')}</select>
      </div>
    </div>

    <div class="filter-row" role="group" aria-label="Quick filters">
      ${chip('prio', 'P1', 'P1 Core')}
      ${chip('prio', 'P2', 'P2 High Value')}
      ${chip('prio', 'P3', 'P3 Depth')}
      <span style="width:.4rem"></span>
      ${chip('sheet', 'blind75', 'Blind 75')}
      ${chip('sheet', 'neetcode150', 'NeetCode 150')}
      ${chip('sheet', 'grind169', 'Grind 169')}
      ${chip('sheet', 'striver', 'Striver')}
      <span style="width:.4rem"></span>
      ${chip('due', 'due', 'Due now')}
      ${chip('premium', 'no', 'Free only')}
      <button class="btn btn-ghost btn-sm" id="clearBtn" type="button">Clear all</button>
    </div>
  </section>

  <div class="result-bar">
    <span id="resultCount"></span>
    <span class="hint" style="font-size:12px">
      Click the status pill to cycle &middot; click a row for details &middot;
      <kbd>j</kbd>/<kbd>k</kbd> move, <kbd>s</kbd> solve, <kbd>o</kbd> open
    </span>
  </div>

  <div class="table-wrap">
    <table>
      <thead>
        <tr>
          <th class="c-lc sortable" data-sort="lc">LC <span class="arrow">&#8597;</span></th>
          <th class="sortable" data-sort="name">Question <span class="arrow">&#8597;</span></th>
          <th class="sortable" data-sort="difficulty">Diff <span class="arrow">&#8597;</span></th>
          <th class="c-topic sortable" data-sort="topic">Topic / Pattern <span class="arrow">&#8597;</span></th>
          <th class="c-status sortable" data-sort="status">Status <span class="arrow">&#8597;</span></th>
          <th class="c-conf sortable" data-sort="confidence">Conf <span class="arrow">&#8597;</span></th>
          <th class="c-due sortable" data-sort="due">Next review <span class="arrow">&#8597;</span></th>
        </tr>
      </thead>
      <tbody id="tbody"></tbody>
    </table>
    <div id="sentinel" class="sentinel" hidden></div>
    <div id="empty" class="empty" hidden>
      <h3>No questions match</h3>
      <p>Try clearing a filter or widening your search.</p>
    </div>
  </div>`;
}

function chip(key, value, label) {
  const on = state[key] === value;
  return `<button class="chip" type="button" data-chip="${key}" data-value="${esc(value)}"
           aria-pressed="${on}">${esc(label)}</button>`;
}

/* -------------------------------------------------------------- row markup */

function statusPill(id) {
  const s = STATUS_MAP[store.get(id).s];
  return `<button class="status-btn ${s.cls}" type="button" data-act="cycle" data-id="${id}"
            title="Click to cycle status">
            <span class="dotc"></span><span class="label">${s.label}</span>
          </button>`;
}

function confDots(c) {
  return `<span class="conf" title="${c ? `Confidence ${c} of 5` : 'No confidence set'}">` +
    [1, 2, 3, 4, 5].map(i => `<i class="${i <= c ? 'on' : ''}"></i>`).join('') + '</span>';
}

function dueCell(id) {
  const st = store.dueState(id);
  if (!st) return '<span class="due-ok">-</span>';
  if (st === 'complete') return '<span class="due-ok">Cycle done</span>';
  const due = store.nextReview(id);
  const late = daysBetween(due, today());
  if (st === 'overdue') return `<span class="due-over">${late}d late</span>`;
  if (st === 'today') return '<span class="due-today">Today</span>';
  return `<span class="due-ok">${formatDate(due)}</span>`;
}

function rowHtml(q, index) {
  const sheets = q.sheets.map(s => `<span class="tag tag-sheet">${esc(SHEET_LABEL[s])}</span>`).join('');
  const p = store.get(q.id);
  return `
    <tr data-id="${q.id}" data-index="${index}" class="${openId === q.id ? 'is-open' : ''}">
      <td class="c-lc">${q.lc}</td>
      <td class="c-name">
        <div class="q-title" data-act="open" data-id="${q.id}" role="button" tabindex="0">${esc(q.name)}<a
           class="lc-link" href="${esc(q.url)}" target="_blank" rel="noopener"
           title="Open on LeetCode" data-act="ext"
           ><svg viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-8 8M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg></a></div>
        <div class="q-meta">
          <span class="tag tag-${q.priority.toLowerCase()}">${q.priority}</span>
          ${sheets}${q.premium ? '<span class="tag tag-prem">Premium</span>' : ''}
          <span class="dot">&middot;</span>${esc(q.companies.slice(0, 3).join(', '))}
        </div>
      </td>
      <td><span class="tag tag-${q.difficulty.toLowerCase()}">${q.difficulty}</span></td>
      <td class="c-topic">${esc(q.topic)}<br><span style="opacity:.7">${esc(q.pattern)}</span></td>
      <td class="c-status">${statusPill(q.id)}</td>
      <td class="c-conf">${confDots(p.c)}</td>
      <td class="c-due">${dueCell(q.id)}</td>
    </tr>`;
}

/* ------------------------------------------------------------- rendering */

function renderStats() {
  const s = store.stats(filtered);
  const cards = [
    { label: 'In view', value: s.total, sub: `${s.solved} solved`, cls: '' },
    { label: 'Progress', value: `${Math.round(s.pct * 100)}%`, sub: `${s.total - s.solved} to go`, cls: '' },
    { label: 'Easy', value: `${s.difficulty.Easy.s}/${s.difficulty.Easy.t}`, sub: 'solved', cls: 'easy' },
    { label: 'Medium', value: `${s.difficulty.Medium.s}/${s.difficulty.Medium.t}`, sub: 'solved', cls: 'medium' },
    { label: 'Hard', value: `${s.difficulty.Hard.s}/${s.difficulty.Hard.t}`, sub: 'solved', cls: 'hard' },
    { label: 'Due now', value: s.overdue + s.dueToday, sub: `${s.overdue} overdue`, cls: '' },
  ];
  $('#statStrip').innerHTML = cards.map(c => `
    <div class="stat ${c.cls}">
      <div class="stat-label">${c.label}</div>
      <div class="stat-value">${c.value}</div>
      <div class="stat-sub">${c.sub}</div>
    </div>`).join('');
}

function renderChunk() {
  const next = filtered.slice(shown, shown + CHUNK);
  if (next.length) {
    $('#tbody').insertAdjacentHTML('beforeend', next.map((q, i) => rowHtml(q, shown + i)).join(''));
    shown += next.length;
  }
  // Always reconcile the sentinel, even when nothing was added, so it can
  // never be left showing a button that no longer exists.
  updateSentinel();
}

function updateSentinel() {
  const sentinel = $('#sentinel');
  if (!sentinel) return;
  const remaining = filtered.length - shown;
  sentinel.hidden = remaining <= 0;
  sentinel.innerHTML = remaining > 0
    ? `Showing ${shown} of ${filtered.length}
       <button class="btn btn-sm" type="button" id="moreBtn" style="margin-left:.5rem">
         Show ${Math.min(CHUNK, remaining)} more
       </button>`
    : '';
}

/**
 * Auto-load the next chunk as the sentinel approaches the viewport.
 * A plain scroll listener rather than IntersectionObserver: IO silently never
 * fires in some embedded/background contexts, which would strand the list at
 * the first 60 rows with no way forward. The "Show more" button is the
 * belt-and-braces fallback if scroll events are missed too.
 */
function maybeLoadMore() {
  if (!root || shown >= filtered.length) return;
  const sentinel = $('#sentinel');
  if (!sentinel || sentinel.hidden) return;
  if (sentinel.getBoundingClientRect().top - window.innerHeight < 600) renderChunk();
}

// Timestamp throttle rather than requestAnimationFrame: rAF is frozen in
// background tabs and some embedded contexts, which would stall auto-loading.
let lastScrollCheck = 0;
function onScroll() {
  const now = Date.now();
  if (now - lastScrollCheck < 100) return;
  lastScrollCheck = now;
  maybeLoadMore();
}

function refresh({ keepScroll = false } = {}) {
  const y = window.scrollY;
  filtered = sortList(store.questions.filter(matches));
  shown = 0;
  cursor = -1;
  $('#tbody').innerHTML = '';

  $('#empty').hidden = filtered.length > 0;
  $('#resultCount').innerHTML = filtered.length === store.questions.length
    ? `Showing all <strong>${filtered.length}</strong> questions`
    : `<strong>${filtered.length}</strong> of ${store.questions.length} questions`;

  renderStats();
  renderChunk();
  syncUrl();
  if (keepScroll) window.scrollTo({ top: y });
}

/** Re-render only the cells that can change, so scroll position is untouched. */
function refreshRow(id) {
  const tr = root.querySelector(`tr[data-id="${id}"]`);
  if (!tr) return;
  const p = store.get(id);
  tr.querySelector('.c-status').innerHTML = statusPill(id);
  tr.querySelector('.c-conf').innerHTML = confDots(p.c);
  tr.querySelector('.c-due').innerHTML = dueCell(id);
  renderStats();
}

function syncUrl() {
  const params = new URLSearchParams();
  for (const [k, v] of Object.entries(state)) {
    if (!v) continue;
    if (k === 'sort' && v === 'default') continue;
    if (k === 'dir' && v === 'asc') continue;
    params.set(k, v);
  }
  updateHash('questions', params);
}

function applyParams(params) {
  for (const k of Object.keys(state)) {
    const v = params.get(k);
    if (v !== null) state[k] = v;
  }
}

/* --------------------------------------------------------------- drawer */

function openDrawer(id) {
  const q = store.byId.get(id);
  if (!q) return;
  openId = id;
  const p = store.get(id);
  const drawer = document.getElementById('drawer');
  const due = store.nextReview(id);
  const dueSt = store.dueState(id);

  const dueNote = !p.sd
    ? 'Not solved yet, so this question is not in the revision queue.'
    : dueSt === 'complete'
      ? `All three revision passes done. Reinforce at ${formatDate(addDays(p.sd, 30))} and ${formatDate(addDays(p.sd, 60))}.`
      : `Next review <strong>${formatDate(due)}</strong>` +
        (dueSt === 'overdue' ? ` &mdash; <span class="due-over">${daysBetween(due, today())} days late</span>`
         : dueSt === 'today' ? ' &mdash; <span class="due-today">due today</span>' : '');

  drawer.innerHTML = `
    <div class="drawer-head">
      <div class="row">
        <h2>${esc(q.name)}</h2>
        <button class="icon-btn" data-act="close" aria-label="Close">
          <svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>
        </button>
      </div>
      <p class="drawer-sub">
        <span class="tag tag-${q.difficulty.toLowerCase()}">${q.difficulty}</span>
        <span class="tag tag-${q.priority.toLowerCase()}">${q.priority}</span>
        ${q.sheets.map(s => `<span class="tag tag-sheet">${esc(SHEET_LABEL[s])}</span>`).join('')}
        ${q.premium ? '<span class="tag tag-prem">Premium</span>' : ''}
      </p>
      <p class="drawer-sub">${esc(q.topic)} &rsaquo; ${esc(q.pattern)}</p>
      <p class="drawer-sub">Asked at: ${esc(q.companies.join(', '))} &middot; ${esc(q.frequency)} frequency</p>
      <p class="drawer-sub"><a href="${esc(q.url)}" target="_blank" rel="noopener">Open LC ${q.lc} on LeetCode &rarr;</a></p>
    </div>

    <div class="drawer-body">
      <div class="drawer-sec">
        <h3>Status</h3>
        <div class="status-grid">
          ${STATUSES.map(s => `<button class="status-btn ${s.cls}" type="button"
              data-act="status" data-value="${s.id}" aria-pressed="${p.s === s.id}">${s.label}</button>`).join('')}
        </div>
      </div>

      <div class="drawer-sec">
        <h3>Dates</h3>
        <div class="grid-2">
          <div><label class="lbl" for="dAttempt">First attempt</label>
            <input type="date" id="dAttempt" value="${p.ad}"></div>
          <div><label class="lbl" for="dSolved">Solved on</label>
            <input type="date" id="dSolved" value="${p.sd}"></div>
        </div>
      </div>

      <div class="drawer-sec">
        <h3>Revision passes</h3>
        <div class="rev-row">
          ${[0, 1, 2].map(i => `<button class="chip" type="button" data-act="rev" data-i="${i}"
              aria-pressed="${!!p.r[i]}">Pass ${i + 1} &middot; D${LADDER_FULL[i]}</button>`).join('')}
        </div>
        <p class="due-note" style="margin-top:.5rem">${dueNote}</p>
      </div>

      <div class="drawer-sec">
        <h3>Confidence</h3>
        <div class="conf-pick">
          ${[1, 2, 3, 4, 5].map(i => `<button type="button" data-act="conf" data-value="${i}"
              aria-pressed="${p.c === i}" title="${['No idea', 'Shaky', 'Needs hints', 'Solid', 'Could teach it'][i - 1]}">${i}</button>`).join('')}
        </div>
        <p class="drawer-sub" style="margin-top:.35rem">
          1 no idea &middot; 3 solvable with hints &middot; 5 could teach it
        </p>
      </div>

      <div class="drawer-sec">
        <h3>Complexity</h3>
        <div class="grid-2">
          <div><label class="lbl" for="dTc">Time</label>
            <input type="text" id="dTc" value="${esc(p.tc)}" placeholder="O(n log n)"></div>
          <div><label class="lbl" for="dSc">Space</label>
            <input type="text" id="dSc" value="${esc(p.sc)}" placeholder="O(1)"></div>
        </div>
      </div>

      <div class="drawer-sec">
        <h3>Interview ready</h3>
        <button class="chip" type="button" data-act="ready" aria-pressed="${!!p.ir}">
          ${p.ir ? 'Yes - can re-solve cleanly in under 25 min' : 'Not yet'}
        </button>
      </div>

      <div class="drawer-sec">
        <h3>Mistakes made</h3>
        <textarea id="dMistakes" placeholder="Forgot the empty-input case; used int instead of long">${esc(p.m)}</textarea>
      </div>

      <div class="drawer-sec">
        <h3>Key insight</h3>
        <textarea id="dNotes" placeholder="One line: the idea that unlocks this question">${esc(p.n)}</textarea>
      </div>
    </div>`;

  drawer.hidden = false;
  drawer.setAttribute('aria-hidden', 'false');
  root.querySelectorAll('tr.is-open').forEach(tr => tr.classList.remove('is-open'));
  root.querySelector(`tr[data-id="${id}"]`)?.classList.add('is-open');
  drawer.querySelector('[data-act="close"]').focus();
}

function closeDrawer() {
  const drawer = document.getElementById('drawer');
  if (drawer.hidden) return;
  drawer.hidden = true;
  drawer.setAttribute('aria-hidden', 'true');
  root.querySelectorAll('tr.is-open').forEach(tr => tr.classList.remove('is-open'));
  openId = null;
}

function wireDrawer() {
  if (drawerWired) return;
  drawerWired = true;
  const drawer = document.getElementById('drawer');

  drawer.addEventListener('click', e => {
    const btn = e.target.closest('[data-act]');
    if (!btn || openId == null) return;
    const act = btn.dataset.act;

    if (act === 'close') return closeDrawer();
    if (act === 'status') { store.set(openId, { s: btn.dataset.value }); }
    if (act === 'conf') {
      const v = Number(btn.dataset.value);
      store.set(openId, { c: store.get(openId).c === v ? 0 : v });
    }
    if (act === 'rev') {
      const p = store.get(openId);
      if (!SOLVED_STATES.has(p.s)) { toast('Mark it solved first.', 'bad'); return; }
      const r = [...p.r];
      r[Number(btn.dataset.i)] = r[Number(btn.dataset.i)] ? 0 : 1;
      store.set(openId, { r });
    }
    if (act === 'ready') store.set(openId, { ir: store.get(openId).ir ? 0 : 1 });

    if (['status', 'conf', 'rev', 'ready'].includes(act)) {
      const id = openId;
      openDrawer(id);
      refreshRow(id);
    }
  });

  // Text and date fields save as you type / on change.
  drawer.addEventListener('input', e => {
    if (openId == null) return;
    const map = { dTc: 'tc', dSc: 'sc', dMistakes: 'm', dNotes: 'n', dAttempt: 'ad', dSolved: 'sd' };
    const key = map[e.target.id];
    if (!key) return;
    store.set(openId, { [key]: e.target.value });
    if (key === 'sd') refreshRow(openId);
  });
}

/* ---------------------------------------------------------------- events */

function moveCursor(delta) {
  const rows = [...root.querySelectorAll('#tbody tr')];
  if (!rows.length) return;
  cursor = Math.max(0, Math.min(rows.length - 1, cursor + delta));
  rows.forEach(r => r.style.outline = '');
  const tr = rows[cursor];
  tr.style.outline = '2px solid var(--accent)';
  tr.style.outlineOffset = '-2px';
  tr.scrollIntoView({ block: 'nearest' });
}

function cursorId() {
  const rows = [...root.querySelectorAll('#tbody tr')];
  return cursor >= 0 && rows[cursor] ? Number(rows[cursor].dataset.id) : null;
}

/**
 * Listeners are delegated to `root`, which survives every shell rebuild, and
 * are attached exactly once. Binding them per-render is how you end up with
 * duplicate handlers that cycle a status twice per click.
 */
let wired = false;
let drawerWired = false;

const SELECT_KEYS = {
  fTopic: 'topic', fPattern: 'pattern', fDiff: 'diff',
  fStatus: 'status', fCompany: 'company', fSort: 'sort',
};

function wire() {
  if (wired) return;
  wired = true;

  root.addEventListener('change', e => {
    const key = SELECT_KEYS[e.target.id];
    if (!key) return;
    state[key] = e.target.value;
    if (key === 'topic') {
      state.pattern = '';
      $('#fPattern').innerHTML = patternOptions();
    }
    refresh();
  });

  // quick-filter chips toggle on/off
  root.addEventListener('click', e => {
    const chipEl = e.target.closest('[data-chip]');
    if (chipEl) {
      const { chip: key, value } = chipEl.dataset;
      state[key] = state[key] === value ? '' : value;
      root.querySelectorAll(`[data-chip="${key}"]`).forEach(c =>
        c.setAttribute('aria-pressed', String(state[key] === c.dataset.value)));
      refresh();
      return;
    }

    if (e.target.closest('#clearBtn')) {
      Object.assign(state, {
        q: '', topic: '', pattern: '', diff: '', status: '', prio: '',
        sheet: '', company: '', premium: '', due: '', sort: 'default', dir: 'asc',
      });
      document.getElementById('globalSearch').value = '';
      rerenderShell();
      return;
    }

    const th = e.target.closest('th.sortable');
    if (th) {
      const key = th.dataset.sort;
      state.dir = state.sort === key && state.dir === 'asc' ? 'desc' : 'asc';
      state.sort = key;
      $('#fSort').value = key;
      root.querySelectorAll('th.sortable').forEach(h => h.removeAttribute('aria-sort'));
      th.setAttribute('aria-sort', state.dir === 'asc' ? 'ascending' : 'descending');
      refresh();
      return;
    }

    if (e.target.closest('#moreBtn')) { renderChunk(); return; }
    if (e.target.closest('[data-act="ext"]')) return;   // let the LeetCode link through

    const cycleBtn = e.target.closest('[data-act="cycle"]');
    if (cycleBtn) {
      e.stopPropagation();
      const id = Number(cycleBtn.dataset.id);
      const p = store.cycleStatus(id);
      refreshRow(id);
      if (openId === id) openDrawer(id);
      toast(`${store.byId.get(id).name}: ${STATUS_MAP[p.s].label}`);
      return;
    }

    const tr = e.target.closest('tr[data-id]');
    if (tr) openDrawer(Number(tr.dataset.id));
  });

  root.addEventListener('keydown', e => {
    if (e.key === 'Enter' && e.target.classList.contains('q-title')) {
      e.preventDefault();
      openDrawer(Number(e.target.dataset.id));
    }
  });

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll, { passive: true });
}

function rerenderShell() {
  root.innerHTML = shell();
  refresh();
}

/* ------------------------------------------------------------------- api */

export function render(container, params) {
  root = container;
  applyParams(params);
  if (params.get('q')) document.getElementById('globalSearch').value = params.get('q');
  root.innerHTML = shell();
  wire();
  wireDrawer();
  refresh();
}

export function sync(params) {
  applyParams(params);
  rerenderShell();
}

export function setSearch(value) {
  state.q = value;
  refresh({ keepScroll: true });
}

export function onEscape() {
  closeDrawer();
}

export function onKey(e) {
  if (e.key === 'j') { e.preventDefault(); moveCursor(1); }
  else if (e.key === 'k') { e.preventDefault(); moveCursor(-1); }
  else if (e.key === 's') {
    const id = cursorId();
    if (id == null) return;
    e.preventDefault();
    const p = store.cycleStatus(id);
    refreshRow(id);
    toast(`${store.byId.get(id).name}: ${STATUS_MAP[p.s].label}`);
  } else if (e.key === 'o') {
    const id = cursorId();
    if (id != null) { e.preventDefault(); openDrawer(id); }
  }
}

export function destroy() {
  closeDrawer();
}
