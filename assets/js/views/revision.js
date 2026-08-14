/**
 * views/revision.js - the spaced repetition queue.
 *
 * The store owns all scheduling logic (nextReview / dueState); this view only
 * groups and presents it. Tab selection round-trips through the URL hash so a
 * particular queue stays bookmarkable, matching the questions view.
 */

import {
  store, LADDER, LADDER_FULL, SOLVED_STATES,
  today, addDays, daysBetween, formatDate,
} from '../store.js';
import { toast, updateHash } from '../app.js';

const TABS = [
  { id: 'due',       label: 'Due now',   states: ['overdue', 'today'] },
  { id: 'soon',      label: 'Due soon',  states: ['soon'] },
  { id: 'scheduled', label: 'Scheduled', states: ['scheduled'] },
  { id: 'complete',  label: 'Completed', states: ['complete'] },
];

const state = { tab: 'due', q: '', topic: '' };
let root = null;
let onChange = null;

const esc = s => String(s).replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

/* -------------------------------------------------------------------- data */

/** Every solved question, decorated with its schedule. */
function rows() {
  const out = [];
  for (const q of store.questions) {
    const p = store.get(q.id);
    if (!SOLVED_STATES.has(p.s)) continue;
    const due = store.nextReview(q.id);
    const dueState = store.dueState(q.id);
    out.push({
      q, p, due, dueState,
      passes: p.r.filter(Boolean).length,
      daysLate: due ? daysBetween(due, today()) : 0,
      // Long-term checkpoints run from the last touch, same anchor the store uses.
      anchor: (p.r.some(Boolean) && p.lr) ? p.lr : p.sd,
    });
  }
  return out.sort((a, b) => b.daysLate - a.daysLate || a.q.id - b.q.id);
}

function matches(r) {
  if (state.topic && r.q.topic !== state.topic) return false;
  if (state.q) {
    const hay = `${r.q.lc} ${r.q.name} ${r.q.topic} ${r.q.pattern}`.toLowerCase();
    if (!hay.includes(state.q.toLowerCase())) return false;
  }
  return true;
}

/* ------------------------------------------------------------------ pieces */

/** Three tracked passes, then the long-term reinforcement checkpoints. */
function ladder(r) {
  const dots = [0, 1, 2].map(i => {
    const done = !!r.p.r[i];
    const label = `Pass ${i + 1} - ${LADDER[i]} day${LADDER[i] === 1 ? '' : 's'}`;
    return `<i class="${done ? 'on' : ''}" title="${label}${done ? ' (done)' : ''}"></i>`;
  }).join('');

  const long = LADDER_FULL.slice(4).map(d => {
    const when = addDays(r.anchor, d);
    const passed = daysBetween(when, today()) >= 0;
    return `<span class="chk ${passed ? 'passed' : ''}" title="Reinforcement checkpoint">D${d} ${formatDate(when)}</span>`;
  }).join('');

  return `<span class="pass-track" aria-label="${r.passes} of 3 revision passes done">${dots}</span>
          <span class="chk-row">${long}</span>`;
}

function dueLabel(r) {
  if (r.dueState === 'overdue') return `${r.daysLate} day${r.daysLate === 1 ? '' : 's'} late`;
  if (r.dueState === 'today') return 'due today';
  if (r.dueState === 'complete') return 'cycle complete';
  return formatDate(r.due);
}

function row(r) {
  const { q } = r;
  return `
    <li class="rev-row" data-id="${q.id}">
      <div class="rev-main">
        <div class="rev-head">
          <span class="rev-lc">${q.lc}</span>
          <a class="rev-title" href="${q.url}" target="_blank" rel="noopener">${esc(q.name)}</a>
          <span class="tag tag-${q.difficulty.toLowerCase()}">${q.difficulty}</span>
        </div>
        <div class="rev-meta">${esc(q.topic)} &middot; ${esc(q.pattern)}
          <span class="dim">&middot; solved ${formatDate(r.p.sd)}</span>
        </div>
        <div class="rev-ladder">${ladder(r)}</div>
      </div>
      <div class="rev-side">
        <span class="due-pill due-${r.dueState}">${dueLabel(r)}</span>
        <div class="rev-actions">
          ${r.passes < 3
            ? `<button class="btn-mini" data-revise="${q.id}">Revised</button>`
            : `<button class="btn-mini" data-restart="${q.id}">Restart</button>`}
        </div>
      </div>
    </li>`;
}

const EMPTY = {
  due: ['Nothing due right now.', 'Clear this queue every morning before starting new questions - forgotten questions cost more than unsolved ones.'],
  soon: ['Nothing due in the next couple of days.', 'Anything you solve today shows up here tomorrow.'],
  scheduled: ['Nothing scheduled further out yet.', 'Solve a question and it enters the ladder automatically.'],
  complete: ['No completed cycles yet.', 'A question reaches this list after all three revision passes.'],
};

