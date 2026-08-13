/**
 * views/settings.js - backup, restore and housekeeping.
 *
 * Progress lives only in this browser's localStorage, so export/import is not
 * a nice-to-have here - it is the only way to move or protect your data.
 */

import { store, formatDate } from '../store.js';
import { toast, applyTheme } from '../app.js';

let root = null;

const esc = s => String(s).replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

function storageSize() {
  try {
    const raw = localStorage.getItem('dsa-tracker') || '';
    return `${(new Blob([raw]).size / 1024).toFixed(1)} KB`;
  } catch {
    return 'unavailable';
  }
}

function lastSavedText() {
  if (!store.lastSaved) return 'never';
  const d = new Date(store.lastSaved);
  return `${formatDate(d.toISOString().slice(0, 10))} at ${d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}`;
}

function html() {
  const s = store.stats();
  const tracked = Object.keys(store.progress).length;
  const m = store.meta;

  return `
  <div class="page-head">
    <h1>Settings</h1>
    <p>Your progress is stored in this browser only. Export it regularly.</p>
  </div>

  <div class="card">
    <h2>Backup &amp; restore</h2>
    <p>Download a JSON file with every status, date, note and rating. Keep it in your
       Drive or commit it to a private repo &mdash; clearing browser data wipes everything else.</p>
    <div class="row">
      <button class="btn btn-primary" id="exportBtn" type="button">Download backup</button>
      <button class="btn" id="importBtn" type="button">Restore from file</button>
      <button class="btn" id="mergeBtn" type="button">Merge from file</button>
      <input type="file" id="fileInput" accept="application/json,.json" hidden>
    </div>
    <p style="margin:.75rem 0 0;font-size:12.5px">
      <strong>Restore</strong> replaces everything. <strong>Merge</strong> keeps what you have and adds
      anything the file has that you do not.
    </p>
  </div>

  <div class="card">
    <h2>Your data</h2>
    <dl class="kv">
      <dt>Questions tracked</dt><dd>${tracked} of ${s.total}</dd>
      <dt>Solved</dt><dd>${s.solved} (${Math.round(s.pct * 100)}%)</dd>
      <dt>Marked interview ready</dt><dd>${s.ready}</dd>
      <dt>Average confidence</dt><dd>${s.avgConfidence ? s.avgConfidence.toFixed(2) : '-'}</dd>
      <dt>Revisions due now</dt><dd>${s.overdue + s.dueToday}</dd>
      <dt>Storage used</dt><dd>${storageSize()}</dd>
      <dt>Last saved</dt><dd>${lastSavedText()}</dd>
    </dl>
  </div>

  <div class="card">
    <h2>Appearance</h2>
    <p>Auto follows your operating system setting.</p>
    <div class="row">
      ${['auto', 'light', 'dark'].map(t => `
        <button class="chip" type="button" data-theme-pick="${t}"
                aria-pressed="${(store.settings.theme || 'auto') === t}">${t}</button>`).join('')}
    </div>
  </div>

  <div class="card">
    <h2>Starting from existing progress</h2>
    <p>Already solved questions elsewhere? This marks the first N questions of the
       <strong>P1 Core</strong> track as solved with confidence 3, so your dashboard is not
       starting from zero. It never overwrites a question you have already touched.</p>
    <div class="row">
      <input class="input" type="number" id="seedCount" min="1" max="166" value="86" style="max-width:110px">
      <button class="btn" id="seedBtn" type="button">Mark as solved</button>
    </div>
  </div>

  <div class="card">
    <h2>Question bank</h2>
    <dl class="kv">
      <dt>Questions</dt><dd>${m.counts.total}</dd>
      <dt>Topics / patterns</dt><dd>${m.counts.topics} / ${m.counts.patterns}</dd>
      <dt>Blind 75</dt><dd>${m.counts.sheets.blind75} (exact)</dd>
      <dt>NeetCode 150</dt><dd>${m.counts.sheets.neetcode150} (exact)</dd>
      <dt>Grind 169</dt><dd>${m.counts.sheets.grind169} (indicative)</dd>
      <dt>Striver</dt><dd>${m.counts.sheets.striver} (indicative)</dd>
      <dt>Premium-only</dt><dd>${m.counts.premium}</dd>
      <dt>Data generated</dt><dd>${esc(m.generated.slice(0, 10))}</dd>
    </dl>
    <p class="callout" style="margin-top:.8rem">
      Blind 75 and NeetCode 150 flags are exact. Grind 169 and Striver are indicative &mdash;
      Grind builds a per-user list by timeframe and Striver's sheets get revised, so those flags mean
      "commonly on that list", not an official roster. Company tags come from publicly reported
      interview experiences: signals, not leaks.
    </p>
  </div>

  <div class="card">
    <h2>Danger zone</h2>
    <p>Deletes all progress, notes and ratings in this browser. Export first.</p>
    <button class="btn btn-danger" id="resetBtn" type="button">Erase all my progress</button>
  </div>`;
}

function readFile(merge) {
  const input = root.querySelector('#fileInput');
  input.value = '';
  input.onchange = () => {
    const file = input.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const { imported, skipped } = store.import(String(reader.result), { merge });
        toast(`${merge ? 'Merged' : 'Restored'} ${imported} questions${skipped ? ` (${skipped} unknown skipped)` : ''}`);
        rerender();
      } catch (err) {
        toast(err.message, 'bad');
      }
    };
    reader.onerror = () => toast('Could not read that file.', 'bad');
    reader.readAsText(file);
  };
  input.click();
}

function rerender() {
  root.innerHTML = html();
}

function wire() {
  root.addEventListener('click', e => {
    const t = e.target;

    if (t.closest('#exportBtn')) { store.download(); toast('Backup downloaded'); return; }
    if (t.closest('#importBtn')) return readFile(false);
    if (t.closest('#mergeBtn')) return readFile(true);

    const themeBtn = t.closest('[data-theme-pick]');
    if (themeBtn) {
      store.setSetting('theme', themeBtn.dataset.themePick);
      applyTheme();
      rerender();
      return;
    }

    if (t.closest('#seedBtn')) {
      const n = Number(root.querySelector('#seedCount').value) || 0;
      if (n < 1) return;
      const done = store.seed(n);
      toast(`Marked ${done} P1 Core questions as solved`);
      rerender();
      return;
    }

    if (t.closest('#resetBtn')) {
      if (!confirm('Erase all progress in this browser? This cannot be undone.')) return;
      store.reset();
      toast('All progress erased');
      rerender();
    }
  });
}

export function render(container) {
  root = container;
  rerender();
  wire();
}
