/**
 * views/plan.js - the 16-week roadmap as a working checklist.
 *
 * The plan itself comes from data/questions.json, generated from the same
 * Python source that renders the Excel workbook and the PDF guide, so the
 * three can never disagree. Only the tick state lives in the browser.
 */

import { store } from '../store.js';
import { toast } from '../app.js';

let root = null;
let onChange = null;

const esc = s => String(s ?? '').replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const RULES = [
  ['The 25-minute rule', 'Stuck for 25 minutes? Read only the approach, close the tab, then implement it yourself. Reading a full solution and nodding along teaches you nothing while feeling like progress.'],
  ['Name the pattern before you code', 'Out loud. "This is binary search on the answer." If you cannot name it, you are matching on the problem statement rather than the structure.'],
  ['Revision beats new questions', 'Clear the due queue before starting anything new. Solving 400 questions once and remembering 90 is worse than solving 200 and remembering 190.'],
  ['One line of notes, every time', 'Not a summary of the solution - the single insight that unlocks it. That is what you re-read before an interview, not your code.'],
  ['Be honest with confidence', 'A 4 you did not earn removes a weak topic from your radar and quietly guarantees you fail that question for real.'],
  ['Two Hard questions a week from week 6', 'Not more. Hards build depth; Mediums win interviews. Most intern and new-grad loops are two Mediums under time pressure.'],
  ['One timed mock at the weekend', 'Two questions, 45 minutes, blank file, no autocomplete, narrating out loud. The highest-value hour of your week, and the one everyone skips.'],
];

const done = () => store.settings.planDone || {};

function progress(plan) {
  const weeks = plan.filter(p => p.week);
  const ticked = weeks.filter(p => done()[p.week]).length;
  return { ticked, total: weeks.length, pct: weeks.length ? ticked / weeks.length : 0 };
}

function html() {
  const plan = store.meta?.studyPlan || [];
  if (!plan.length) {
    return `<div class="empty"><h3>No study plan in this data file</h3>
            <p>Regenerate <code>data/questions.json</code> with <code>python tools/build_data.py</code>.</p></div>`;
  }
  const p = progress(plan);

  return `
  <section class="plan">
    <div class="card plan-head">
      <div>
        <h2 class="card-title">16-week roadmap</h2>
        <p class="plan-lede">
          Built around your starting point: strong on Linked Lists and Trees, comfortable with
          Arrays, Binary Search and basic DP, currently learning Heaps. Java throughout.
          Tick a week when you finish it - the plan is a guide, not a contract.
        </p>
      </div>
      <div class="plan-progress">
        <strong>${p.ticked}<span class="dim"> / ${p.total}</span></strong>
        <div class="bar"><i class="tone-p3" style="width:${p.pct * 100}%"></i></div>
        <small>${Math.round(p.pct * 100)}% of the roadmap</small>
      </div>
    </div>

    <ol class="plan-list">
      ${plan.map(item => item.phase
        ? `<li class="plan-phase">${esc(item.phase)}</li>`
        : `<li class="plan-week ${done()[item.week] ? 'is-done' : ''}">
             <label class="plan-check">
               <input type="checkbox" data-week="${esc(item.week)}" ${done()[item.week] ? 'checked' : ''}>
               <span class="plan-week-name">${esc(item.week)}</span>
             </label>
             <div class="plan-body">
               <strong class="plan-focus">${esc(item.focus)}</strong>
               <div class="plan-patterns">${esc(item.patterns)}</div>
               <div class="plan-meta">
                 <span class="tag tag-sheet">${esc(item.volume)}</span>
               </div>
               <p class="plan-note">${esc(item.note)}</p>
             </div>
           </li>`).join('')}
    </ol>

    <div class="card">
      <h2 class="card-title">Rules that matter more than the schedule</h2>
      <ul class="plan-rules">
        ${RULES.map(([t, d]) => `<li><strong>${esc(t)}.</strong> ${esc(d)}</li>`).join('')}
      </ul>
    </div>
  </section>`;
}

function paint() {
  if (!root) return;
  const y = window.scrollY;
  root.innerHTML = html();
  window.scrollTo(0, y);
}

export function render(container) {
  root = container;
  paint();

  root.addEventListener('change', e => {
    const box = e.target.closest('[data-week]');
    if (!box) return;
    const next = { ...done() };
    if (box.checked) next[box.dataset.week] = 1;
    else delete next[box.dataset.week];
    store.setSetting('planDone', next);
    paint();
    if (box.checked) toast(`${box.dataset.week} complete`, 'good');
  });

  onChange = () => paint();
  store.addEventListener('change', onChange);
}

export function destroy() {
  if (onChange) store.removeEventListener('change', onChange);
  onChange = null;
  root = null;
}
