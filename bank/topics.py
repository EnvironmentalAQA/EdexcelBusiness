"""Pearson Edexcel A level Business (9BS0) topic tree, from the specification (Themes 1-4).

Papers (100 marks, 2 hours each):
  9BS0/01 Marketing, people and global businesses (Themes 1 and 4): Sections A and B, each a set of extracts and five questions
          (a) 4, (b) 4, (c) 10, (d) 12, (e) 20
  9BS0/02 Business activities, decisions and strategy (Themes 2 and 3): same structure
  9BS0/03 Investigating business in a competitive environment (all themes, a context pre-released each November): Sections A and B,
          each (a) 8, (b) 10, (c) 12, (d) 20
`kw` (regex, weight) pairs sort the real Pearson questions into topics within each paper.
"""

SECTIONS = [
    {"n": 1, "name": "Theme 1: Marketing and people", "short": "Theme 1", "papers": (1, 3), "letter": "1", "group": "Theme 1"},
    {"n": 2, "name": "Theme 2: Managing business activities", "short": "Theme 2", "papers": (2, 3), "letter": "2", "group": "Theme 2"},
    {"n": 3, "name": "Theme 3: Business decisions and strategy", "short": "Theme 3", "papers": (2, 3), "letter": "3", "group": "Theme 3"},
    {"n": 4, "name": "Theme 4: Global business", "short": "Theme 4", "papers": (1, 3), "letter": "4", "group": "Theme 4"},
]
MODULES = SECTIONS
OPTIONS = {}
OPTION_NAME = {}
OPTION_GROUP = {}
HEADING = {}

