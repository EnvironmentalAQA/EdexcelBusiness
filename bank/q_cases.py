"""Practice cases.  Papers 1 and 2: (a) 4, (b) 4, (c) 10, (d) 12, (e) 20.  Paper 3: (a) 8, (b) 10, (c) 12, (d) 20.
The businesses and figures are written for practice; where a real business is named, the details are illustrative and simplified.
Paper 3 cases are practice contexts, not Pearson's pre-released context."""
from gen.model import Case, T, C
from bank.marking import DR, CALC, EXPL
from bank import diagrams as dg

CASES = [
    # ================================================================ Paper 1 (Themes 1 and 4)
    Case("B1-GYM", 1, "Low-cost gyms", [
        ("Extract A – A growing market", "UK gym memberships rose from 9.9 million in 2019 to 11.5 million in 2024. Low-cost gyms, open 24 hours with no contract, "
         "now hold about 40% of the market. A typical low-cost gym charges £22 a month, against £60 or more at a premium health club."),
        ("Extract B – FitBox", "FitBox, a chain of 90 low-cost gyms, uses its app to collect data on when members visit, which classes they book and why they leave. "
         "It has introduced 'off-peak' memberships at £15 for people who train between 10am and 4pm. Its staff are mostly part-time personal trainers who are "
         "self-employed and pay FitBox a monthly fee to use the gym floor."),
        ("Extract C – Staff turnover", "Staff turnover at FitBox reached 45% last year. Exit interviews show trainers want more training and a clearer career path; "
         "some say managers make decisions without consulting them. FitBox's founder is considering two options: a profit-share scheme for all staff, or a "
         "training academy that would lead to a recognised qualification.")],
        [T(["", "2023", "2024"], [["FitBox members", "310 000", "360 000"], ["UK low-cost gym members", "4.2m", "4.6m"]], caption="Figure 1 – FitBox membership")]),
    Case("B1-COFFEEPODS", 1, "Coffee pods and a global brand", [
        ("Extract A – PodCo", "PodCo makes coffee machines and recyclable aluminium pods. Its machines sell for £79, below cost, but each pod sells for 45p and "
         "earns a high contribution. PodCo's brand is built on celebrity advertising and its own boutiques in city centres."),
        ("Extract B – Competition", "Supermarkets now sell compatible pods at 25p. PodCo's share of the UK pod market fell from 38% to 31% in three years. "
         "PodCo has responded with a subscription service delivering pods every month and a loyalty scheme."),
        ("Extract C – Going global", "PodCo is deciding where to expand next. It could open boutiques in India, where coffee drinking is rising fast among young "
         "urban consumers, or in Japan, a wealthy market with a strong tea culture and established coffee chains.")],
        [T(["Country", "GDP per capita ($, 2023)", "Coffee consumption growth (% a year)", "Ease of doing business"], [["India", "2 500", "8", "Medium"], ["Japan", "34 000", "1", "High"]],
           caption="Figure 1 – Possible markets")]),
    Case("B1-FASHION", 1, "Ultra-fast fashion", [
        ("Extract A – A new model", "Online fashion retailer Lumo launches up to 2 000 new items a week, using social media data to see what is trending and "
         "producing small batches from suppliers abroad. Items are priced between £5 and £20."),
        ("Extract B – Ethical concerns", "A newspaper investigation found that some workers in Lumo's supply chain worked 75-hour weeks. Pressure groups launched a "
         "social media campaign, and two influencers ended their contracts with Lumo. Sales fell by 6% in the following quarter."),
        ("Extract C – The EU market", "Lumo sells to customers in 30 countries. Changes to EU rules on customs duties for low-value parcels could raise prices for "
         "Lumo's EU customers by 10–15%.")],
        [T(["Quarter", "Sales revenue (£m)"], [["Q1", "84"], ["Q2", "92"], ["Q3 (campaign)", "86.5"], ["Q4", "90"]], caption="Figure 1 – Lumo sales revenue")]),
    Case("B1-TRACTORS", 1, "A multinational in a developing economy", [
        ("Extract A – Expansion in Kenya", "AgriMach, a UK-based maker of small tractors, opened an assembly plant near Nairobi employing 600 people. The Kenyan "
         "government offered a ten-year tax holiday. AgriMach pays above the local average wage and runs a training school for mechanics."),
        ("Extract B – Concerns", "Local tractor dealers say AgriMach's low prices are driving them out of business. Environmental campaigners complain about waste "
         "from the plant. AgriMach's profits are taxed mainly in the UK."),
        ("Extract C – Trading blocs", "Kenya is a member of the East African Community, a customs union of eight countries with a common external tariff of up to 25% "
         "on finished goods from outside the bloc.")],
        [T(["", "Kenya", "UK"], [["GDP growth (2023, %)", "5.6", "0.1"], ["Average monthly wage (factory, £)", "180", "2 300"], ["HDI", "0.601", "0.940"]], caption="Figure 1 – Kenya and the UK")]),
    # ================================================================ Paper 2 (Themes 2 and 3)
    Case("B2-BAKERY", 2, "A bakery chain's growth", [
        ("Extract A – Crumbs", "Crumbs began as a single bakery in Leeds in 2015 and now has 14 shops. Each shop has fixed costs of £8 000 a month. The average "
         "item sells for £3.20 and has variable costs of £1.20."),
        ("Extract B – Finance", "Crumbs wants to open a central bakery costing £1.2 million to supply all shops. The owners could use a bank loan at 7% interest or "
         "sell a 30% stake to a venture capital firm, which would also give advice on expansion."),
        ("Extract C – Rising costs", "Energy, flour and wage costs rose sharply in 2023. Crumbs raised prices by 8% and cut its range of products. The owners are "
         "worried about the business's liquidity.")],
        [T(["£000", "2023", "2024"], [["Current assets", "420", "380"], ["of which inventory", "120", "150"], ["Current liabilities", "300", "350"]], caption="Figure 1 – Extract from Crumbs' statement of financial position")]),
    Case("B2-CARS", 2, "Electric vans", [
        ("Extract A – VoltVan", "VoltVan makes electric delivery vans. It uses lean production and just-in-time stock control, holding only four hours of "
         "batteries at its factory. In 2024 a fire at its battery supplier stopped production for two weeks."),
        ("Extract B – Capacity", "VoltVan's factory can make 12 000 vans a year. It made 8 400 in 2024. Orders from delivery firms fell when interest rates rose."),
        ("Extract C – Strategy", "VoltVan's board is considering its future strategy. It could develop a smaller van for city delivery (product development) or "
         "sell its existing van in Europe (market development).")],
        [T(["", "2022", "2023", "2024"], [["Vans produced", "10 200", "9 800", "8 400"], ["Revenue (£m)", "408", "402", "353"], ["Operating profit (£m)", "31", "22", "6"]],
           caption="Figure 1 – VoltVan performance")]),
    Case("B2-HOTEL", 2, "A hotel group and its investment", [
        ("Extract A – Harbour Hotels", "Harbour Hotels owns six hotels on the south coast. Occupancy averages 68% across the year but falls to 40% in winter. "
         "The board is considering two investments: a spa (cost £900 000) or an extension adding 30 rooms (cost £1.5 million)."),
        ("Extract B – Forecasts", "The spa is forecast to generate net cash inflows of £250 000 a year for five years; the extension £400 000 a year for five years. "
         "Harbour's cost of capital is 8%."),
        ("Extract C – Culture and stakeholders", "Harbour's founder has run the business with a strong 'family' culture. Staff are loyal but resist change. Local residents "
         "object to the extension because of extra traffic.")],
        [T(["Year", "Discount factor (8%)"], [["1", "0.926"], ["2", "0.857"], ["3", "0.794"], ["4", "0.735"], ["5", "0.681"]], caption="Figure 1 – Discount factors")]),
    Case("B2-SUPERMARKET", 2, "Supermarket competition", [
        ("Extract A – The discounters", "Discount supermarkets now hold about 18% of the UK grocery market, up from 5% in 2010. They offer a limited range of about 2 000 "
         "products, mainly own label, against 30 000 or more in the larger supermarkets."),
        ("Extract B – BigShop's response", "BigShop, one of the 'big four', has introduced price matching on 600 products, expanded its loyalty scheme and closed 20 "
         "underperforming stores. It uses its loyalty-card data to forecast demand."),
        ("Extract C – Ratios", "BigShop's gearing rose from 38% to 52% after it borrowed to fund price cuts. Its return on capital employed fell from 9% to 6%.")],
        [T(["£m", "2023", "2024"], [["Revenue", "52 000", "53 100"], ["Operating profit", "2 600", "1 900"], ["Capital employed", "28 900", "31 700"]], caption="Figure 1 – BigShop")]),
    # ================================================================ Paper 3 (all themes) – practice contexts
    Case("B3-STREAM", 3, "Practice context: the music streaming market", [
        ("Extract A – The market", "Global music streaming revenue reached &#36;19 billion in 2023. Spotify has about 30% of subscribers, Apple Music and Amazon Music "
         "about 13% each. Prices in the UK rose from £9.99 to £11.99 a month between 2022 and 2024."),
        ("Extract B – Artists", "Artists complain that streaming services pay as little as £0.003 per stream. Some well-known artists have removed their music in "
         "protest, while others use streaming to build fan bases and sell concert tickets."),
        ("Extract C – Growth options", "A streaming service is considering whether to expand by buying a concert-ticketing business or by investing in audiobooks and "
         "podcasts. It made its first full-year operating profit in 2024.")],
        [T(["Year", "Subscribers (m)", "Revenue ($bn)", "Operating profit ($bn)"], [["2022", "205", "12.4", "−0.7"], ["2023", "236", "14.1", "−0.5"], ["2024", "263", "16.6", "1.5"]],
           caption="Figure 1 – A streaming service")]),
    Case("B3-CHOC", 3, "Practice context: the chocolate industry", [
        ("Extract A – Cocoa prices", "Cocoa prices tripled in 2024 after poor harvests in Côte d'Ivoire and Ghana, which grow about 60% of the world's cocoa. Chocolate "
         "makers responded with price rises and 'shrinkflation' – smaller bars at the same price."),
        ("Extract B – Ethics", "Many cocoa farmers earn less than &#36;2 a day. Some chocolate brands buy Fairtrade cocoa or run their own sustainability schemes that pay "
         "farmers a premium and fund schools."),
        ("Extract C – A small producer", "ChocoCraft, a UK bean-to-bar business with 25 employees, sells premium bars at £6. It buys cocoa direct from farmers in Ecuador "
         "and is deciding whether to sell through supermarkets or to stay with its own website and independent shops.")],
        [T(["", "2023", "2024"], [["ChocoCraft revenue (£000)", "1 450", "1 610"], ["Cocoa cost per bar (£)", "0.60", "1.45"], ["Bars sold (000)", "240", "255"]], caption="Figure 1 – ChocoCraft")]),
    Case("B3-CYCLE", 3, "Practice context: the bicycle market", [
        ("Extract A – Boom and bust", "UK bicycle sales soared during the 2020 lockdowns; manufacturers ordered large stocks. By 2023 demand had fallen sharply and "
         "retailers held excess inventory, cutting prices by up to 40%."),
        ("Extract B – E-bikes", "E-bike sales continue to grow by about 10% a year. Battery technology is improving and some employers offer cycle-to-work schemes."),
        ("Extract C – A UK manufacturer", "PedalWorks, a UK manufacturer, faces cash-flow problems after the fall in demand. It is considering offshoring frame production "
         "to Taiwan or keeping production in the UK and investing in automation.")],
        [T(["£000", "2022", "2023"], [["Revenue", "18 400", "12 100"], ["Inventory", "4 200", "6 900"], ["Cash", "1 900", "250"]], caption="Figure 1 – PedalWorks")]),
    Case("B3-TOURISM", 3, "Practice context: UK holidays", [
        ("Extract A – Staycations", "After 2020 more UK residents took holidays at home ('staycations'). Since 2023 overseas travel has recovered, but rising costs mean "
         "many families choose shorter breaks. Glamping and activity holidays are growing niche markets."),
        ("Extract B – SeaBreeze Parks", "SeaBreeze Parks owns eight holiday parks. It uses dynamic pricing, charging up to three times more in school holidays. "
         "Most staff are seasonal, on zero-hours contracts; some reviews complain about poor service."),
        ("Extract C – The future", "SeaBreeze is considering two options: buying a chain of glamping sites or refurbishing its existing parks to attract higher-spending "
         "customers.")],
        [T(["", "2023", "2024"], [["Average occupancy (%)", "71", "66"], ["Revenue (£m)", "64", "62"], ["Staff turnover (%)", "58", "61"]], caption="Figure 1 – SeaBreeze Parks")]),
    Case("B3-COFFEE", 3, "Practice context: UK coffee shops", [
        ("Extract A – The market", "The UK has about 27 000 coffee shops. Branded chains hold about half of outlets; independents and non-specialists (supermarket cafés, "
         "petrol stations) the rest. Self-serve coffee machines in convenience stores sell a cup for about £1.50, against £3.50 in a chain."),
        ("Extract B – Costs", "Coffee bean prices rose by over 50% in 2024. Rents, energy and the National Living Wage also rose. Several chains closed stores in high "
         "streets with falling footfall and opened drive-throughs on retail parks."),
        ("Extract C – BeanHouse", "BeanHouse, an independent with three shops, roasts its own beans. Its owner is deciding whether to franchise the brand or open a "
         "fourth shop financed by a bank loan.")],
        [T(["", "2023", "2024"], [["BeanHouse revenue (£000)", "780", "820"], ["Operating profit (£000)", "74", "49"], ["Cups sold (000)", "236", "232"]], caption="Figure 1 – BeanHouse")]),
    Case("B3-GAMES", 3, "Practice context: the video games industry", [
        ("Extract A – A global market", "Global video games revenue is about &#36;180 billion a year, more than film and music combined. Mobile games make up about half; "
         "most are free to download and earn money from in-game purchases."),
        ("Extract B – Development", "A major game can cost over &#36;200 million and take five years to develop. Some studios have cut staff after expensive games "
         "sold below forecasts; others use smaller teams and early access releases to test demand."),
        ("Extract C – PixelForge", "PixelForge, a UK studio with 60 staff, has a hit mobile game. A US publisher has offered to buy 51% of the studio. The founders could "
         "accept or remain independent and fund their next game with the help of the UK's Video Games Tax Relief.")],
        [T(["", "2023", "2024"], [["PixelForge revenue (£m)", "9.2", "14.6"], ["Staff", "42", "60"], ["Share of revenue from in-game purchases (%)", "71", "78"]], caption="Figure 1 – PixelForge")]),
]

