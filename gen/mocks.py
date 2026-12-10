"""Assemble mock papers to the 9BS0 structure (100 marks, 2 hours), the way Pearson prints them:
  Papers 1 and 2: SECTION A Question 1 and SECTION B Question 2, each a set of extracts and parts (a) 4, (b) 4, (c) 10, (d) 12, (e) 20.
                  Sets use the practice cases written for the paper first; when they run out, a section is made of five short-context
                  questions with the same marks (4, 4, 10, 12, 20) from the paper's themes.
  Paper 3:        SECTION A Question 1 and SECTION B Question 2, each a practice context with (a) 8, (b) 10, (c) 12, (d) 20;
                  after the first sets, contexts come back in pairings not used before.
Least-used first; reproducible (seeded)."""
import random
from collections import Counter, defaultdict
from dataclasses import replace
from bank.topics import BY_SLUG, PAPERS
from gen.model import Q


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    if q.kind in ("dr", "essay") and q.paper:
        return q.paper == paper or (paper == 3 and q.kind == "essay")
    return sec(q) in PAPERS[paper]["sections"]


def take(pool, k, rng, used, distinct=True):
    cands = pool[:]
    rng.shuffle(cands)
    cands.sort(key=lambda q: used[q.id] + rng.random() * 0.6)
    out, seen = [], set()
    for q in cands:
        if distinct and q.topic in seen and len({c.topic for c in cands}) >= k:
            continue
        out.append(q)
        seen.add(q.topic)
        if len(out) == k:
            break
    return out if len(out) == k else None


def cases_of(questions, paper, cases):
    by = defaultdict(list)
    for q in questions:
        if q.kind == "dr" and q.case and cases[q.case].paper == paper:
            by[q.case].append(q)
    return {c: sorted(qs, key=lambda q: q.id) for c, qs in by.items() if sum(q.marks for q in qs) == 50}


def combine(qid, parts, title, case=None):
    main = Counter(q.topic for q in parts).most_common(1)[0][0]
    out = Q(qid, main, [replace(p) for q in parts for p in q.parts], also=sorted({q.topic for q in parts} - {main}), title=title,
            kind="dr" if case else parts[0].kind, intro=parts[0].intro if len(parts) == 1 else "", figs=list(parts[0].figs) if len(parts) == 1 else [])
    if case:
        out.case_obj = case
    return out


def short_set(questions, paper, rng, used):
    """Five stand-alone questions worth 4, 4, 10, 12 and 20 marks from the paper's themes, different topics."""
    pool = [q for q in questions if q.kind == "ext" and sec(q) in PAPERS[paper]["sections"]]
    out, seen = [], set()
    for mk in (4, 4, 10, 12, 20):
        cands = [q for q in pool if q.marks == mk and q.topic not in seen and q not in out]
        if not cands:
            return None
        rng.shuffle(cands)
        cands.sort(key=lambda q: used[q.id])
        out.append(cands[0])
        seen.add(cands[0].topic)
    return out


def assemble(paper, n, questions, used, cases, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    qs, sections, ok = [], [], True
    cs = cases_of(questions, paper, cases)
    pair = None
    if paper == 3 and len(cs) >= 2:
        # Paper 3: two contexts per set; once each has been used, sets pair them in combinations not used before
        order = sorted(cs, key=lambda c: (used["case:" + c], c))
        for i_, a_ in enumerate(order):
            for b_ in order[i_ + 1:]:
                if not used["pair:" + "+".join(sorted((a_, b_)))]:
                    pair = [a_, b_]
                    break
            if pair:
                break
        if pair:
            used["pair:" + "+".join(sorted(pair))] += 1
    for k, S in enumerate("AB", 1):
        fresh = sorted((c for c in cs if not used["case:" + c]), key=lambda c: (c, rng.random()))
        if pair:
            fresh = [pair[k - 1]]
        if fresh:
            c = fresh[0]
            used["case:" + c] += 1
            sections.append((f"SECTION {S} – read the extracts, then answer ALL parts of Question {k}", len(qs)))
            qs.append(combine(f"P{paper}-{n:02d}-Q{k}", cs[c], cases[c].title, cases[c]))
        elif paper in (1, 2):
            pick = short_set(questions, paper, rng, used)
            if not pick:
                ok = False
                continue
            sections.append((f"SECTION {S} – answer ALL questions; each has its own short context", len(qs)))
            for j, q in enumerate(pick):
                used[q.id] += 1
                qs.append(combine(f"P{paper}-{n:02d}-Q{k}{'abcde'[j]}", [q], q.title or BY_SLUG[q.topic]["name"]))
        else:
            ok = False
    printed = sum(q.marks for q in qs)
    ok = ok and printed == 100
    d = round(sum(q.d * q.marks for q in qs) / (printed or 1))
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [], "marks": 100 if ok else 0, "printed": printed,
            "sections": sections, "option": None, "d": max(1, min(5, d)), "topics": topics, "ok": ok}
