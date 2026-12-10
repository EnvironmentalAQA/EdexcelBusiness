"""Download every public Pearson Edexcel A level Business (9BS0) question paper, mark scheme and examiners' report into
official-papers/ (June 2017 to June 2025, October 2020 and October 2021; June 2026 is behind Pearson's secure login).

Papers (100 marks, 2 hours each): 01 Marketing, people and global businesses; 02 Business activities, decisions and strategy;
03 Investigating business in a competitive environment (based on a pre-released context, linked from the site, not copied).  Clean names: EDX-9BS0-{01|02|03}-{QP|MS|ER}-{SERIES}.pdf
File paths come from the Exam materials list on Pearson's course-materials page (an Angular app, so they are listed here).
Usage: python tools/fetch_edexcel.py
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "official-papers")
BASE = "https://qualifications.pearson.com/content/dam/pdf/A-Level/Business/2015/Exam-materials/"
SPEC = ""
UA = {"User-Agent": "Mozilla/5.0"}
FILES = """
9bs0-03-que-20250610 9bs0-02-que-20250521 9bs0-01-que-20250515 9bs0-03-rms-20250814 9bs0-02-rms-20250814 9bs0-01-rms-20250814 9bs0-03-pef-20250814 9bs0-02-pef-20250814 9bs0-01-pef-20250814
9bs0-03-que-20240607 9bs0-02-que-20240522 9bs0-01-que-20240515 9bs0-03-rms-20240815 9bs0-02-rms-20240815 9bs0-01-rms-20240815 9bs0-03-pef-20240815 9bs0-02-pef-20240815 9bs0-01-pef-20240815
9bs0-03-rms-20230817 9bs0-02-rms-20230817 9bs0-01-rms-20230817 9bs0-03-pef-20230817 9bs0-02-pef-20230817 9bs0-01-pef-20230817 9bs0-03-que-20230615 9bs0-02-que-20230608 9bs0-01-que-20230524
9bs0-03-que-20220617 9bs0-02-que-20220610 9bs0-01-que-20220526 9bs0-03-rms-20220818 9bs0-02-rms-20220818 9bs0-01-rms-20220818 9bs0-03-pef-20220818 9bs0-02-pef-20220818 9bs0-01-pef-20220818
9BS0_03_que_20211019 9BS0_02_que_20211014 9BS0_01_que_20211008 9BS0_03_rms_20211216 9BS0_02_rms_20211216 9BS0_01_rms_20211216 9BS0_03_pef_20211216 9BS0_02_pef_20211216 9BS0_01_pef_20211216
9BS0_03_que_20201020 9BS0_02_que_20201015 9BS0_01_que_20201009 9BS0_01_msc_20201217 9BS0_03_pef_20201217 9BS0_02_pef_20201217 9BS0_01_pef_20201217 9bs0-02-msc-20201217 9bs0-03-msc-20201217
9BS0_03_que_20190608 9BS0_02_que_20190604 9BS0_01_que_20190525 9BS0_02_rms_20190815 9BS0_03_pef_20190815 9BS0_01_pef_20190815 9BS0_03_rms_20190815 9bs0-02-pef-20190815 9bs0-01-rms-20190815
9BS0_03_que_20180619 9BS0_02_que_20180612 9BS0_01_que_20180608 9BS0_03_rms_20180815 9BS0_01_rms_20180815 9BS0_03_pef_20180815 9BS0_02_pef_20180815 9BS0_01_pef_20180815 9bs0-02-rms-20180815
9BS0_03_que_20170623 9BS0_02_que_20170620 9BS0_01_que_20170613 9BS0_03_rms_20170816 9BS0_02_pef_20170816 9BS0_01_pef_20170816 9BS0_03_pef_20170816 9bs0-02-rms-20170816 9bs0-01-msc-20170816-v-2
""".split()
SERIES = {"20250": "JUN25", "20240": "JUN24", "20230": "JUN23", "20220": "JUN22", "2021": "OCT21", "2020": "OCT20", "2019": "JUN19", "2018": "JUN18", "2017": "JUN17"}


def clean_name(f):
    m = re.match(r"9bs0[-_](0[123])[-_](que|rms|msc|pef)[-_](\d+)", f, re.I)
    if not m:
        return None
    paper, kind, d = m.group(1), m.group(2).lower(), m.group(3)
    kind = {"que": "QP", "rms": "MS", "msc": "MS", "pef": "ER"}[kind]
    year = d[:4]
    series = ("OCT" if year in ("2020", "2021") else "JUN") + year[2:]
    return f"EDX-9BS0-{paper}-{kind}-{series}.pdf"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = [{"name": clean_name(f), "url": BASE + f + ".pdf"} for f in FILES if clean_name(f)]
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["name"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["name"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:30s} {len(data) // 1024:6d} KB")
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