PAPERS = {
    1: {"code": "9BS0/01", "name": "Paper 1", "long": "Marketing, people and global businesses", "marks": 100, "time": "2 hours", "minutes": 120,
        "sections": (1, 4), "layout": "Sections A and B: extracts, then (a) 4, (b) 4, (c) 10, (d) 12, (e) 20 marks each."},
    2: {"code": "9BS0/02", "name": "Paper 2", "long": "Business activities, decisions and strategy", "marks": 100, "time": "2 hours", "minutes": 120,
        "sections": (2, 3), "layout": "Sections A and B: extracts, then (a) 4, (b) 4, (c) 10, (d) 12, (e) 20 marks each."},
    3: {"code": "9BS0/03", "name": "Paper 3", "long": "Investigating business in a competitive environment", "marks": 100, "time": "2 hours", "minutes": 120,
        "sections": (1, 2, 3, 4), "layout": "A pre-released context; Sections A and B: extracts, then (a) 8, (b) 10, (c) 12, (d) 20 marks each."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

_T = [
    # ------------------------------------------------------------------ Theme 1
    ("1.1", "market-research", "Meeting customer needs: market research and positioning", 1,
     "The market (mass and niche, dynamic markets, online retailing, risk and uncertainty); market research (primary and secondary, qualitative and "
     "quantitative, sampling, ICT and social media, market size, share and growth); market positioning (market mapping, competitive advantage, product "
     "differentiation, adding value).",
     [(r"market research|primary research|secondary research|sampl|market map|positioning|niche market|mass market|market share|market size|market growth|dynamic market|competitive advantage|differentiat|adding value|added value|online retail", 7)]),
    ("1.2", "the-market", "The market: demand, supply and elasticity", 1,
     "Demand and the factors that shift it; supply and its factors; markets and equilibrium price (interaction of supply and demand); price elasticity of "
     "demand (calculation, interpretation, determinants, significance for revenue); income elasticity of demand.",
     [(r"\bdemand\b|\bsupply\b|equilibrium|price elasticity|income elasticity|\bped\b|\byed\b|elastic|inelastic", 6)]),
    ("1.3a", "marketing-mix", "Marketing mix: product, promotion, price and place", 1,
     "Product/service design (design mix, changes in social trends, ethical sourcing); branding and promotion (types of promotion, branding, social media, "
     "viral marketing, emotional advertising); pricing strategies (cost-plus, price skimming, penetration, predatory, competitive, psychological, dynamic "
     "pricing); distribution (channels, multi-channel); the extended marketing mix (people, process, physical environment).",
     [(r"design mix|branding|brand\b|promotion|advertis|social media|viral marketing|pricing strateg|price skimming|penetration pric|cost.plus|psychological pric|dynamic pric|competitive pric|distribution|channel|marketing mix|7 ?ps|ethical sourcing|aesthetic", 7)]),
    ("1.3b", "marketing-strategy", "Marketing strategy", 1,
     "Product life cycle and extension strategies; Boston matrix and portfolio analysis; marketing strategies for mass and niche markets, B2B and B2C; "
     "consumer behaviour (brand loyalty); developing customer loyalty.",
     [(r"product life cycle|extension strateg|boston matrix|portfolio|cash cow|question mark|\bstar\b|\bdog\b|marketing strateg|brand loyalty|customer loyalty|loyalty scheme|b2b|b2c", 8)]),
    ("1.4a", "staffing-organisation", "Approaches to staffing and organisational design", 1,
     "Staff as an asset or a cost; flexible workforce (multi-skilling, part-time and temporary, flexible hours, home working, outsourcing, zero-hours "
     "contracts); dismissal and redundancy; employer/employee relationships (collective bargaining, trade unions); recruitment, selection and training "
     "(internal and external, costs, on/off the job, induction); organisational design (hierarchy, span of control, delegation, centralisation, "
     "matrix structures).",
     [(r"recruit|selection|training|induction|flexible workforce|multi.skill|part.time|zero.hours|outsourc|redundan|dismiss|trade union|collective bargaining|organisational (design|structure)|span of control|hierarch|delegat|centrali[sz]|decentrali[sz]|matrix structure|flat structure|tall structure|home working|remote working|staff turnover|labour turnover", 7)]),
    ("1.4b", "motivation-leadership", "Motivation and leadership", 1,
     "Motivation theories (Taylor, Mayo, Maslow, Herzberg) and their use; financial incentives (piece rate, commission, bonus, profit share, "
     "performance-related pay) and non-financial techniques (delegation, consultation, empowerment, team working, flexible working, job enrichment, "
     "job rotation, job enlargement); leadership (management vs leadership, autocratic, paternalistic, democratic, laissez-faire styles).",
     [(r"motivat|taylor|mayo|maslow|herzberg|piece rate|commission|bonus|profit shar|performance.related|empower|team ?working|job enrichment|job rotation|job enlargement|leadership|leader\b|autocratic|paternalistic|democratic|laissez.faire|consultation", 8)]),
    ("1.5", "entrepreneurs", "Entrepreneurs and leaders", 1,
     "The role of an entrepreneur (creating, setting up, running and expanding a business; innovation; intrapreneurship); entrepreneurial motives "
     "(profit, ethics, satisfaction, independence); barriers to entrepreneurship; anticipating risk and uncertainty; business objectives; forms of business "
     "(sole trader, partnership, private and public limited companies, not-for-profit, mutuals, franchises, social enterprises, lifestyle businesses, "
     "online businesses); business choices (opportunity cost, trade-offs); moving from entrepreneur to leader.",
     [(r"entrepreneur|intrapreneur|sole trader|partnership|private limited|public limited|\bltd\b|\bplc\b|franchis|social enterprise|not.for.profit|lifestyle business|limited liability|unlimited liability|opportunity cost|trade.off|stock market flotation|shareholder", 7)]),
    # ------------------------------------------------------------------ Theme 2
    ("2.1", "raising-finance", "Raising finance and business plans", 2,
     "Internal finance (owner's capital, retained profit, sale of assets); external finance (family and friends, banks, peer-to-peer funding, business "
     "angels, crowdfunding, other businesses; loans, share capital, venture capital, overdrafts, leasing, trade credit, grants); liability; planning "
     "(the business plan, cash-flow forecasts).",
     [(r"source(s)? of finance|raise (finance|capital)|retained profit|crowdfund|business angel|venture capital|peer.to.peer|bank loan|overdraft|share capital|leasing|trade credit|grant|business plan|cash.flow forecast|external finance|internal finance", 8)]),
    ("2.2", "financial-planning", "Financial planning: forecasting, break-even and budgets", 2,
     "Sales forecasting (factors and difficulties); sales volume and revenue; costs (fixed, variable, total, average); break-even (contribution, "
     "break-even point, margin of safety, limitations); budgets (historical and zero-based, variance analysis, difficulties of budgeting).",
     [(r"sales forecast|break.even|contribution|margin of safety|fixed cost|variable cost|total cost|average cost|budget|variance|zero.based|sales revenue|sales volume", 8)]),
    ("2.3", "managing-finance", "Managing finance: profit, liquidity and business failure", 2,
     "Profit (gross profit, operating profit, profit for the year; gross, operating and net profit margins; ways to improve profit); liquidity (statement "
     "of financial position, current and acid test ratios, ways to improve liquidity, working capital); business failure (internal and external causes, "
     "financial and non-financial factors).",
     [(r"gross profit|operating profit|profit for the year|profit margin|liquidity|current ratio|acid test|working capital|statement of financial position|business failure|went into administration|insolven|bankrupt|cash.?flow problem", 8)]),
    ("2.4", "resource-management", "Resource management: production, capacity, stock and quality", 2,
     "Production, productivity and efficiency (job, batch, flow and cell production; labour productivity; lean production; capital vs labour intensity); "
     "capacity utilisation (calculation, under- and over-utilisation, ways to improve); stock control (buffer stock, interpreting stock control diagrams, "
     "just-in-time, waste minimisation, supply chains); quality management (quality control, quality assurance, quality circles, TQM, kaizen).",
     [(r"productivity|efficiency|job production|batch production|flow production|cell production|lean production|capacity utili[sz]ation|capacity|stock control|buffer stock|just.in.time|\bjit\b|supply chain|inventory|quality (control|assurance|circle|management)|\btqm\b|kaizen|automat|labour.intensive|capital.intensive|waste", 8)]),
    ("2.5", "external-influences", "External influences", 2,
     "Economic influences (inflation, exchange rates, interest rates, taxation, unemployment, the business cycle); legislation (consumer protection, "
     "employee protection, environmental protection, competition policy, health and safety); the competitive environment (competition and market power).",
     [(r"inflation|exchange rate|interest rate|taxation|tax\b|unemployment|business cycle|recession|economic growth|legislation|consumer protection|employee protection|environmental protection|competition (policy|law|and markets)|national living wage|minimum wage|health and safety|\bcma\b|regulat", 7)]),
    # ------------------------------------------------------------------ Theme 3
    ("3.1", "objectives-strategy", "Business objectives, strategy and analysis", 3,
     "Corporate objectives, mission statements, critical appraisal of objectives; theories of corporate strategy (Ansoff's matrix, Porter's strategic "
     "matrix: cost leadership, differentiation, focus); SWOT analysis; impact of external influences (PESTLE, changes in the competitive environment, "
     "Porter's five forces).",
     [(r"corporate objective|mission statement|corporate strateg|ansoff|market penetration|product development|market development|diversification|porter|cost leadership|generic strateg|swot|pestle|pest\b|five forces|strategic", 8)]),
    ("3.2", "business-growth", "Business growth", 3,
     "Growth (economies and diseconomies of scale, economies of scope, experience curve, synergy, overtrading); organic growth (methods, advantages and "
     "disadvantages); inorganic growth (mergers and takeovers, horizontal, vertical, conglomerate integration; ventures); financing growth; problems of "
     "growth; reasons why businesses stay small.",
     [(r"organic growth|inorganic growth|merger|takeover|acqui|integration|economies of scale|diseconomies|economies of scope|experience curve|synergy|overtrading|stay small|remain small|joint venture|expan", 7)]),
    ("3.3", "decision-techniques", "Decision-making techniques", 3,
     "Quantitative sales forecasting (moving averages, extrapolation, correlation); investment appraisal (payback, average rate of return, net present "
     "value; non-financial factors; risk and uncertainty); decision trees (expected values, limitations); critical path analysis (network diagrams, "
     "earliest start and latest finish times, float, critical path).",
     [(r"moving average|extrapolat|correlation|investment appraisal|payback|average rate of return|\barr\b|net present value|\bnpv\b|discount|decision tree|expected value|critical path|network (diagram|analysis)|\bfloat\b|earliest start|latest finish", 9)]),
    ("3.4", "influences-decisions", "Influences on business decisions: culture, stakeholders and ethics", 3,
     "Corporate influences (short-termism vs long-termism, evidence-based decision making, subjective decision making); corporate culture (strong and "
     "weak, Handy's types, changing culture); shareholders vs stakeholders (stakeholder mapping, corporate social responsibility); business ethics "
     "(trade-offs, pay and rewards, the effect on stakeholders).",
     [(r"short.termism|long.termism|evidence.based|corporate culture|organisational culture|\bhandy\b|power culture|role culture|task culture|person culture|stakeholder|corporate social responsibilit|\bcsr\b|ethic", 8)]),
    ("3.5", "competitiveness", "Assessing competitiveness: financial statements, ratios and human resources", 3,
     "Interpretation of financial statements (statement of comprehensive income, statement of financial position); ratio analysis (liquidity, return on "
     "capital employed, gearing, limitations of ratios); human resources (labour productivity, labour turnover and retention, absenteeism).",
     [(r"ratio analysis|return on capital employed|\broce\b|gearing|statement of comprehensive income|income statement|financial statement|labour turnover|retention|absentee|human resource", 9)]),
    ("3.6", "managing-change", "Managing change and strategic direction", 3,
     "Causes and effects of change (internal and external); key factors in change (organisational culture, size, time, information and uncertainty); "
     "scenario planning (risk, contingency planning, crisis management, succession planning).",
     [(r"managing change|resistance to change|change management|scenario planning|contingency plan|crisis management|succession planning|business continuity", 9)]),
    # ------------------------------------------------------------------ Theme 4
    ("4.1a", "globalisation", "Globalisation and emerging economies", 4,
     "Growing economies (economic growth, GDP, GDP per capita; implications of growth of emerging economies for business; other indicators of "
     "development: literacy, health, HDI); international trade and business growth (exports, imports, specialisation, foreign direct investment); "
     "factors contributing to increased globalisation.",
     [(r"globalisation|emerging (econom|market)|developing (countr|econom)|\bgdp\b|gdp per capita|\bhdi\b|literacy|foreign direct investment|\bfdi\b|international trade|specialisation|\bbrics?\b|china|india", 7)]),
    ("4.1b", "protectionism-blocs", "Protectionism and trading blocs", 4,
     "Protectionism (tariffs, import quotas, government legislation, domestic subsidies); trading blocs (the EU, ASEAN, NAFTA/USMCA, others; expansion; "
     "advantages and disadvantages for businesses).",
     [(r"protectionism|tariff|quota|import dut|subsid|trading bloc|free trade|\beu\b|european union|asean|nafta|usmca|single market|customs union|brexit|trade agreement", 8)]),
    ("4.2", "global-expansion", "Global markets and business expansion", 4,
     "Conditions that prompt trade (push and pull factors, offshoring, outsourcing, extending the product life cycle); assessment of a country as a "
     "market (levels and growth of disposable income, ease of doing business, infrastructure, political stability, exchange rate) and as a production "
     "location (costs, skills, return on investment, government incentives); reasons for global mergers and joint ventures; global competitiveness "
     "(exchange rate movements, cost and differentiation advantages, skill shortages).",
     [(r"offshor|reshor|outsourc|push factor|pull factor|ease of doing business|political stability|infrastructure|production location|location|global merger|joint venture|global competitiveness|exchange rate|currenc|skill shortage|expand (into|overseas|abroad)|overseas market|new market", 7)]),
    ("4.3", "global-marketing", "Global marketing and niche markets", 4,
     "Global marketing strategies (global localisation 'glocalisation', the 4Ps in a global context); global niche markets; cultural and social factors "
     "(cultural differences, language, tastes, inappropriate or ineffective branding and promotion).",
     [(r"global marketing|glocal|localis|global niche|cultur|language|tastes|translation|global brand|adapt(ing)? (its|the) product", 8)]),
    ("4.4", "multinationals", "Global industries and multinational companies", 4,
     "Characteristics of MNCs; the impact of MNCs on local and national economies (FDI, jobs, wages, local businesses, local community and environment, "
     "balance of payments, technology and skills transfer, tax revenues); ethics (stakeholder conflicts, pay and working conditions, environment, supply "
     "chain); controlling MNCs (political influence, legal control, pressure groups, social media).",
     [(r"multinational|\bmncs?\b|transfer pricing|tax avoidance|pressure group|controlling (mncs|multinational)|political influence|local communit|working conditions|supply chain ethic|ethical", 8)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)

# Wording the real 9BS0 papers use that the topic keywords above miss (calculations and context phrases); appended to each topic's kw.
EXTRA_KW = {
    "market-research": [(r"product orientation|market orientation|adds? value|percentage growth|growth in (the )?(number|sales|total)|sales .{0,30}predicted|passenger numbers|subscribers", 4)],
    "marketing-mix": [(r"tickets online|selling .{0,20}online|customer experience|cut prices|own label|quality is a source", 3)],
    "global-marketing": [(r"polycentric|ethnocentric|geocentric", 8)],
    "global-expansion": [(r"choose to locate|manufacture .{0,40} in (japan|china|the uk)|costs of production above|saturated markets?|trade internationally|restaurants operating in|enter(ing)? .{0,20}market", 5)],
    "multinationals": [(r"corporation tax|locating there", 5)],
    "the-market": [(r"percentage change in quantity demanded", 6)],
    "motivation-leadership": [(r"transformational leadership|financial incentives|non-financial|employee performance", 6)],
    "staffing-organisation": [(r"flexible working|hourly wage", 5)],
    "resource-management": [(r"labour cost per|productivity", 5)],
    "entrepreneurs": [(r"private limited company|business objective tesco", 5)],
    "objectives-strategy": [(r"distinctive capability|business objective|ansoff|aims? to (regain|become)|market leader", 5)],
    "business-growth": [(r"rapid growth|join forces|market share of the global", 5)],
    "managing-finance": [(r"profitability|improve .{0,20}profit|cutting costs|cash.?flow|finances more effectively", 5)],
    "raising-finance": [(r"methods of finance|raising finance|means of raising|start-up capital", 6)],
    "external-influences": [(r"changes in the uk economy|exchange rate|us dollar to the", 6)],
    "competitiveness": [(r"competitive advantage|competitive environment|more competitive", 5)],
    "influences-decisions": [(r"socially responsible|shareholder returns|corporate timescales", 6)],
    "globalisation": [(r"specialisation", 5)],
}
for _t in TOPICS:
    _t["kw"] = list(_t["kw"]) + EXTRA_KW.get(_t["slug"], [])
