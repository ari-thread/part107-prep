(function (root) {
  "use strict";
  const SECTIONS = {
    core: { name: "Core", desc: "Environmental rules, recovery basics, and safety" },
    type1: { name: "Type I", desc: "Small appliances" },
    type2: { name: "Type II", desc: "High-pressure systems and A2L split systems" },
    type3: { name: "Type III", desc: "Low-pressure chillers" }
  };
  const DAY = 24 * 60 * 60 * 1000;

  function shuffle(arr, rng = Math.random) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(rng() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function freeIds(questions) {
    const ids = new Set();
    for (const sec of Object.keys(SECTIONS)) {
      const list = questions.filter(q => q.section === sec);
      const chosen = [];
      // Spread free questions across the section, guaranteeing A2L coverage.
      const a2l = list.filter(q => q.isA2L && !q.supplemental);
      const aim = list.filter(q => q.supplemental);
      if (a2l[0]) chosen.push(a2l[0]);
      if (a2l[1]) chosen.push(a2l[1]);
      if (aim[0]) chosen.push(aim[0]);
      const rest = list.filter(q => !chosen.includes(q));
      const need = 10 - chosen.length;
      for (let i = 0; i < need && rest.length; i++) {
        const idx = Math.min(rest.length - 1, Math.floor(i * rest.length / need));
        // Pick the first remaining item at or after idx.
        let picked = null;
        for (let j = idx; j < rest.length; j++) {
          if (!chosen.includes(rest[j])) { picked = rest[j]; break; }
        }
        if (!picked) picked = rest.find(q => !chosen.includes(q));
        if (picked) chosen.push(picked);
      }
      chosen.forEach(q => ids.add(q.id));
    }
    return ids;
  }

  function initialState() {
    return { version: 1, progress: {}, review: {}, history: [], drills: {}, license: null, session: null };
  }

  function record(state, q, correct, mode, now = Date.now()) {
    const p = state.progress[q.id] || { seen: 0, correct: 0, last: false, at: 0 };
    p.seen += 1;
    if (correct) p.correct += 1;
    p.last = !!correct;
    p.at = now;
    state.progress[q.id] = p;

    if (!correct) {
      const old = state.review[q.id];
      state.review[q.id] = { stage: 0, due: now, misses: old ? old.misses + 1 : 1, added: old ? old.added : now };
    } else if (state.review[q.id] && mode === "review") {
      const r = state.review[q.id];
      r.stage += 1;
      if (r.stage >= 2) delete state.review[q.id];
      else r.due = now + DAY;
    }
  }

  function readiness(state, list) {
    let seen = 0, correct = 0;
    for (const q of list) {
      const p = state.progress[q.id];
      if (p) { seen++; if (p.last) correct++; }
    }
    return {
      total: list.length,
      seen,
      correct,
      accuracy: seen ? Math.round(correct / seen * 100) : 0,
      // Readiness combines accuracy with coverage. Full coverage credit at 25 questions
      // (or all questions in a smaller focus set).
      score: list.length ? Math.round(correct / Math.min(list.length, 25) * 100 > 100 ? 100 : correct / Math.min(list.length, 25) * 100) : 0
    };
  }

  function makeItems(list, rng = Math.random) {
    return list.map(q => ({ id: q.id, order: shuffle([0, 1, 2, 3], rng) }));
  }

  function diagnostic(questions, free, rng = Math.random) {
    const out = [];
    for (const sec of Object.keys(SECTIONS)) {
      const pool = shuffle(questions.filter(q => q.section === sec && free.has(q.id)), rng);
      const focus = pool.find(q => q.isA2L);
      const picked = focus ? [focus, ...pool.filter(q => q !== focus).slice(0, 4)] : pool.slice(0, 5);
      out.push(...shuffle(picked, rng));
    }
    return out;
  }

  function examQuestions(questions, section, state, rng = Math.random) {
    const secs = section === "universal" ? Object.keys(SECTIONS) : [section];
    const out = [];
    for (const sec of secs) {
      const pool = questions.filter(q => q.section === sec && !q.supplemental);
      // Prefer less recently seen questions, with randomness among ties.
      const ranked = shuffle(pool, rng).sort((a, b) => {
        const pa = state && state.progress[a.id] ? state.progress[a.id].at : 0;
        const pb = state && state.progress[b.id] ? state.progress[b.id].at : 0;
        return pa - pb;
      });
      out.push(...shuffle(ranked.slice(0, 25), rng));
    }
    return out;
  }

  function score(session, byId) {
    const sections = {};
    let correct = 0, answered = 0;
    session.items.forEach((item, i) => {
      const q = byId[item.id];
      if (!q) return;
      if (!sections[q.section]) sections[q.section] = { total: 0, correct: 0 };
      sections[q.section].total++;
      const ans = session.answers[i];
      if (ans !== undefined && ans !== null) {
        answered++;
        if (ans === q.answerIndex) { correct++; sections[q.section].correct++; }
      }
    });
    for (const s of Object.values(sections)) {
      s.percent = s.total ? s.correct / s.total * 100 : 0;
      s.federal = s.correct / s.total >= 0.70;
      s.esco = s.correct / s.total >= 0.72;
      s.required = Math.ceil(s.total * 0.70 - 1e-9);
    }
    const vals = Object.values(sections);
    return {
      total: session.items.length, correct, answered,
      percent: session.items.length ? Math.round(correct / session.items.length * 100) : 0,
      sections,
      federal: vals.length > 0 && vals.every(s => s.federal),
      esco: vals.length > 0 && vals.every(s => s.esco)
    };
  }

  const api = { SECTIONS, DAY, shuffle, freeIds, initialState, record, readiness, makeItems, diagnostic, examQuestions, score };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.EPA_CORE = api;
})(typeof window !== "undefined" ? window : globalThis);