/* ------------------------------------------------------------------ render */

function html() {
  const all = rows();
  const counts = Object.fromEntries(TABS.map(t => [t.id, all.filter(r => t.states.includes(r.dueState)).length]));
  const tab = TABS.find(t => t.id === state.tab) || TABS[0];
  const list = all.filter(r => tab.states.includes(r.dueState)).filter(matches);
  const topics = [...new Set(all.map(r => r.q.topic))].sort();
  const unsolved = store.questions.length - all.length;

  return `
  <section class="rev">
    <div class="rev-strip">
      ${TABS.map(t => `
        <button class="rev-tab ${t.id === tab.id ? 'active' : ''}" data-tab="${t.id}">
          <span class="rev-tab-n ${t.id === 'due' && counts[t.id] ? 'hot' : ''}">${counts[t.id]}</span>
          <span>${t.label}</span>
        </button>`).join('')}
      <div class="rev-strip-end">
        <strong>${all.length}</strong> in the ladder
        <span class="dim">&middot; ${unsolved} not solved yet</span>
      </div>
    </div>

    <div class="filters rev-filters">
      <label class="field">
        <span>Search</span>
        <input class="input" id="revSearch" type="search" placeholder="Question, topic or pattern"
               value="${esc(state.q)}">
      </label>
      <label class="field">
        <span>Topic</span>
        <select id="revTopic">
          <option value="">All topics</option>
          ${topics.map(t => `<option value="${esc(t)}" ${t === state.topic ? 'selected' : ''}>${esc(t)}</option>`).join('')}
        </select>
      </label>
      ${(state.q || state.topic) ? `<button class="chip" data-clear="1">Clear filters</button>` : ''}
    </div>

    ${list.length
      ? `<ul class="rev-list">${list.map(row).join('')}</ul>`
      : `<div class="empty">
           <h3>${EMPTY[tab.id][0]}</h3>
           <p>${(state.q || state.topic) ? 'No matches for the current filters.' : EMPTY[tab.id][1]}</p>
         </div>`}
  </section>`;
}

function paint() {
  if (!root) return;
  const y = window.scrollY;
  root.innerHTML = html();
  window.scrollTo(0, y);
}

function syncHash() {
  const params = new URLSearchParams();
  if (state.tab !== 'due') params.set('tab', state.tab);
  if (state.q) params.set('q', state.q);
  if (state.topic) params.set('topic', state.topic);
  updateHash('revision', params);
}

export function render(container, params) {
  root = container;
  state.tab = TABS.some(t => t.id === params.get('tab')) ? params.get('tab') : 'due';
  state.q = params.get('q') || '';
  state.topic = params.get('topic') || '';
  paint();

  root.addEventListener('click', e => {
    const tab = e.target.closest('[data-tab]');
    if (tab) { state.tab = tab.dataset.tab; syncHash(); paint(); return; }

    if (e.target.closest('[data-clear]')) {
      state.q = ''; state.topic = ''; syncHash(); paint(); return;
    }

    const revise = e.target.closest('[data-revise]');
    if (revise) {
      const id = Number(revise.dataset.revise);
      const q = store.questions.find(x => x.id === id);
      if (store.markRevised(id)) {
        const next = store.nextReview(id);
        toast(`${q.name} - next review ${formatDate(next)}`, 'good');
      }
      return;
    }

    const restart = e.target.closest('[data-restart]');
    if (restart) {
      const id = Number(restart.dataset.restart);
      const q = store.questions.find(x => x.id === id);
      // Start the ladder again from today, for something gone stale.
      store.set(id, { s: 'solved', sd: today(), lr: '', r: [0, 0, 0] });
      toast(`Restarted the cycle for ${q.name}`, '');
    }
  });

  root.addEventListener('input', e => {
    if (e.target.id !== 'revSearch') return;
    // paint() rebuilds the DOM, so capture the caret before the input node is
    // replaced and restore it afterwards - otherwise editing mid-string jumps
    // the cursor to the end on every keystroke.
    const caret = e.target.selectionStart;
    state.q = e.target.value;
    syncHash();
    paint();
    reFocus('revSearch', caret);
  });
  root.addEventListener('change', e => {
    if (e.target.id === 'revTopic') { state.topic = e.target.value; syncHash(); paint(); }
  });

  onChange = () => paint();
  store.addEventListener('change', onChange);
}

/** paint() replaces the DOM, so put the caret back where the user left it. */
function reFocus(id, caret) {
  const node = document.getElementById(id);
  if (!node) return;
  const pos = Math.min(caret ?? node.value.length, node.value.length);
  node.focus();
  node.setSelectionRange(pos, pos);
}

export function sync(params) {
  state.tab = TABS.some(t => t.id === params.get('tab')) ? params.get('tab') : state.tab;
  paint();
}

export function destroy() {
  if (onChange) store.removeEventListener('change', onChange);
  onChange = null;
  root = null;
}
