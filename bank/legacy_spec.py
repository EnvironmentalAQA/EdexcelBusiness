"""Old-specification papers that still test the current 9BS0 content.

The legacy Edexcel GCE Business Studies (examined to 2017) had four units: 6BS01 Developing new business ideas, 6BS02 Managing the
business, 6BS03 International business and 6BS04 Making business decisions.  Pearson still hosts the question papers and mark schemes
(qualifications.pearson.com, Business Studies 2013 exam materials).  Only series with both a question paper and a mark scheme are used:
June 2016 and June 2017, units 6BS01-6BS03.  6BS04 is left out: it was set on a pre-released research
topic with a choice of Section B questions, and none of its series has both papers in a form that splits cleanly.  Each question is matched to the current 9BS0 topics and kept only if most of
its marks fit them.
"""
BOARD = "Edexcel"
SPEC = "9BS0"
OLD_SPEC = "Edexcel GCE Business Studies (to 2017)"
LAYOUT = "edexcel"
HEADINGS = r"^(SECTION B\b|Evidence A$)"         # the evidence / case study printed before a section's questions
SHARED = HEADINGS           # is shown with each question of that section
_B = "https://qualifications.pearson.com/content/dam/pdf/A-Level/Business-Studies/2013/Exam-materials/"
SOURCES = [
    ("url", _B + "6BS01_01_que_20160519.pdf", "6BS01", "QP", "JUN16"), ("url", _B + "6BS01_01_rms_20160817.pdf", "6BS01", "MS", "JUN16"),
    ("url", _B + "6BS02_01_que_20160524.pdf", "6BS02", "QP", "JUN16"), ("url", _B + "6BS02_01_rms_20160817.pdf", "6BS02", "MS", "JUN16"),
    ("url", _B + "6BS03_01_que_20160614.pdf", "6BS03", "QP", "JUN16"), ("url", _B + "6BS03_01_rms_20160817.pdf", "6BS03", "MS", "JUN16"),
    ("url", _B + "6BS01_01_que_20170519.pdf", "6BS01", "QP", "JUN17"), ("url", _B + "6BS01_01_rms_20170816.pdf", "6BS01", "MS", "JUN17"),
    ("url", _B + "6BS02_01_que_20170527.pdf", "6BS02", "QP", "JUN17"), ("url", _B + "6BS02_01_rms_20170816.pdf", "6BS02", "MS", "JUN17"),
    ("url", _B + "6BS03_01_que_20170613.pdf", "6BS03", "QP", "JUN17"), ("url", _B + "6BS03_01_rms_20170816.pdf", "6BS03", "MS", "JUN17"),
]
UNITS = {
    "6BS01": "Unit 1 · Developing new business ideas",
    "6BS02": "Unit 2 · Managing the business",
    "6BS03": "Unit 3 · International business",
    "6BS04": "Unit 4A · Making business decisions",
}
OFFSPEC = []
UNIT_TOPICS = {
    "6BS01": ["market-research", "the-market", "marketing-mix", "marketing-strategy", "entrepreneurs", "raising-finance", "financial-planning", "external-influences"],
    "6BS02": ["managing-finance", "financial-planning", "resource-management", "marketing-mix", "marketing-strategy", "staffing-organisation", "motivation-leadership", "external-influences"],
    "6BS03": ["globalisation", "protectionism-blocs", "global-expansion", "global-marketing", "multinationals", "external-influences"],
    "6BS04": ["objectives-strategy", "business-growth", "decision-techniques", "influences-decisions", "competitiveness", "managing-change"],
}
EXPECT_TOTAL = {"6BS01": 70, "6BS02": 70, "6BS03": 80}
