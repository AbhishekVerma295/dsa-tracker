/**
 * store.js - the single source of truth for user progress.
 *
 * Question data is read-only and comes from data/questions.json.
 * Progress lives in localStorage under one versioned key, and is written
 * sparsely: only fields that differ from the default are persisted, and a
 * record is deleted entirely once it goes back to default. That keeps the
 * payload small enough to export by hand and cheap to serialise on every edit.
 */

const STORAGE_KEY = 'dsa-tracker';
const SCHEMA_VERSION = 1;

/** Spaced-repetition ladder. Index = number of revisions completed. */
export const LADDER = [1, 3, 7, 14];
/** Longer-term reinforcement checkpoints surfaced in the revision view. */
export const LADDER_FULL = [1, 3, 7, 14, 30, 60];

export const STATUSES = [
  { id: 'todo',     label: 'Not Started', cls: 'st-todo' },
  { id: 'progress', label: 'In Progress', cls: 'st-progress' },
  { id: 'solved',   label: 'Solved',      cls: 'st-solved' },
  { id: 'revised',  label: 'Revised',     cls: 'st-revised' },
  { id: 'mastered', label: 'Mastered',    cls: 'st-mastered' },
  { id: 'stuck',    label: 'Stuck',       cls: 'st-stuck' },
  { id: 'skipped',  label: 'Skipped',     cls: 'st-skipped' },
];
export const STATUS_MAP = Object.fromEntries(STATUSES.map(s => [s.id, s]));

/** Statuses that count as "solved" in every statistic. Mirrors the workbook. */
export const SOLVED_STATES = new Set(['solved', 'revised', 'mastered']);

/** One click on the status pill walks this happy path. */
const CYCLE = ['todo', 'solved', 'revised', 'mastered'];

// `lr` is the date of the most recent revision pass. It anchors the spaced
// repetition ladder after the first pass so that revising something late
// reschedules forward from today, instead of from the original solve date.
const DEFAULTS = { s: 'todo', ad: '', sd: '', lr: '', r: [0, 0, 0], tc: '', sc: '', c: 0, ir: 0, m: '', n: '' };

/* ------------------------------------------------------------------ dates */

export function today() {
  const d = new Date();
  return isoDate(d);
}

