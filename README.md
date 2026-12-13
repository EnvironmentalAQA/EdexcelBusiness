# Edexcel A level Business (9BS0) revision site

Static site: topics from the 9BS0 specification with notes, practice questions (original cases and stand-alone questions with
Pearson-style mark schemes, difficulty 1–5), quick checks, every real Pearson 9BS0 question (June 2017 – June 2025) by topic,
old-spec questions (6BS01–6BS03, June 2016–17), mock papers, a paper builder with PDF export, search and quick-fire.
Progress is kept in localStorage under the `edxbus:` prefix.

## Build
    python tools/fetch_edexcel.py              # real papers -> official-papers/
    python tools/past.py --crops --pdfdata     # split them into questions -> data/past.json, crops
    python tools/fetch_legacy.py               # old-spec papers (bank/legacy_spec.py)
    python tools/legacy.py --crops --pdfdata
    python build.py                            # -> site/   (--no-pdf skips the PDFs)

Never edit `site/` by hand. Preview: `python -m http.server 8812 --directory site`.
The Paper 3 pre-released contexts are linked on Pearson's site, not copied.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
