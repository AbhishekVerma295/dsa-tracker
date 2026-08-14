/**
 * views/dashboard.js - the read-only command centre.
 *
 * Everything here is derived from the store on each render; nothing is cached
 * or duplicated. Charts are hand-rolled inline SVG rather than a charting
 * library: a progress ring and a few bars do not justify a 70 KB dependency,
 * and inline SVG inherits the theme tokens automatically in light and dark.
 */

import { store, today } from '../store.js';
import { toast } from '../app.js';

let root = null;
let onChange = null;

const pct = n => `${Math.round(n * 100)}%`;
const esc = s => String(s).replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

/* ------------------------------------------------------------------ pieces */

/** Progress ring. Radius/circumference maths kept in one place. */
function ring(fraction, size = 132, stroke = 13) {
  const r = (size - stroke) / 2;
  const circ = 2 * Math.PI * r;
  const offset = circ * (1 - Math.min(Math.max(fraction, 0), 1));
  const mid = size / 2;
  return `
    <svg class="ring" viewBox="0 0 ${size} ${size}" role="img"
         aria-label="${pct(fraction)} of all questions solved">
      <circle class="ring-track" cx="${mid}" cy="${mid}" r="${r}" stroke-width="${stroke}" fill="none"/>
      <circle class="ring-fill" cx="${mid}" cy="${mid}" r="${r}" stroke-width="${stroke}" fill="none"
              stroke-linecap="round" stroke-dasharray="${circ.toFixed(1)}"
              stroke-dashoffset="${offset.toFixed(1)}"
              transform="rotate(-90 ${mid} ${mid})"/>
    </svg>`;
}

function kpi(label, value, sub, tone = '') {
  return `
    <div class="kpi ${tone}">
      <span class="kpi-label">${label}</span>
      <strong class="kpi-value">${value}</strong>
      <small class="kpi-sub">${sub}</small>
    </div>`;
}

/** Labelled progress bar used for difficulty and priority breakdowns. */
function meter(label, done, total, tone, hint = '') {
  const frac = total ? done / total : 0;
  return `
    <div class="meter">
      <div class="meter-head">
        <span class="meter-label">${label}${hint ? ` <em>${hint}</em>` : ''}</span>
        <span class="meter-num">${done}<span class="dim"> / ${total}</span></span>
      </div>
      <div class="bar"><i class="tone-${tone}" style="width:${frac * 100}%"></i></div>
    </div>`;
}

/** Heat band 0-4 from the mastery score; 0 is reserved for untouched. */
function band(row) {
  if (!row.solved) return 0;
  if (row.mastery < 0.25) return 1;
  if (row.mastery < 0.5) return 2;
  if (row.mastery < 0.75) return 3;
  return 4;
}

function heatTile(row) {
  return `
    <a class="heat" data-heat="${esc(row.name)}" href="#/questions?topic=${encodeURIComponent(row.name)}"
       data-band="${band(row)}" title="${esc(row.name)} — ${row.solved}/${row.total} solved, mastery ${pct(row.mastery)}">
      <span class="heat-name">${esc(row.name)}</span>
      <span class="heat-num">${row.solved}<span class="dim">/${row.total}</span></span>
    </a>`;
}

function queueRow(item) {
  const { q, state, daysLate } = item;
  const when = state === 'overdue'
    ? `${daysLate} day${daysLate === 1 ? '' : 's'} late`
    : state === 'today' ? 'due today' : 'due soon';
  return `
    <li class="qrow">
      <div class="qrow-main">
        <a class="qrow-title" href="${q.url}" target="_blank" rel="noopener">${esc(q.name)}</a>
        <span class="qrow-meta">${esc(q.topic)} &middot; ${esc(q.difficulty)}</span>
      </div>
      <span class="due-pill due-${state}">${when}</span>
      <button class="btn-mini" data-revise="${q.id}">Revised</button>
    </li>`;
}

function nextRow(q) {
  return `
    <li class="qrow">
      <div class="qrow-main">
        <a class="qrow-title" href="${q.url}" target="_blank" rel="noopener">${esc(q.name)}</a>
        <span class="qrow-meta">${esc(q.topic)} &middot; ${esc(q.pattern)}</span>
      </div>
      <span class="tag tag-${q.priority.toLowerCase()}">${q.priority}</span>
      <span class="tag tag-${q.difficulty.toLowerCase()}">${q.difficulty}</span>
      <button class="btn-mini" data-solve="${q.id}">Solved</button>
    </li>`;
}

/* ------------------------------------------------------------------ render */

