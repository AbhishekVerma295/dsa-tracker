/**
 * views/interviews.js - a log of every OA and interview round.
 *
 * The questions you were actually asked are the best available signal for what
 * to study next, so this view exists to capture them while they are fresh.
 * Rows live in store.interviews and travel with the normal export/import.
 */

import { store, today, formatDate } from '../store.js';
import { toast } from '../app.js';

const ROUNDS = ['Online Assessment', 'Phone Screen', 'DSA Round 1', 'DSA Round 2',
                'System / LLD', 'Hiring Manager', 'Bar Raiser', 'HR / Behavioural'];
const MODES = ['Online Assessment', 'Phone', 'Video', 'On-site', 'Campus'];
const OUTCOMES = ['Pending', 'Cleared', 'Rejected', 'On Hold', 'Offer'];
const FELT = ['Easy', 'Medium', 'Hard', 'Very Hard'];

let root = null;
let onChange = null;
let editing = null;      // id being edited, or 'new', or null

const esc = s => String(s ?? '').replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const opts = (list, sel) =>
  list.map(o => `<option value="${esc(o)}" ${o === sel ? 'selected' : ''}>${esc(o)}</option>`).join('');

/* -------------------------------------------------------------------- form */

function form(rec) {
  const r = rec || { date: today(), outcome: 'Pending' };
  const isNew = !rec;
  return `
  <form class="iv-form card" id="ivForm">
    <h2 class="card-title">${isNew ? 'Log a round' : 'Edit round'}</h2>
    <div class="iv-grid">
      <label class="field"><span>Company *</span>
        <input class="input" name="company" required value="${esc(r.company)}" placeholder="Amazon"></label>
      <label class="field"><span>Role</span>
        <input class="input" name="role" value="${esc(r.role)}" placeholder="SDE Intern"></label>
      <label class="field"><span>Date</span>
        <input class="input" name="date" type="date" value="${esc(r.date)}"></label>
      <label class="field"><span>Round</span>
        <select name="round">${opts(ROUNDS, r.round)}</select></label>
      <label class="field"><span>Mode</span>
        <select name="mode">${opts(MODES, r.mode)}</select></label>
      <label class="field"><span>Difficulty felt</span>
        <select name="felt">${opts(FELT, r.felt)}</select></label>
      <label class="field"><span>Outcome</span>
        <select name="outcome">${opts(OUTCOMES, r.outcome)}</select></label>
      <label class="field wide"><span>Questions you were asked</span>
        <input class="input" name="asked" value="${esc(r.asked)}"
               placeholder="LC 200 Number of Islands, then a follow-up on shortest path"></label>
      <label class="field wide"><span>What went wrong</span>
        <textarea class="input" name="wrong" rows="2"
                  placeholder="Froze on the DP transition; did not state the recurrence before coding">${esc(r.wrong)}</textarea></label>
      <label class="field wide"><span>Action taken</span>
        <textarea class="input" name="action" rows="2"
                  placeholder="Redo 5 grid-BFS questions this week; practise narrating the approach first">${esc(r.action)}</textarea></label>
    </div>
    <div class="iv-form-actions">
      <button type="submit" class="btn-primary">${isNew ? 'Add round' : 'Save changes'}</button>
      <button type="button" class="btn-ghost" data-cancel="1">Cancel</button>
    </div>
  </form>`;
}

/* -------------------------------------------------------------------- rows */

