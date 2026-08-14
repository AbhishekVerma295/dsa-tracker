/**
 * app.js - shell, hash router, theme and global chrome.
 *
 * Hash routing is deliberate: GitHub Pages serves static files with no
 * rewrite rules, so "#/questions?topic=Arrays" survives a hard refresh and a
 * pasted link without any server configuration.
 */

import { store } from './store.js';
import * as dashboardView from './views/dashboard.js';
import * as questionsView from './views/questions.js';
import * as revisionView from './views/revision.js';
import * as analyticsView from './views/analytics.js';
import * as interviewsView from './views/interviews.js';
import * as planView from './views/plan.js';
import * as settingsView from './views/settings.js';

const ROUTES = {
  dashboard: dashboardView,
  questions: questionsView,
  revision: revisionView,
  analytics: analyticsView,
  interviews: interviewsView,
  plan: planView,
  settings: settingsView,
};
const TITLES = {
  dashboard: 'Dashboard',
  questions: 'Questions',
  revision: 'Revision',
  analytics: 'Analytics',
  interviews: 'Interview log',
  plan: 'Study plan',
  settings: 'Settings',
};
const DEFAULT_ROUTE = 'dashboard';

const el = {
  view: document.getElementById('view'),
  search: document.getElementById('globalSearch'),
  themeBtn: document.getElementById('themeBtn'),
  menuBtn: document.getElementById('menuBtn'),
  sidebar: document.getElementById('sidebar'),
  scrim: document.getElementById('scrim'),
  toastHost: document.getElementById('toastHost'),
  sideBar: document.getElementById('sideProgressBar'),
  sidePct: document.getElementById('sideProgressPct'),
  sideText: document.getElementById('sideProgressText'),
  navBadge: document.getElementById('navDueBadge'),
  timerBtn: document.getElementById('timerBtn'),
  timerLabel: document.getElementById('timerLabel'),
  helpBtn: document.getElementById('helpBtn'),
  helpModal: document.getElementById('helpModal'),
  helpBody: document.getElementById('helpBody'),
  helpClose: document.getElementById('helpClose'),
  banner: document.getElementById('backupBanner'),
  bannerDetail: document.getElementById('backupDetail'),
  backupNow: document.getElementById('backupNow'),
  backupLater: document.getElementById('backupLater'),
};

let current = null;      // { name, module }
let suppressHashChange = false;

/* ------------------------------------------------------------------ toast */

export function toast(message, kind = '') {
  const node = document.createElement('div');
  node.className = `toast ${kind}`.trim();
  node.textContent = message;
  el.toastHost.appendChild(node);
  setTimeout(() => node.remove(), 2600);
}

/* ------------------------------------------------------------------ theme */

const THEME_ORDER = ['auto', 'light', 'dark'];