QUESTIONS = [
    # ---------------------------------------------------------------- B1-GYM
    DR("B1-GYM-a", "market-research", "B1-GYM", "Using the information in Figure 1, calculate FitBox's share of the UK low-cost gym market in 2024. State your answer to 2 decimal places. You are advised to show your working.", 4,
       [CALC, "Knowledge: market share = business sales / total market × 100 (1)", "Application: 360 000 / 4 600 000 (1) × 100 (1)", "= 7.83% (1)",
        "NB: correct answer with no working = 4 marks."], d=1, answer="7.83%"),
    DR("B1-GYM-b", "market-research", "B1-GYM", "Explain one way FitBox could use the data collected through its app.", 4,
       [EXPL, "Knowledge: e.g. primary/quantitative data, market research to segment customers (1)", "Application: data on visit times and class bookings; off-peak membership (1)",
        "Application: reasons members leave (1)", "Analysis: e.g. design offers for quiet periods, raising capacity use and revenue / reduce churn (1)"], d=2),
    DR("B1-GYM-c", "staffing-organisation", "B1-GYM", "Assess the benefits to FitBox of using self-employed personal trainers.", 10,
       ["AO1: flexible workforce; self-employment; staff as a cost vs an asset", "AO2: trainers pay FitBox a fee; mostly part-time",
        "AO3: lower fixed costs and income from fees; FitBox only pays when demand exists; trainers motivated to build their own clients",
        "AO4: less control over quality and loyalty; 45% turnover; customer experience may vary; legal risk if they are judged to be employees"], d=3),
    DR("B1-GYM-d", "the-market", "B1-GYM", "Assess the likely impact on FitBox of introducing off-peak memberships at £15 a month.", 12,
       ["AO1: price discrimination/dynamic pricing; price elasticity of demand; capacity", "AO2: £15 vs £22; 10am–4pm", "AO3: attracts price-sensitive customers (students, retired); uses spare capacity; extra contribution",
        "AO4: some existing members may switch down (revenue loss); depends on PED; could crowd off-peak times; overall effect depends on new vs switching members"], d=3, msfigs=[dg.ped_slopes()]),
    DR("B1-GYM-e", "motivation-leadership", "B1-GYM", "FitBox's founder is considering a profit-share scheme for all staff or a training academy leading to a recognised qualification. Evaluate these two options and recommend which one FitBox should choose to reduce staff turnover.", 20,
       ["AO1: financial and non-financial motivation; Herzberg (hygiene factors and motivators), Maslow; staff turnover", "AO2: 45% turnover; exit interviews ask for training and career path; lack of consultation",
        "AO3: profit share aligns staff with company goals and may raise effort; training academy meets stated needs – esteem and self-actualisation, career path, better service",
        "AO4: profit share small if profits low and not linked to individual effort; training costs and trained staff may leave; recommendation – training better matches exit-interview evidence, ideally with consultation"], d=4),
    # ---------------------------------------------------------------- B1-COFFEEPODS
    DR("B1-COFFEEPODS-a", "market-research", "B1-COFFEEPODS", "Using the information in Extract B, calculate the percentage change in PodCo's share of the UK pod market. State your answer to 2 decimal places.", 4,
       [CALC, "Knowledge: % change = change / original × 100 (1)", "Application: (31 − 38) (1) / 38 × 100 (1)", "= −18.42% (1)"], d=2, answer="−18.42%"),
    DR("B1-COFFEEPODS-b", "marketing-mix", "B1-COFFEEPODS", "Explain one reason why PodCo sells its coffee machines below cost.", 4,
       [EXPL, "Knowledge: loss leader/captive product pricing (1)", "Application: machines £79 below cost; pods 45p with high contribution (1+1)", "Analysis: customers locked in to buying pods – repeat purchases raise total profit (1)"], d=2),
    DR("B1-COFFEEPODS-c", "marketing-strategy", "B1-COFFEEPODS", "Assess the likely effectiveness of PodCo's subscription service in building customer loyalty.", 10,
       ["AO1: customer loyalty; retention; marketing strategy", "AO2: supermarket pods at 25p; share fell from 38% to 31%", "AO3: convenience, regular delivery, data on customers, switching costs",
        "AO4: price gap of 20p per pod remains; subscriptions can be cancelled; depends on brand strength"], d=3),
    DR("B1-COFFEEPODS-d", "marketing-mix", "B1-COFFEEPODS", "Assess the importance of branding to PodCo.", 12,
       ["AO1: branding; differentiation; added value; brand loyalty", "AO2: celebrity advertising; boutiques; premium price 45p vs 25p", "AO3: brand allows premium pricing and lower PED; barrier to rivals",
        "AO4: compatible pods show brand is not enough; cost of celebrity advertising; ethical/environmental image may matter more"], d=3),
    DR("B1-COFFEEPODS-e", "global-expansion", "B1-COFFEEPODS", "Evaluate whether PodCo should expand into India or Japan.", 20,
       ["AO1: assessing a country as a market – income, growth, ease of doing business, culture, competition", "AO2: Figure 1 – India &#36;2 500 GDP per capita, 8% growth; Japan &#36;34 000, 1% growth, tea culture",
        "AO3: India – fast growing young urban market, first-mover advantage, but low incomes for premium pods; Japan – wealthy, easier to do business, but slow growth and strong rivals",
        "AO4: glocalisation needed in both; long-term vs short-term returns; risk; justified recommendation"], d=5),
    # ---------------------------------------------------------------- B1-FASHION
    DR("B1-FASHION-a", "market-research", "B1-FASHION", "Using Figure 1, calculate the percentage fall in Lumo's sales revenue between Q2 and Q3. State your answer to 2 decimal places.", 4,
       [CALC, "Knowledge: formula (1)", "Application: (86.5 − 92) / 92 × 100 (1+1)", "= −5.98% (1)"], d=1, answer="−5.98%"),
    DR("B1-FASHION-b", "market-research", "B1-FASHION", "Explain one benefit to Lumo of using social media data in its product decisions.", 4,
       [EXPL, "Knowledge: market research/big data (1)", "Application: trends, 2 000 items a week, small batches (1+1)", "Analysis: produce what is demanded – less unsold stock, faster response than rivals (1)"], d=2),
    DR("B1-FASHION-c", "multinationals", "B1-FASHION", "Assess the impact of the pressure group campaign on Lumo.", 10,
       ["AO1: pressure groups; social media; ethics", "AO2: 75-hour weeks; influencers ended contracts; 6% fall in sales", "AO3: damage to brand image, lost sales, pressure to audit suppliers",
        "AO4: sales recovered in Q4; price-sensitive customers may not care; long-term reputational risk"], d=3),
    DR("B1-FASHION-d", "protectionism-blocs", "B1-FASHION", "Assess the likely effects on Lumo of the change in EU customs rules.", 12,
       ["AO1: protectionism; tariffs/customs duties; price elasticity", "AO2: 10–15% price rises in EU", "AO3: higher prices reduce demand if price elastic; may need EU warehouse",
        "AO4: rivals face the same rules; Lumo could absorb costs; importance depends on share of sales from EU"], d=4),
    DR("B1-FASHION-e", "multinationals", "B1-FASHION", "Evaluate whether Lumo should prioritise ethical sourcing over low prices.", 20,
       ["AO1: business ethics; ethical sourcing; stakeholder conflict; trade-offs", "AO2: £5–£20 prices; supply chain; campaign",
        "AO3: ethics protects brand, attracts influencers and conscious consumers; low prices are Lumo's competitive advantage",
        "AO4: costs and price rises; customers' stated vs actual behaviour; regulation risk; recommendation"], d=4),
    # ---------------------------------------------------------------- B1-TRACTORS
    DR("B1-TRACTORS-a", "globalisation", "B1-TRACTORS", "Using Figure 1, calculate how many times greater the UK's average monthly factory wage is than Kenya's. State your answer to 2 decimal places.", 4,
       [CALC, "Knowledge: ratio (1)", "Application: 2 300 / 180 (1+1)", "= 12.78 times (1)"], d=1, answer="12.78"),
    DR("B1-TRACTORS-b", "global-expansion", "B1-TRACTORS", "Explain one reason why AgriMach chose Kenya as a production location.", 4,
       [EXPL, "Knowledge: factors – costs, incentives, market access (1)", "Application: tax holiday; low wages £180; EAC customs union (1+1)", "Analysis: lower costs/avoids 25% external tariff, raising competitiveness (1)"], d=2),
    DR("B1-TRACTORS-c", "protectionism-blocs", "B1-TRACTORS", "Assess the importance to AgriMach of Kenya's membership of the East African Community.", 10,
       ["AO1: trading blocs; customs union; common external tariff", "AO2: eight countries; tariff up to 25%", "AO3: tariff-free access to a larger market; protection from non-member rivals",
        "AO4: depends on demand in other members; non-tariff barriers; political instability"], d=3),
    DR("B1-TRACTORS-d", "multinationals", "B1-TRACTORS", "Assess the impact of AgriMach on the Kenyan economy.", 12,
       ["AO1: impact of MNCs – FDI, jobs, wages, skills, local business, tax, environment", "AO2: 600 jobs; above-average wages; training school; dealers closing; waste; tax holiday",
        "AO3: employment and skills; multiplier; technology transfer", "AO4: profits taxed in UK; crowding out of local firms; environmental cost; overall depends on long-term commitment"], d=4),
    DR("B1-TRACTORS-e", "multinationals", "B1-TRACTORS", "Evaluate the extent to which the Kenyan government should control multinationals such as AgriMach.", 20,
       ["AO1: controlling MNCs – political influence, legal control, pressure groups, social media", "AO2: tax holiday; environmental complaints; dealers",
        "AO3: controls protect environment, tax base and local firms", "AO4: controls may deter FDI; competition from other countries for investment; balance; recommendation"], d=5),
    # ---------------------------------------------------------------- B2-BAKERY
    DR("B2-BAKERY-a", "financial-planning", "B2-BAKERY", "Using Extract A, calculate the number of items one Crumbs shop must sell each month to break even.", 4,
       [CALC, "Knowledge: break-even = fixed costs / contribution per unit (1)", "Application: contribution = £3.20 − £1.20 = £2.00 (1)", "8 000 / 2 (1)", "= 4 000 items (1)"], d=2, answer="4 000", msfigs=[dg.break_even()]),
    DR("B2-BAKERY-b", "managing-finance", "B2-BAKERY", "Using Figure 1, calculate Crumbs' acid test ratio in 2024. State your answer to 2 decimal places.", 4,
       [CALC, "Knowledge: (current assets − inventory) / current liabilities (1)", "Application: (380 − 150) = 230 (1)", "230 / 350 (1)", "= 0.66 (: 1) (1)"], d=2, answer="0.66"),
    DR("B2-BAKERY-c", "managing-finance", "B2-BAKERY", "Assess two ways Crumbs could improve its liquidity.", 10,
       ["AO1: liquidity; working capital; current and acid test ratios", "AO2: acid test fell; inventory up to £150 000; liabilities £350 000",
        "AO3: reduce inventory (lower waste, JIT for ingredients); negotiate longer credit with suppliers; sale and leaseback",
        "AO4: perishable stock; supplier relationships; short-term vs long-term; which is better"], d=3),
    DR("B2-BAKERY-d", "external-influences", "B2-BAKERY", "Assess the likely impact of rising costs on Crumbs.", 12,
       ["AO1: inflation; costs; profit margins; price elasticity", "AO2: energy, flour, wages; 8% price rise; smaller range", "AO3: higher variable costs reduce contribution and raise break-even; price rise may lose customers",
        "AO4: rivals face same costs; brand loyalty; smaller range may cut waste"], d=3),
    DR("B2-BAKERY-e", "raising-finance", "B2-BAKERY", "Crumbs could fund its £1.2 million central bakery with a bank loan at 7% or by selling a 30% stake to a venture capital firm. Evaluate these two options and recommend which one Crumbs should choose.", 20,
       ["AO1: sources of finance; loan capital vs equity; gearing; control", "AO2: £1.2m; 7% interest = £84 000 a year; 30% stake; liquidity worries",
        "AO3: loan keeps control but adds fixed interest and repayments; venture capital brings expertise and no repayments, but loss of 30% of profits and control",
        "AO4: current liquidity weak – loan risky; VC suits growth; depends on forecast returns; justified recommendation"], d=4),
    # ---------------------------------------------------------------- B2-CARS
    DR("B2-CARS-a", "resource-management", "B2-CARS", "Using Extract B, calculate VoltVan's capacity utilisation in 2024.", 4,
       [CALC, "Knowledge: output / maximum output × 100 (1)", "Application: 8 400 / 12 000 (1) × 100 (1)", "= 70% (1)"], d=1, answer="70%"),
    DR("B2-CARS-b", "managing-finance", "B2-CARS", "Using Figure 1, calculate VoltVan's operating profit margin in 2024. State your answer to 2 decimal places.", 4,
       [CALC, "Knowledge: operating profit / revenue × 100 (1)", "Application: 6 / 353 (1) × 100 (1)", "= 1.70% (1)"], d=2, answer="1.70%"),
    DR("B2-CARS-c", "resource-management", "B2-CARS", "Assess the risks to VoltVan of just-in-time stock control.", 10,
       ["AO1: JIT; buffer stock; supply chain", "AO2: four hours of batteries; fire stopped production for two weeks", "AO3: lower holding costs and waste, but vulnerable to supply disruption",
        "AO4: could hold buffer of key components only; multiple suppliers; benefits may outweigh rare disruptions"], d=3, msfigs=[dg.stock_control()]),
    DR("B2-CARS-d", "external-influences", "B2-CARS", "Assess the impact of higher interest rates on VoltVan.", 12,
       ["AO1: interest rates; demand; costs of borrowing", "AO2: orders fell; capacity 70%; profit fell from £31m to £6m", "AO3: customers buy vans on credit – demand falls; VoltVan's own borrowing costs rise",
        "AO4: electric vans may still be needed for regulation; impact depends on gearing; other factors (competition)"], d=3),
    DR("B2-CARS-e", "objectives-strategy", "B2-CARS", "VoltVan could develop a smaller van for city delivery or sell its existing van in Europe. Evaluate these two options and recommend which one VoltVan should choose.", 20,
       ["AO1: Ansoff's matrix – product development, market development; risk", "AO2: 70% capacity; falling profit; interest rates",
        "AO3: product development meets city clean-air rules, uses expertise; market development uses spare capacity quickly with existing product",
        "AO4: product development costly and slow; Europe has strong rivals and different regulations; recommendation with conditions"], d=4, msfigs=[dg.ansoff()]),
    # ---------------------------------------------------------------- B2-HOTEL
    DR("B2-HOTEL-a", "decision-techniques", "B2-HOTEL", "Using Extract B, calculate the payback period of the spa. Give your answer in years and months.", 4,
       [CALC, "Knowledge: payback = time to recover the investment (1)", "Application: £900 000 / £250 000 (1)", "= 3.6 years (1)", "= 3 years 7 months (1)"], d=2, answer="3 years 7 months"),
    DR("B2-HOTEL-b", "decision-techniques", "B2-HOTEL", "Using Extract B and Figure 1, calculate the net present value of the extension.", 4,
       [CALC, "Knowledge: NPV = discounted cash flows − cost (1)", "Application: 400 000 × (0.926+0.857+0.794+0.735+0.681) = 400 000 × 3.993 = £1 597 200 (1+1)", "NPV = £97 200 (1)"], d=3, answer="£97 200"),
    DR("B2-HOTEL-c", "resource-management", "B2-HOTEL", "Assess how Harbour Hotels could improve its capacity utilisation in winter.", 10,
       ["AO1: capacity utilisation; under-utilisation", "AO2: 68% average, 40% winter", "AO3: off-peak pricing, events and conferences, partnerships; spread fixed costs",
        "AO4: lower prices reduce margins; demand may be limited; spa may help more than extension"], d=3),
    DR("B2-HOTEL-d", "influences-decisions", "B2-HOTEL", "Assess the importance of corporate culture when Harbour Hotels makes changes.", 12,
       ["AO1: corporate culture; resistance to change; Handy", "AO2: 'family' culture; loyal staff resist change", "AO3: strong culture helps service quality but slows change",
        "AO4: leadership and consultation can manage change; culture matters more for big changes"], d=3),
    DR("B2-HOTEL-e", "decision-techniques", "B2-HOTEL", "Evaluate whether Harbour Hotels should invest in the spa or the extension.", 20,
       ["AO1: investment appraisal – payback, ARR, NPV; non-financial factors", "AO2: spa NPV = 250 000 × 3.993 − 900 000 = £98 250; extension NPV £97 200; payback 3.6 vs 3.75 years",
        "AO3: spa is cheaper, faster payback, similar NPV, and helps winter occupancy; extension adds capacity but occupancy only 68%",
        "AO4: forecasts uncertain; residents' objections; staff culture; recommendation"], d=5),
    # ---------------------------------------------------------------- B2-SUPERMARKET
    DR("B2-SUPERMARKET-a", "competitiveness", "B2-SUPERMARKET", "Using Figure 1, calculate BigShop's return on capital employed in 2024. State your answer to 2 decimal places.", 4,
       [CALC, "Knowledge: operating profit / capital employed × 100 (1)", "Application: 1 900 / 31 700 (1) × 100 (1)", "= 5.99% (1)"], d=2, answer="5.99%"),
    DR("B2-SUPERMARKET-b", "competitiveness", "B2-SUPERMARKET", "Explain one reason why a rise in gearing from 38% to 52% may concern BigShop's shareholders.", 4,
       [EXPL, "Knowledge: gearing = non-current liabilities / capital employed (1)", "Application: 52%, above 50% – highly geared (1)", "Application: borrowing to fund price cuts (1)", "Analysis: higher interest payments reduce profit for dividends, more risk if rates rise (1)"], d=2),
    DR("B2-SUPERMARKET-c", "decision-techniques", "B2-SUPERMARKET", "Assess the value to BigShop of using loyalty-card data to forecast sales.", 10,
       ["AO1: sales forecasting; correlation; data", "AO2: loyalty scheme data", "AO3: accurate forecasts reduce waste and stock-outs; targeted promotions",
        "AO4: data reflect past behaviour; external shocks; cost of analysis; privacy"], d=3),
    DR("B2-SUPERMARKET-d", "objectives-strategy", "B2-SUPERMARKET", "Assess the threat the discount supermarkets pose to BigShop using Porter's five forces.", 12,
       ["AO1: Porter's five forces – rivalry, entry, substitutes, buyer and supplier power", "AO2: 18% share; 2 000 products; price matching",
        "AO3: rivalry intensified; low switching costs give buyers power", "AO4: BigShop's range and online delivery; discounters' limited range; overall judgement"], d=4),
    DR("B2-SUPERMARKET-e", "competitiveness", "B2-SUPERMARKET", "Evaluate whether BigShop's response to the discount supermarkets has improved its competitiveness.", 20,
       ["AO1: competitiveness; ratio analysis; strategy", "AO2: revenue up 2%; operating profit down 27%; ROCE 9% → 6%; gearing 52%; store closures",
        "AO3: revenue growth suggests customers kept; closures cut costs", "AO4: profitability and financial risk worse; short-term vs long-term; recommendation"], d=5),
    # ---------------------------------------------------------------- Paper 3 cases
    DR("B3-STREAM-a", "entrepreneurs", "B3-STREAM", "Assess the importance of artists as stakeholders to a music streaming service.", 8,
       ["AO1: stakeholders; stakeholder conflict", "AO2: £0.003 per stream; artists removing music", "AO3: without music there is no product; artists can promote the service",
        "AO4: major labels hold the rights; most artists cannot afford to leave"], d=3),
    DR("B3-STREAM-b", "the-market", "B3-STREAM", "Assess the likely impact of the price rise from £9.99 to £11.99 on a streaming service's revenue.", 10,
       ["AO1: price elasticity of demand; revenue", "AO2: 20% rise; subscribers still rising", "AO3: inelastic demand – revenue rises; habit and playlists create switching costs",
        "AO4: rivals' prices; student/family plans; long-term risk of churn"], d=3),
    DR("B3-STREAM-c", "managing-finance", "B3-STREAM", "Using Figure 1, assess the financial performance of the streaming service between 2022 and 2024.", 12,
       ["AO1: profit; revenue; margins", "AO2: revenue &#36;12.4bn → &#36;16.6bn (+34%); losses turned to &#36;1.5bn profit; subscribers 205m → 263m",
        "AO3: economies of scale; price rises; cost cutting", "AO4: margin only 9%; limited data; sustainability of growth"], d=3),
    DR("B3-STREAM-d", "business-growth", "B3-STREAM", "Evaluate whether the streaming service should grow by buying a concert-ticketing business or by investing in audiobooks and podcasts.", 20,
       ["AO1: inorganic vs organic growth; vertical/conglomerate integration; synergy; diversification", "AO2: first full-year profit; artists' complaints",
        "AO3: ticketing gives new revenue and helps artists; audiobooks use existing platform and customers",
        "AO4: cost and regulatory risks of takeover; competition in audiobooks; recommendation"], d=5),
    DR("B3-CHOC-a", "external-influences", "B3-CHOC", "Assess the likely impact of 'shrinkflation' on chocolate makers.", 8,
       ["AO1: pricing; costs; consumer perceptions", "AO2: cocoa prices tripled", "AO3: protects margins without visible price rise", "AO4: consumer backlash and brand damage"], d=3),
    DR("B3-CHOC-b", "managing-finance", "B3-CHOC", "Using Figure 1, assess the impact of higher cocoa costs on ChocoCraft's profitability.", 10,
       ["AO1: costs; gross profit; margins", "AO2: cocoa cost per bar £0.60 → £1.45; revenue up 11%", "AO3: extra cost about £217 000 on 255 000 bars; margin squeezed",
        "AO4: premium price £6 – inelastic demand allows price rises; other costs unknown"], d=3),
    DR("B3-CHOC-c", "influences-decisions", "B3-CHOC", "Assess the importance of business ethics to chocolate makers.", 12,
       ["AO1: business ethics; CSR; Fairtrade", "AO2: farmers under &#36;2 a day; sustainability schemes", "AO3: ethics builds brand and secures supply",
        "AO4: higher costs; consumers may prioritise price; greenwashing risk"], d=3),
    DR("B3-CHOC-d", "marketing-mix", "B3-CHOC", "Evaluate whether ChocoCraft should sell through supermarkets or stay with its own website and independent shops.", 20,
       ["AO1: distribution channels; niche vs mass market; brand", "AO2: premium £6 bars; 25 employees; direct trade",
        "AO3: supermarkets bring volume and awareness; own channels keep margins and image",
        "AO4: capacity of a small firm; supermarket buyer power; recommendation"], d=5),
    DR("B3-CYCLE-a", "resource-management", "B3-CYCLE", "Assess the problems caused for bicycle manufacturers by holding excess inventory.", 8,
       ["AO1: stock control; holding costs", "AO2: inventory £4.2m → £6.9m; price cuts of 40%", "AO3: cash tied up; storage costs; obsolescence", "AO4: discounts may clear stock; depends on demand recovery"], d=2),
    DR("B3-CYCLE-b", "managing-finance", "B3-CYCLE", "Using Figure 1, assess PedalWorks' cash-flow position.", 10,
       ["AO1: cash flow; liquidity; business failure", "AO2: cash £1.9m → £250 000; revenue fell 34%; inventory up", "AO3: risk of being unable to pay suppliers and wages",
        "AO4: inventory could be sold; overdraft available?; e-bike demand growing"], d=3),
    DR("B3-CYCLE-c", "marketing-strategy", "B3-CYCLE", "Assess the opportunities for bicycle manufacturers from the growth of the e-bike market.", 12,
       ["AO1: market growth; product life cycle; product portfolio", "AO2: 10% a year; cycle-to-work schemes; battery technology",
        "AO3: higher prices and margins; new segments", "AO4: competition; investment needed; battery supply"], d=3, msfigs=[dg.plc()]),
    DR("B3-CYCLE-d", "global-expansion", "B3-CYCLE", "Evaluate whether PedalWorks should offshore frame production to Taiwan or invest in automation in the UK.", 20,
       ["AO1: offshoring; production location; automation; capital-intensive production", "AO2: cash-flow problems; fall in demand",
        "AO3: Taiwan lower costs and expertise; automation keeps control and quality and 'made in UK'", "AO4: cash for automation lacking; supply chain risk; recommendation"], d=5),
    DR("B3-TOURISM-a", "marketing-mix", "B3-TOURISM", "Assess the use of dynamic pricing by SeaBreeze Parks.", 8,
       ["AO1: dynamic pricing; price discrimination", "AO2: three times more in school holidays", "AO3: maximises revenue when demand is high", "AO4: customer resentment; reviews"], d=2),
    DR("B3-TOURISM-b", "staffing-organisation", "B3-TOURISM", "Assess the use of zero-hours contracts by SeaBreeze Parks.", 10,
       ["AO1: flexible workforce; zero-hours contracts", "AO2: seasonal staff; turnover 61%; poor service reviews", "AO3: costs match seasonal demand",
        "AO4: low motivation and loyalty; recruitment and training costs; service quality"], d=3),
    DR("B3-TOURISM-c", "competitiveness", "B3-TOURISM", "Using Figure 1, assess SeaBreeze's performance in 2024.", 12,
       ["AO1: occupancy; revenue; labour turnover", "AO2: occupancy 71% → 66%; revenue £64m → £62m; turnover 58% → 61%",
        "AO3: falling demand and rising turnover suggest weaker competitiveness", "AO4: overseas travel recovery; prices may have risen; limited data"], d=3),
    DR("B3-TOURISM-d", "business-growth", "B3-TOURISM", "Evaluate whether SeaBreeze Parks should buy a chain of glamping sites or refurbish its existing parks.", 20,
       ["AO1: inorganic vs organic growth; niche markets; risk", "AO2: glamping growth; falling occupancy",
        "AO3: glamping enters a growing niche quickly; refurbishment raises prices and quality at existing sites", "AO4: integration and culture problems; cost; staff issues; recommendation"], d=5),
    DR("B3-COFFEE-a", "competitiveness", "B3-COFFEE", "Assess the threat that self-serve coffee machines pose to coffee shop chains.", 8,
       ["AO1: substitutes; competition; price sensitivity", "AO2: £1.50 against £3.50", "AO3: convenient, cheap substitute takes price-sensitive customers",
        "AO4: coffee shops sell experience and space; different occasions"], d=2),
    DR("B3-COFFEE-b", "managing-finance", "B3-COFFEE", "Using Figure 1, assess BeanHouse's financial performance in 2024.", 10,
       ["AO1: profit margins; revenue; volume", "AO2: revenue +5.1%; operating profit £74 000 → £49 000; margin 9.5% → 6.0%; cups down 1.7%",
        "AO3: price rises lifted revenue while costs rose faster", "AO4: one year only; bean prices may fall; other independents' results unknown"], d=3),
    DR("B3-COFFEE-c", "external-influences", "B3-COFFEE", "Assess the impact of rising costs on coffee shops.", 12,
       ["AO1: costs; inflation; margins; PED", "AO2: beans +50%; rents, energy, NLW; closures", "AO3: margins squeezed; price rises risk lost sales; move to drive-throughs",
        "AO4: inelastic demand of loyal customers; larger chains buy in bulk; size of impact varies"], d=3),
    DR("B3-COFFEE-d", "business-growth", "B3-COFFEE", "Evaluate whether BeanHouse should franchise its brand or open a fourth shop financed by a bank loan.", 20,
       ["AO1: franchising; organic growth; loan finance; risk and control", "AO2: three shops; own roasting; falling profit",
        "AO3: franchising grows fast with franchisees' capital and sells beans; a fourth shop keeps control and quality",
        "AO4: brand risk from franchisees; loan interest with weaker profit; recommendation"], d=5),
    DR("B3-GAMES-a", "marketing-mix", "B3-GAMES", "Assess the use of free-to-download pricing for mobile games.", 8,
       ["AO1: pricing strategies; freemium", "AO2: in-game purchases 78% of PixelForge revenue", "AO3: large user base; revenue from keen players",
        "AO4: most players never pay; ethical concerns about in-game spending"], d=3),
    DR("B3-GAMES-b", "decision-techniques", "B3-GAMES", "Assess the risks to games studios of very high development costs.", 10,
       ["AO1: investment appraisal; risk; uncertainty", "AO2: &#36;200 million; five years; staff cuts", "AO3: long payback; one flop can cause losses",
        "AO4: early access tests demand; hits earn large returns; portfolio of games"], d=3),
    DR("B3-GAMES-c", "staffing-organisation", "B3-GAMES", "Using Figure 1, assess the challenges PixelForge faces from its rapid growth.", 12,
       ["AO1: growth; organisational structure; recruitment; overtrading", "AO2: revenue +59%; staff 42 → 60", "AO3: recruitment and training; communication; culture; cash",
        "AO4: growth funded by a hit; dependence on one game; management skills"], d=3),
    DR("B3-GAMES-d", "entrepreneurs", "B3-GAMES", "Evaluate whether PixelForge's founders should sell 51% of the studio to the US publisher or remain independent.", 20,
       ["AO1: control; sources of finance; ownership", "AO2: 51% stake; tax relief; hit game",
        "AO3: publisher brings finance, marketing and global reach; independence keeps control and future profits",
        "AO4: loss of control and culture; risk of the next game failing; recommendation"], d=5),
]