export function isoDate(d) {
  const p = n => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`;
}

export function addDays(iso, n) {
  const [y, m, d] = iso.split('-').map(Number);
  const dt = new Date(y, m - 1, d);
  dt.setDate(dt.getDate() + n);
  return isoDate(dt);
}

/** Whole days between two ISO dates (b - a). Local-time safe. */
/** Monday of the week containing `iso`. Used to bucket solve velocity. */
export function weekStart(iso) {
  const d = new Date(`${iso}T00:00:00`);
  const mondayOffset = (d.getDay() + 6) % 7;   // Sun=0 -> 6, Mon=1 -> 0
  return addDays(iso, -mondayOffset);
}

export function daysBetween(a, b) {
  const [ay, am, ad] = a.split('-').map(Number);
  const [by, bm, bd] = b.split('-').map(Number);
  return Math.round((Date.UTC(by, bm - 1, bd) - Date.UTC(ay, am - 1, ad)) / 86400000);
}

export function formatDate(iso) {
  if (!iso) return '';
  const [y, m, d] = iso.split('-').map(Number);
  const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  return `${d} ${MONTHS[m - 1]} ${String(y).slice(2)}`;
}

/* ------------------------------------------------------------------ store */

class Store extends EventTarget {
  constructor() {
    super();
    this.questions = [];
    this.meta = null;
    this.byId = new Map();
    this.progress = {};
    this.settings = { theme: 'auto' };
    this.interviews = [];
    this._saveTimer = null;
  }

  async load() {
    const res = await fetch('data/questions.json', { cache: 'no-cache' });
    if (!res.ok) throw new Error(`Could not load question bank (HTTP ${res.status})`);
    const payload = await res.json();

    this.meta = payload;
    this.questions = payload.questions;
    this.byId = new Map(this.questions.map(q => [q.id, q]));

    this._restore();
    return this;
  }

  _restore() {
    let raw = null;
    try {
      raw = localStorage.getItem(STORAGE_KEY);
    } catch {
      this._storageBlocked = true;
      return;
    }
    if (!raw) return;

    try {
      const data = JSON.parse(raw);
      if (data.v !== SCHEMA_VERSION) {
        // No migrations needed yet - v1 is the first public schema.
        console.warn(`Ignoring progress written by schema v${data.v}`);
      }
      this.progress = data.progress || {};
      this.settings = { ...this.settings, ...(data.settings || {}) };
      this.interviews = data.interviews || [];
      this.lastSaved = data.updated || null;
    } catch (err) {
      console.error('Progress data was corrupt and has been ignored', err);
    }
  }

  _persist() {
    if (this._storageBlocked) return;
    clearTimeout(this._saveTimer);
    this._saveTimer = setTimeout(() => {
      const blob = {
        v: SCHEMA_VERSION,
        updated: new Date().toISOString(),
        progress: this.progress,
        settings: this.settings,
        interviews: this.interviews,
      };
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(blob));
        this.lastSaved = blob.updated;
      } catch (err) {
        this.dispatchEvent(new CustomEvent('error', {
          detail: 'Could not save - browser storage is full or blocked.',
        }));
      }
    }, 120);
  }

  _emit() {
    this.dispatchEvent(new CustomEvent('change'));
  }

  /* ---------------------------------------------------------- progress */

  /** Full record for a question, defaults merged in. Never returns null. */
  get(id) {
    return { ...DEFAULTS, ...(this.progress[id] || {}), r: [...(this.progress[id]?.r || DEFAULTS.r)] };
  }

  /** Write a patch, pruning anything that has gone back to its default. */
  set(id, patch) {
    const next = { ...this.get(id), ...patch };

    // Solving without a date is meaningless to the revision engine, so fill it in.
    if (SOLVED_STATES.has(next.s) && !next.sd) next.sd = today();
    if (!SOLVED_STATES.has(next.s)) { next.sd = ''; next.lr = ''; next.r = [0, 0, 0]; }
    if (next.s !== 'todo' && !next.ad) next.ad = next.sd || today();

    const pruned = {};
    for (const [k, v] of Object.entries(next)) {
      if (k === 'r') {
        if (v.some(Boolean)) pruned.r = v.map(x => (x ? 1 : 0));
      } else if (v !== DEFAULTS[k]) {
        pruned[k] = v;
      }
    }

    if (Object.keys(pruned).length === 0) delete this.progress[id];
    else this.progress[id] = pruned;

    this._persist();
    this._emit();
    return this.get(id);
  }

  /** One click advances along the happy path and wraps back to Not Started. */
  cycleStatus(id) {
    const cur = this.get(id).s;
    const i = CYCLE.indexOf(cur);
    const next = i === -1 ? 'solved' : CYCLE[(i + 1) % CYCLE.length];

    const patch = { s: next };
    // Revised/Mastered imply the corresponding revision passes are done.
    if (next === 'revised') { patch.r = [1, 0, 0]; patch.lr = today(); }
    if (next === 'mastered') { patch.r = [1, 1, 1]; patch.lr = today(); }
    if (next === 'solved') { patch.r = [0, 0, 0]; patch.lr = ''; }
    return this.set(id, patch);
  }

  /** Count of completed revision passes (0-3). */
  revCount(id) {
    return this.get(id).r.filter(Boolean).length;
  }

  /**
   * Next scheduled review date, or '' when the question is not yet solved.
   *
   * Before the first revision the ladder runs from the solve date. Afterwards
   * it runs from the last revision, so clearing a backlog actually clears it:
   * revising a 26-day-late question today schedules the next pass 3 days from
   * today, not 3 days from when it was originally solved (still in the past).
   * Records written before `lr` existed fall back to the solve date.
   */
  nextReview(id) {
    const p = this.get(id);
    if (!p.sd || !SOLVED_STATES.has(p.s)) return '';
    const done = p.r.filter(Boolean).length;
    const anchor = (done > 0 && p.lr) ? p.lr : p.sd;
    return addDays(anchor, LADDER[Math.min(done, LADDER.length - 1)]);
  }

  /** '', 'scheduled', 'soon', 'today' or 'overdue'. */
  dueState(id) {
    const due = this.nextReview(id);
    if (!due) return '';
    if (this.revCount(id) >= 3) return 'complete';
    const delta = daysBetween(due, today());
    if (delta > 0) return 'overdue';
    if (delta === 0) return 'today';
    if (delta >= -2) return 'soon';
    return 'scheduled';
  }

  isSolved(id) {
    return SOLVED_STATES.has(this.get(id).s);
  }

  /* ------------------------------------------------------------ stats */

  stats(list = this.questions) {
    const out = {
      total: list.length, solved: 0, ready: 0, stuck: 0, inProgress: 0,
      overdue: 0, dueToday: 0, confSum: 0, confCount: 0,
      difficulty: { Easy: { t: 0, s: 0 }, Medium: { t: 0, s: 0 }, Hard: { t: 0, s: 0 } },
      priority: { P1: { t: 0, s: 0 }, P2: { t: 0, s: 0 }, P3: { t: 0, s: 0 } },
    };
    for (const q of list) {
      const p = this.get(q.id);
      const solved = SOLVED_STATES.has(p.s);
      out.difficulty[q.difficulty].t++;
      out.priority[q.priority].t++;
      if (solved) {
        out.solved++;
        out.difficulty[q.difficulty].s++;
        out.priority[q.priority].s++;
      }
      if (p.ir) out.ready++;
      if (p.s === 'stuck') out.stuck++;
      if (p.s === 'progress') out.inProgress++;
      if (p.c > 0) { out.confSum += p.c; out.confCount++; }
      const d = this.dueState(q.id);
      if (d === 'overdue') out.overdue++;
      if (d === 'today') out.dueToday++;
    }
    out.pct = out.total ? out.solved / out.total : 0;
    out.avgConfidence = out.confCount ? out.confSum / out.confCount : 0;
    return out;
  }

  /* --------------------------------------------- derived views (dashboard) */

  /**
   * Mastery blends coverage with self-rated understanding, same weighting as
   * the Excel workbook: 60% completion + 40% average confidence. Solving
   * everything at confidence 1 should not read as mastered.
   */
  _mastery(solved, total, confSum, confCount) {
    const completion = total ? solved / total : 0;
    const conf = confCount ? confSum / confCount : 0;
    return 0.6 * completion + 0.4 * (conf / 5);
  }

  _verdict(row) {
    if (!row.total) return 'none';
    if (!row.solved) return 'not-started';
    if (row.mastery >= 0.8) return 'strong';
    if (row.mastery >= 0.5) return 'developing';
    return 'weak';
  }

  /** Per-group rollup. `key` picks the grouping field off each question. */
  _groupStats(key) {
    const groups = new Map();
    for (const q of this.questions) {
      const name = key(q);
      let g = groups.get(name);
      if (!g) {
        g = { name, topic: q.topic, total: 0, solved: 0, ready: 0,
              confSum: 0, confCount: 0, easy: 0, medium: 0, hard: 0 };
        groups.set(name, g);
      }
      const p = this.get(q.id);
      g.total++;
      g[q.difficulty.toLowerCase()]++;
      if (SOLVED_STATES.has(p.s)) g.solved++;
      if (p.ir) g.ready++;
      if (p.c > 0) { g.confSum += p.c; g.confCount++; }
    }
    return [...groups.values()].map(g => {
      g.pct = g.total ? g.solved / g.total : 0;
      g.avgConf = g.confCount ? g.confSum / g.confCount : 0;
      g.mastery = this._mastery(g.solved, g.total, g.confSum, g.confCount);
      g.verdict = this._verdict(g);
      return g;
    });
  }

  topicStats() {
    return this._groupStats(q => q.topic);
  }

  patternStats() {
    return this._groupStats(q => q.pattern);
  }

  /** Everything due for revision, most overdue first. */
  revisionQueue() {
    const out = [];
    for (const q of this.questions) {
      const state = this.dueState(q.id);
      if (state !== 'overdue' && state !== 'today' && state !== 'soon') continue;
      const due = this.nextReview(q.id);
      out.push({ q, due, state, daysLate: daysBetween(due, today()) });
    }
    return out.sort((a, b) => b.daysLate - a.daysLate);
  }

  /**
   * What to solve next: unsolved questions in priority order, then curriculum
   * order. Skips anything explicitly skipped, and premium unless asked for.
   */
  nextUp(n = 5, { includePremium = true } = {}) {
    const rank = { P1: 0, P2: 1, P3: 2 };
    return this.questions
      .filter(q => {
        const s = this.get(q.id).s;
        if (SOLVED_STATES.has(s) || s === 'skipped') return false;
        return includePremium || !q.premium;
      })
      .sort((a, b) => (rank[a.priority] - rank[b.priority]) || (a.id - b.id))
      .slice(0, n);
  }

  /** Consecutive days up to today with at least one question solved. */
  streak() {
    const days = new Set();
    for (const rec of Object.values(this.progress)) {
      if (rec.sd) days.add(rec.sd);
    }
    if (!days.size) return 0;
    let cursor = today();
    // Not solving *today* yet should not break yesterday's streak.
    if (!days.has(cursor)) {
      cursor = addDays(cursor, -1);
      if (!days.has(cursor)) return 0;
    }
    let count = 0;
    while (days.has(cursor)) { count++; cursor = addDays(cursor, -1); }
    return count;
  }

  /** Tick the next outstanding revision pass. Returns false if none left. */
  markRevised(id) {
    const p = this.get(id);
    if (!SOLVED_STATES.has(p.s)) return false;
    const i = p.r.findIndex(x => !x);
    if (i === -1) return false;
    const r = [...p.r];
    r[i] = 1;
    const done = r.filter(Boolean).length;
    this.set(id, { r, lr: today(), s: done >= 3 ? 'mastered' : 'revised' });
    return true;
  }

  /**
   * Questions solved per week, derived from the solve dates you already
   * record - so unlike the spreadsheet there is no velocity log to fill in.
   */
  weeklyVelocity(weeks = 12) {
    const counts = new Map();
    for (const rec of Object.values(this.progress)) {
      if (!rec.sd) continue;
      const w = weekStart(rec.sd);
      counts.set(w, (counts.get(w) || 0) + 1);
    }
    const out = [];
    let cursor = weekStart(today());
    for (let i = 0; i < weeks; i++) {
      out.unshift({ week: cursor, count: counts.get(cursor) || 0 });
      cursor = addDays(cursor, -7);
    }
    return out;
  }

  /** Progress against each curated sheet, plus the premium subset. */
  sheetCoverage() {
    const defs = [
      ['blind75', 'Blind 75', 'exact'],
      ['neetcode150', 'NeetCode 150', 'exact'],
      ['grind169', 'Grind 169', 'indicative'],
      ['striver', 'Striver', 'indicative'],
    ];
    const rows = defs.map(([key, label, accuracy]) => {
      const list = this.questions.filter(q => q.sheets?.includes(key));
      const solved = list.filter(q => this.isSolved(q.id)).length;
      return { key, label, accuracy, total: list.length, solved,
               pct: list.length ? solved / list.length : 0 };
    });
    const prem = this.questions.filter(q => q.premium);
    rows.push({ key: 'premium', label: 'Premium only', accuracy: '',
                total: prem.length, solved: prem.filter(q => this.isSolved(q.id)).length,
                pct: prem.length ? prem.filter(q => this.isSolved(q.id)).length / prem.length : 0 });
    return rows;
  }

  /** Difficulty x status counts for the analytics matrix. */
  difficultyStatusMatrix() {
    const diffs = ['Easy', 'Medium', 'Hard'];
    const grid = Object.fromEntries(diffs.map(d => [d, Object.fromEntries(STATUSES.map(s => [s.id, 0]))]));
    for (const q of this.questions) grid[q.difficulty][this.get(q.id).s]++;
    return grid;
  }

  /* ------------------------------------------------------------ interviews */

  _newId() {
    return (crypto.randomUUID?.() ?? `iv-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`);
  }

  addInterview(rec) {
    const row = { id: this._newId(), created: today(), ...rec };
    this.interviews.unshift(row);
    this._persist();
    this._emit();
    return row;
  }

  updateInterview(id, patch) {
    const i = this.interviews.findIndex(r => r.id === id);
    if (i === -1) return null;
    this.interviews[i] = { ...this.interviews[i], ...patch };
    this._persist();
    this._emit();
    return this.interviews[i];
  }

  deleteInterview(id) {
    const before = this.interviews.length;
    this.interviews = this.interviews.filter(r => r.id !== id);
    if (this.interviews.length === before) return false;
    this._persist();
    this._emit();
    return true;
  }

  interviewStats() {
    const rounds = this.interviews.length;
    const by = k => this.interviews.filter(r => r.outcome === k).length;
    const decided = this.interviews.filter(r => r.outcome && r.outcome !== 'Pending').length;
    return {
      rounds,
      companies: new Set(this.interviews.map(r => (r.company || '').trim().toLowerCase()).filter(Boolean)).size,
      cleared: by('Cleared'), offers: by('Offer'), rejected: by('Rejected'), pending: by('Pending'),
      clearRate: decided ? by('Cleared') / decided : 0,
    };
  }

  /* ------------------------------------------------- export / import */

  exportBlob() {
    return {
      app: 'dsa-tracker',
      v: SCHEMA_VERSION,
      exported: new Date().toISOString(),
      questionCount: this.questions.length,
      progress: this.progress,
      settings: this.settings,
      interviews: this.interviews,
    };
  }

  download() {
    const blob = new Blob([JSON.stringify(this.exportBlob(), null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `dsa-tracker-backup-${today()}.json`;
    a.click();
    URL.revokeObjectURL(url);
    this.setSetting('lastExport', today());
  }

  /**
   * Progress lives only in this browser, so a cleared cache loses it. Nag for
   * a backup once there is something worth losing, and stay quiet otherwise.
   */
  backupStatus({ afterDays = 14, minSolved = 15 } = {}) {
    const solved = this.questions.filter(q => this.isSolved(q.id)).length;
    const last = this.settings.lastExport || '';
    const snoozed = this.settings.backupSnoozeUntil || '';
    const daysSince = last ? daysBetween(last, today()) : Infinity;
    const due = solved >= minSolved
      && daysSince >= afterDays
      && !(snoozed && daysBetween(snoozed, today()) < 0);
    return { due, solved, last, daysSince: last ? daysSince : null };
  }

  snoozeBackup(days = 7) {
    this.setSetting('backupSnoozeUntil', addDays(today(), days));
  }

  /** Replace or merge imported progress. Throws with a readable message. */
  import(text, { merge = false } = {}) {
    let data;
    try {
      data = JSON.parse(text);
    } catch {
      throw new Error('That file is not valid JSON.');
    }
    if (!data || typeof data !== 'object' || !data.progress) {
      throw new Error('That does not look like a DSA Tracker backup.');
    }

    const known = new Set(this.questions.map(q => q.id));
    const incoming = {};
    let skipped = 0;
    for (const [k, v] of Object.entries(data.progress)) {
      const id = Number(k);
      if (!known.has(id)) { skipped++; continue; }
      incoming[id] = v;
    }

    this.progress = merge ? { ...this.progress, ...incoming } : incoming;
    if (data.settings) this.settings = { ...this.settings, ...data.settings };
    if (Array.isArray(data.interviews)) {
      this.interviews = merge ? [...this.interviews, ...data.interviews] : data.interviews;
    }

    this._persist();
    this._emit();
    return { imported: Object.keys(incoming).length, skipped };
  }

  reset() {
    this.progress = {};
    this.interviews = [];
    this._persist();
    this._emit();
  }

  /**
   * Settings notify like any other mutation. Without this, exporting from the
   * Settings page would update `lastExport` but leave the backup reminder on
   * screen until something else happened to redraw it.
   */
  setSetting(key, value) {
    this.settings[key] = value;
    this._persist();
    this._emit();
  }

  /** Bulk-mark the first N questions of a priority track as solved. */
  seed(count, { priority = 'P1' } = {}) {
    const pool = this.questions.filter(q => q.priority === priority).slice(0, count);
    const stamp = today();
    for (const q of pool) {
      if (!this.progress[q.id]) this.progress[q.id] = { s: 'solved', sd: stamp, ad: stamp, c: 3 };
    }
    this._persist();
    this._emit();
    return pool.length;
  }
}

export const store = new Store();