function resolveTheme(pref) {
  if (pref === 'auto') {
    return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  return pref;
}

export function applyTheme() {
  const pref = store.settings.theme || 'auto';
  document.documentElement.dataset.theme = resolveTheme(pref);
  el.themeBtn.title = `Theme: ${pref} (click to change)`;
  el.themeBtn.setAttribute('aria-label', `Theme: ${pref}. Click to change.`);
}

function cycleTheme() {
  const pref = store.settings.theme || 'auto';
  const next = THEME_ORDER[(THEME_ORDER.indexOf(pref) + 1) % THEME_ORDER.length];
  store.setSetting('theme', next);
  applyTheme();
  toast(`Theme: ${next}`);
}

/* ----------------------------------------------------------------- router */

function parseHash() {
  const raw = location.hash.replace(/^#\/?/, '');
  const [path, query = ''] = raw.split('?');
  const name = ROUTES[path] ? path : DEFAULT_ROUTE;
  return { name, params: new URLSearchParams(query) };
}

/** Rewrite the hash without tearing down and re-rendering the current view. */
export function updateHash(name, params) {
  const qs = params.toString();
  const next = `#/${name}${qs ? `?${qs}` : ''}`;
  if (next === location.hash) return;
  suppressHashChange = true;
  history.replaceState(null, '', next);
  queueMicrotask(() => { suppressHashChange = false; });
}

function setActiveNav(name) {
  document.querySelectorAll('.nav-item').forEach(a => {
    const on = a.dataset.route === name;
    a.classList.toggle('active', on);
    if (on) a.setAttribute('aria-current', 'page');
    else a.removeAttribute('aria-current');
  });
}

function render() {
  const { name, params } = parseHash();
  const module = ROUTES[name];

  if (current?.name !== name) {
    current?.module.destroy?.();
    el.view.innerHTML = '';
    current = { name, module };
    module.render(el.view, params);
  } else {
    module.sync?.(params);
  }

  setActiveNav(name);
  el.search.style.visibility = name === 'questions' ? '' : 'hidden';
  document.title = `${TITLES[name]} - DSA Tracker`;
  closeSidebar();
}

/* ------------------------------------------------------------ practice timer
 * The 25-minute rule from the study plan: if you are stuck for 25 minutes,
 * read the approach only, then implement it yourself. The timer counts down
 * so that moment is unmissable, then keeps counting up as overtime.
 * Start time is persisted so a refresh mid-question does not lose it.
 */

const TIMER_KEY = 'dsa-tracker-timer';
const TIMER_MS = 25 * 60 * 1000;
let timerStart = null;
let timerTick = null;
let timerFired = false;

function fmtClock(ms) {
  const over = ms < 0;
  const t = Math.abs(Math.round(ms / 1000));
  const m = String(Math.floor(t / 60)).padStart(2, '0');
  const s = String(t % 60).padStart(2, '0');
  return `${over ? '+' : ''}${m}:${s}`;
}

function paintTimer() {
  if (!timerStart) {
    el.timerLabel.textContent = '25:00';
    el.timerBtn.classList.remove('running', 'over');
    el.timerBtn.title = 'Start the 25-minute practice timer (press t)';
    return;
  }
  const left = TIMER_MS - (Date.now() - timerStart);
  el.timerLabel.textContent = fmtClock(left);
  el.timerBtn.classList.add('running');
  el.timerBtn.classList.toggle('over', left < 0);
  el.timerBtn.title = 'Practice timer running - click to stop (press t)';

  if (left < 0 && !timerFired) {
    timerFired = true;
    toast('25 minutes. Read the approach only, close it, then implement it yourself.', 'warn');
  }
}

function startTimer() {
  timerStart = Date.now();
  timerFired = false;
  try { localStorage.setItem(TIMER_KEY, String(timerStart)); } catch { /* storage blocked */ }
  clearInterval(timerTick);
  timerTick = setInterval(paintTimer, 1000);
  paintTimer();
  toast('Timer started - 25 minutes', '');
}

function stopTimer(quiet = false) {
  const elapsed = timerStart ? Date.now() - timerStart : 0;
  timerStart = null;
  timerFired = false;
  clearInterval(timerTick);
  timerTick = null;
  try { localStorage.removeItem(TIMER_KEY); } catch { /* storage blocked */ }
  paintTimer();
  if (!quiet && elapsed > 5000) {
    toast(`Timer stopped after ${Math.round(elapsed / 60000)} min`, '');
  }
}

function toggleTimer() {
  if (timerStart) stopTimer(); else startTimer();
}

function restoreTimer() {
  let saved = null;
  try { saved = localStorage.getItem(TIMER_KEY); } catch { /* storage blocked */ }
  if (!saved) return paintTimer();
  const started = Number(saved);
  // Ignore a stale timer left running from a previous day.
  if (!Number.isFinite(started) || Date.now() - started > 6 * 60 * 60 * 1000) {
    try { localStorage.removeItem(TIMER_KEY); } catch { /* ignore */ }
    return paintTimer();
  }
  timerStart = started;
  timerFired = Date.now() - started > TIMER_MS;
  timerTick = setInterval(paintTimer, 1000);
  paintTimer();
}

/* --------------------------------------------------------- shortcuts modal */

const SHORTCUTS = [
  ['Everywhere', [
    ['/', 'Focus search'],
    ['t', 'Start or stop the practice timer'],
    ['?', 'Show this list'],
    ['Esc', 'Close a panel, or clear focus'],
  ]],
  ['Questions list', [
    ['j / k', 'Move down / up the list'],
    ['s', 'Cycle the status of the highlighted question'],
    ['o', 'Open the highlighted question on LeetCode'],
    ['Enter', 'Open the detail panel'],
  ]],
];

function openHelp() {
  el.helpBody.innerHTML = SHORTCUTS.map(([group, keys]) => `
    <div class="sc-group">
      <h3>${group}</h3>
      <dl>${keys.map(([k, d]) => `<dt><kbd>${k}</kbd></dt><dd>${d}</dd>`).join('')}</dl>
    </div>`).join('');
  el.helpModal.hidden = false;
  el.helpClose.focus();
}

function closeHelp() {
  if (el.helpModal.hidden) return;
  el.helpModal.hidden = true;
  el.helpBtn.focus();
}

/* ---------------------------------------------------------- backup reminder */

function updateBackupBanner() {
  const b = store.backupStatus();
  el.banner.hidden = !b.due;
  if (!b.due) return;
  el.bannerDetail.textContent = b.last
    ? `Your progress lives only in this browser. Last backup was ${b.daysSince} days ago, and you have ${b.solved} questions solved.`
    : `Your progress lives only in this browser and has never been backed up. You have ${b.solved} questions solved.`;
}

/* ------------------------------------------------------------- side chrome */

function updateSideProgress() {
  const s = store.stats();
  const pct = Math.round(s.pct * 100);
  el.sideBar.style.width = `${s.pct * 100}%`;
  el.sidePct.textContent = `${pct}%`;
  el.sideText.textContent = `${s.solved} of ${s.total} solved`;

  // Only actionable work earns a badge; "due soon" would cry wolf every day.
  const due = s.overdue + s.dueToday;
  el.navBadge.textContent = due > 99 ? '99+' : String(due);
  el.navBadge.hidden = due === 0;
  el.navBadge.title = `${due} question${due === 1 ? '' : 's'} due for revision`;
}

function openSidebar() {
  el.sidebar.classList.add('open');
  el.scrim.hidden = false;
  el.menuBtn.setAttribute('aria-expanded', 'true');
}
function closeSidebar() {
  el.sidebar.classList.remove('open');
  el.scrim.hidden = true;
  el.menuBtn.setAttribute('aria-expanded', 'false');
}

/* ------------------------------------------------------------------- boot */

async function boot() {
  try {
    await store.load();
  } catch (err) {
    el.view.innerHTML = `
      <div class="empty">
        <h3>Could not load the question bank</h3>
        <p>${err.message}</p>
        <p style="margin-top:.8rem;font-size:12.5px">
          If you opened this file directly from disk, start a local server instead:<br>
          <code>python -m http.server 8000</code> then visit
          <code>http://localhost:8000</code>
        </p>
      </div>`;
    return;
  }

  applyTheme();
  window.matchMedia('(prefers-color-scheme: dark)')
    .addEventListener('change', () => { if ((store.settings.theme || 'auto') === 'auto') applyTheme(); });

  store.addEventListener('change', () => { updateSideProgress(); updateBackupBanner(); });
  store.addEventListener('error', e => toast(e.detail, 'bad'));
  updateSideProgress();
  updateBackupBanner();
  restoreTimer();

  el.timerBtn.addEventListener('click', toggleTimer);
  el.helpBtn.addEventListener('click', openHelp);
  el.helpClose.addEventListener('click', closeHelp);
  el.helpModal.addEventListener('click', e => { if (e.target === el.helpModal) closeHelp(); });
  el.backupNow.addEventListener('click', () => {
    store.download();
    toast('Backup downloaded - keep it somewhere safe', 'good');
    updateBackupBanner();
  });
  el.backupLater.addEventListener('click', () => {
    store.snoozeBackup(7);
    updateBackupBanner();
    toast('Reminder snoozed for a week', '');
  });

  window.addEventListener('hashchange', () => { if (!suppressHashChange) render(); });
  el.themeBtn.addEventListener('click', cycleTheme);
  el.menuBtn.addEventListener('click', () =>
    el.sidebar.classList.contains('open') ? closeSidebar() : openSidebar());
  el.scrim.addEventListener('click', closeSidebar);

  el.search.addEventListener('input', () => {
    if (current?.name !== 'questions') {
      location.hash = `#/questions?q=${encodeURIComponent(el.search.value)}`;
      return;
    }
    current.module.setSearch?.(el.search.value);
  });

  // Global keyboard shortcuts. Ignored while typing in a field.
  document.addEventListener('keydown', e => {
    const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.target.isContentEditable;
    if (e.key === 'Escape') {
      if (!el.helpModal.hidden) { closeHelp(); return; }
      if (typing) e.target.blur();
      current?.module.onEscape?.();
      closeSidebar();
      return;
    }
    if (typing || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === '/') { e.preventDefault(); el.search.focus(); el.search.select(); return; }
    if (e.key === '?') { e.preventDefault(); openHelp(); return; }
    if (e.key === 't') { e.preventDefault(); toggleTimer(); return; }
    if (!el.helpModal.hidden) return;      // modal swallows view shortcuts
    current?.module.onKey?.(e);
  });

  // Seed the search box from a shared/bookmarked URL.
  const { params } = parseHash();
  if (params.get('q')) el.search.value = params.get('q');

  if (!location.hash) location.replace(`#/${DEFAULT_ROUTE}`);
  render();

  if (store._storageBlocked) {
    toast('Browser storage is blocked - progress will not be saved.', 'bad');
  }
}

boot();