function row(r) {
  return `
  <li class="iv-row">
    <div class="iv-main">
      <div class="iv-head">
        <strong class="iv-company">${esc(r.company) || 'Untitled'}</strong>
        ${r.role ? `<span class="iv-role">${esc(r.role)}</span>` : ''}
        <span class="tag tag-sheet">${esc(r.round) || 'Round'}</span>
        ${r.mode ? `<span class="tag tag-prem">${esc(r.mode)}</span>` : ''}
        ${r.felt ? `<span class="tag tag-${r.felt.toLowerCase().replace(/\s+/g, '-')}">${esc(r.felt)}</span>` : ''}
      </div>
      ${r.asked ? `<div class="iv-asked"><span class="dim">Asked:</span> ${esc(r.asked)}</div>` : ''}
      ${r.wrong ? `<div class="iv-note"><span class="dim">Went wrong:</span> ${esc(r.wrong)}</div>` : ''}
      ${r.action ? `<div class="iv-note"><span class="dim">Action:</span> ${esc(r.action)}</div>` : ''}
    </div>
    <div class="iv-side">
      <span class="iv-date">${r.date ? formatDate(r.date) : ''}</span>
      <span class="outcome o-${(r.outcome || 'pending').toLowerCase().replace(/\s+/g, '-')}">${esc(r.outcome) || 'Pending'}</span>
      <div class="rev-actions">
        <button class="btn-mini" data-edit="${r.id}">Edit</button>
        <button class="btn-mini danger" data-del="${r.id}">Delete</button>
      </div>
    </div>
  </li>`;
}

/* ------------------------------------------------------------------ render */

function html() {
  const s = store.interviewStats();
  const rows = store.interviews;
  const editRec = editing && editing !== 'new' ? rows.find(r => r.id === editing) : null;

  return `
  <section class="iv">
    <div class="hero-kpis iv-kpis">
      ${[['Companies', s.companies], ['Rounds logged', s.rounds], ['Cleared', s.cleared],
         ['Offers', s.offers], ['Pending', s.pending],
         ['Clear rate', s.rounds ? `${Math.round(s.clearRate * 100)}%` : '-']]
        .map(([l, v]) => `<div class="kpi"><span class="kpi-label">${l}</span>
                          <strong class="kpi-value">${v}</strong></div>`).join('')}
    </div>

    ${editing ? form(editRec) : `
      <div class="iv-bar">
        <button class="btn-primary" data-new="1">Log a round</button>
        <span class="dim">Fill this in the same day - detail fades fast, and what you were
        actually asked is the best guide to what to study next.</span>
      </div>`}

    ${rows.length
      ? `<ul class="iv-list">${rows.map(row).join('')}</ul>`
      : `<div class="empty">
           <h3>No rounds logged yet</h3>
           <p>Add your first OA or interview. Over time this becomes the most useful page
              here: the questions companies actually ask you, and what tripped you up.</p>
         </div>`}
  </section>`;
}

function paint() {
  if (!root) return;
  const y = window.scrollY;
  root.innerHTML = html();
  window.scrollTo(0, y);
}

function readForm(f) {
  const d = Object.fromEntries(new FormData(f).entries());
  d.company = (d.company || '').trim();
  return d;
}

export function render(container) {
  root = container;
  editing = null;
  paint();

  root.addEventListener('click', e => {
    if (e.target.closest('[data-new]')) { editing = 'new'; paint(); focusFirst(); return; }
    if (e.target.closest('[data-cancel]')) { editing = null; paint(); return; }

    const edit = e.target.closest('[data-edit]');
    if (edit) { editing = edit.dataset.edit; paint(); focusFirst(); return; }

    const del = e.target.closest('[data-del]');
    if (del) {
      const rec = store.interviews.find(r => r.id === del.dataset.del);
      // Deleting a hand-written note is not recoverable, so confirm first.
      if (!confirm(`Delete the ${rec?.company || 'this'} round? This cannot be undone.`)) return;
      store.deleteInterview(del.dataset.del);
      toast('Round deleted', '');
    }
  });

  root.addEventListener('submit', e => {
    if (e.target.id !== 'ivForm') return;
    e.preventDefault();
    const data = readForm(e.target);
    if (!data.company) { toast('Company is required', 'bad'); return; }
    if (editing === 'new') { store.addInterview(data); toast('Round logged', 'good'); }
    else { store.updateInterview(editing, data); toast('Round updated', 'good'); }
    editing = null;
    paint();
  });

  onChange = () => paint();
  store.addEventListener('change', onChange);
}

function focusFirst() {
  document.querySelector('#ivForm [name="company"]')?.focus();
}

export function onEscape() {
  if (editing) { editing = null; paint(); }
}

export function destroy() {
  if (onChange) store.removeEventListener('change', onChange);
  onChange = null;
  root = null;
  editing = null;
}