function html() {
  const s = store.stats();
  const topics = store.topicStats().sort((a, b) => a.mastery - b.mastery || a.name.localeCompare(b.name));
  const patterns = store.patternStats()
    .filter(p => p.mastery < 0.8)
    .sort((a, b) => a.mastery - b.mastery || b.total - a.total)
    .slice(0, 8);
  const queue = store.revisionQueue();
  // The queue also carries "due soon" items so you can see what is coming, but
  // the badge must only count what is actually actionable today - otherwise
  // solving a batch today shows a red 39 when nothing is genuinely due.
  const actionable = queue.filter(i => i.state === 'overdue' || i.state === 'today').length;
  const next = store.nextUp(5);
  const streak = store.streak();
  const dueNow = s.overdue + s.dueToday;

  const strongest = [...topics].reverse().filter(t => t.solved > 0).slice(0, 3);

  return `
  <section class="dash">

    <div class="dash-hero">
      <div class="hero-ring">
        ${ring(s.pct)}
        <div class="hero-ring-text">
          <strong>${pct(s.pct)}</strong>
          <small>${s.solved} of ${s.total}</small>
        </div>
      </div>
      <div class="hero-kpis">
        ${kpi('Solved', s.solved, `${s.total - s.solved} to go`)}
        ${kpi('Interview ready', s.ready, 'can re-solve cleanly', 'good')}
        ${kpi('Due now', dueNow, dueNow ? 'revise before new work' : 'nothing overdue',
              dueNow ? 'warn' : '')}
        ${kpi('Streak', streak, streak === 1 ? 'day' : 'days', streak ? 'good' : '')}
        ${kpi('Avg confidence', s.avgConfidence ? s.avgConfidence.toFixed(1) : '—', 'out of 5')}
        ${kpi('Stuck', s.stuck, 'need a second pass', s.stuck ? 'bad' : '')}
      </div>
    </div>

    <div class="dash-grid">
      <div class="card">
        <h2 class="card-title">By difficulty</h2>
        ${meter('Easy', s.difficulty.Easy.s, s.difficulty.Easy.t, 'easy')}
        ${meter('Medium', s.difficulty.Medium.s, s.difficulty.Medium.t, 'medium')}
        ${meter('Hard', s.difficulty.Hard.s, s.difficulty.Hard.t, 'hard')}
      </div>

      <div class="card">
        <h2 class="card-title">Priority track <small class="card-note">study in this order</small></h2>
        ${meter('P1 Core', s.priority.P1.s, s.priority.P1.t, 'p1', 'must do')}
        ${meter('P2 High value', s.priority.P2.s, s.priority.P2.t, 'p2', 'rounds you out')}
        ${meter('P3 Depth', s.priority.P3.s, s.priority.P3.t, 'p3', 'stretch')}
      </div>
    </div>

    <div class="dash-grid">
      <div class="card">
        <h2 class="card-title">
          Revision due
          ${actionable ? `<span class="count-pill">${actionable}</span>` : ''}
          <small class="card-note">${actionable ? 'clear these before new questions' : 'nothing overdue'}</small>
        </h2>
        ${queue.length ? `
          <ul class="qlist">${queue.slice(0, 6).map(queueRow).join('')}</ul>
          ${queue.length > 6 ? `<p class="card-foot">+ ${queue.length - 6} more scheduled</p>` : ''}
        ` : `<p class="card-empty">Nothing scheduled. Solve something new and it will queue itself for tomorrow.</p>`}
      </div>

      <div class="card">
        <h2 class="card-title">Up next <small class="card-note">highest priority unsolved</small></h2>
        ${next.length
          ? `<ul class="qlist">${next.map(nextRow).join('')}</ul>`
          : `<p class="card-empty">Every question is solved. Go and interview.</p>`}
      </div>
    </div>

    <div class="card">
      <h2 class="card-title">
        Topic mastery
        <small class="card-note">60% coverage + 40% confidence &middot; click a tile to filter</small>
      </h2>
      <div class="heatmap">${topics.map(heatTile).join('')}</div>
      <div class="heat-legend">
        <span>Untouched</span>
        <i data-band="0"></i><i data-band="1"></i><i data-band="2"></i><i data-band="3"></i><i data-band="4"></i>
        <span>Interview ready</span>
      </div>
    </div>

    <div class="dash-grid">
      <div class="card">
        <h2 class="card-title">Weakest patterns <small class="card-note">what interviewers actually test</small></h2>
        ${patterns.length ? `
          <ul class="rank">
            ${patterns.map((p, i) => `
              <li>
                <span class="rank-n">${i + 1}</span>
                <a class="rank-name" href="#/questions?pattern=${encodeURIComponent(p.name)}">${esc(p.name)}</a>
                <span class="rank-meta">${esc(p.topic)}</span>
                <span class="rank-num">${p.solved}<span class="dim">/${p.total}</span></span>
              </li>`).join('')}
          </ul>` : `<p class="card-empty">Every pattern is above 80% mastery.</p>`}
      </div>

      <div class="card">
        <h2 class="card-title">Strongest topics</h2>
        ${strongest.length ? `
          <ul class="rank">
            ${strongest.map((t, i) => `
              <li>
                <span class="rank-n">${i + 1}</span>
                <a class="rank-name" href="#/questions?topic=${encodeURIComponent(t.name)}">${esc(t.name)}</a>
                <span class="rank-meta">mastery ${pct(t.mastery)}</span>
                <span class="rank-num">${t.solved}<span class="dim">/${t.total}</span></span>
              </li>`).join('')}
          </ul>` : `<p class="card-empty">Solve a few questions and your strongest topics will appear here.</p>`}
      </div>
    </div>

  </section>`;
}

function paint() {
  if (!root) return;
  // Preserve scroll position so ticking a button does not jump the page.
  const y = window.scrollY;
  root.innerHTML = html();
  window.scrollTo(0, y);
}

export function render(container) {
  root = container;
  paint();

  root.addEventListener('click', e => {
    const revise = e.target.closest('[data-revise]');
    if (revise) {
      const id = Number(revise.dataset.revise);
      const q = store.questions.find(x => x.id === id);
      if (store.markRevised(id)) toast(`Revision logged: ${q.name}`, 'good');
      else toast('All three revision passes are already done.', '');
      return;
    }
    const solve = e.target.closest('[data-solve]');
    if (solve) {
      const id = Number(solve.dataset.solve);
      const q = store.questions.find(x => x.id === id);
      store.set(id, { s: 'solved', sd: today() });
      toast(`Marked solved: ${q.name}`, 'good');
    }
  });

  onChange = () => paint();
  store.addEventListener('change', onChange);
}

export function destroy() {
  if (onChange) store.removeEventListener('change', onChange);
  onChange = null;
  root = null;
}
