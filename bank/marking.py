"""Helpers that write 9BS0 questions with Pearson-style mark schemes.

Pearson Business marks 4-mark answers by points (calculate: Knowledge 1, Application 3; explain: Knowledge 1, Application 2,
Analysis 1) and longer answers on one levels grid, with the assessment-objective split printed at the top:
  8 marks  (Paper 3)  Knowledge 2, Application 2, Analysis 2, Evaluation 2   levels 1-2 / 3-5 / 6-8
  10 marks            Knowledge 2, Application 2, Analysis 3, Evaluation 3   levels 1-2 / 3-4 / 5-6 / 7-10
  12 marks            Knowledge 2, Application 2, Analysis 4, Evaluation 4   levels 1-2 / 3-4 / 5-8 / 9-12
  20 marks            Knowledge 4, Application 4, Analysis 6, Evaluation 6   levels 1-4 / 5-8 / 9-14 / 15-20
Indicative content lines: AO1 knowledge, AO2 application, AO3 analysis, AO4 evaluation."""
from gen.model import Q, P

LEVELS = {8: [(1, 2), (3, 5), (6, 8)], 10: [(1, 2), (3, 4), (5, 6), (7, 10)], 12: [(1, 2), (3, 4), (5, 8), (9, 12)], 20: [(1, 4), (5, 8), (9, 14), (15, 20)]}
SPLIT = {8: "Knowledge 2, Application 2, Analysis 2, Evaluation 2", 10: "Knowledge 2, Application 2, Analysis 3, Evaluation 3",
         12: "Knowledge 2, Application 2, Analysis 4, Evaluation 4", 20: "Knowledge 4, Application 4, Analysis 6, Evaluation 6"}
DESC4 = ["Isolated elements of knowledge and understanding – recall based. Weak or no relevant application to business examples. Generic assertions may be presented.",
         "Elements of knowledge and understanding, applied to the business example. Chains of reasoning are presented, but may be assertions or incomplete. "
         "A generic or superficial assessment is presented.",
         "Accurate and thorough knowledge and understanding. Analytical perspectives with developed chains of reasoning, showing causes and/or effects. An attempt "
         "at an assessment using quantitative and/or qualitative information, supported throughout by use of the business context.",
         "Accurate and thorough knowledge and understanding, supported throughout by relevant and effective use of the business context. A coherent and logical "
         "chain of reasoning, showing causes and effects. Assessment is balanced and well considered, giving a supported judgement (for 20 marks: a full "
         "awareness of the competing arguments, leading to a clear recommendation)."]
DESC3 = [DESC4[0], DESC4[1], DESC4[3]]


def grid(marks):
    lv = LEVELS[marks]
    desc = DESC4 if len(lv) == 4 else DESC3
    out = [f"Level {i + 1} ({lo}–{hi}): {desc[i]}" for i, (lo, hi) in reversed(list(enumerate(lv)))]
    out.append("Note: 0 marks – no rewardable material.")
    return out


def ext(marks, content, text, d=3, figs=None, lines=None, msfigs=None, after=""):
    """An extended part (8, 10, 12 or 20 marks) on the Pearson levels grid."""
    return P(text, marks, [SPLIT[marks] + "."] + list(content) + grid(marks), d=d, figs=figs or [], lines=lines or min(22, marks + 6),
             msfigs=msfigs or [], after=after)


def short(text, content, d=2, figs=None, msfigs=None, unit=None, answer=""):
    """A 4-mark calculate / explain part, point-marked."""
    return P(text, 4, list(content), d=d, figs=figs or [], msfigs=msfigs or [], unit=unit, answer=answer, lines=8)


def DR(id, topic, case, text, marks, content, d=3, figs=None, msfigs=None, also=None, answer=""):
    """One part of a case (Papers 1/2: (a) 4, (b) 4, (c) 10, (d) 12, (e) 20; Paper 3: (a) 8, (b) 10, (c) 12, (d) 20)."""
    p = short(text, content, d=d, figs=figs, msfigs=msfigs, answer=answer) if marks == 4 else ext(marks, content, text, d=d, figs=figs, msfigs=msfigs)
    return Q(id, topic, [p], case=case, kind="dr", also=also or [])


def X(id, topic, marks, text, content, d=3, intro="", figs=None, msfigs=None, title="", also=None, answer=""):
    """A stand-alone question with a short context of its own (4, 8, 10, 12 or 20 marks)."""
    p = short(text, content, d=d, msfigs=msfigs, answer=answer) if marks == 4 else ext(marks, content, text, d=d, msfigs=msfigs)
    return Q(id, topic, [p], intro=intro, figs=figs or [], kind="ext", title=title, also=also or [])


CALC = "Knowledge 1, Application 3."
EXPL = "Knowledge 1, Application 2, Analysis 1."
