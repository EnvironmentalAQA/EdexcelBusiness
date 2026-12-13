"""A* deep dives for Edexcel A-level Business (9BS0): decision trees, break-even, elasticity and an annotated 20-mark answer."""
from _svg import *

# ---------------------------------------------------------------- decision tree
def node_sq(x, y, **a):
    return g(f'<rect x="{x - 16}" y="{y - 16}" width="32" height="32" fill="var(--card,#fff)" stroke="#6b7280" stroke-width="2.5"/>', **a)


DT = svg(820, 400,
    node_sq(80, 200),
    line(96, 200, 280, 110, "ink", 2, arrow=False), line(96, 200, 280, 290, "ink", 2, arrow=False), line(96, 200, 280, 370, "ink", 2, arrow=False),
    text(165, 136, "Launch (cost £50k)", 12, weight="700"),
    text(232, 298, "Upgrade (£20k)", 12, weight="700"),
    text(150, 330, "Do nothing", 12, weight="700"), text(290, 372, "£0", 13, "start", weight="700"),
    circle(300, 110, 18, "blue", "A", 12), circle(300, 290, 18, "blue", "B", 12),
    line(318, 110, 560, 60, "ink", 2, arrow=False), line(318, 110, 560, 160, "ink", 2, arrow=False),
    line(318, 290, 560, 240, "ink", 2, arrow=False), line(318, 290, 560, 330, "ink", 2, arrow=False),
    text(430, 70, "success 0.6", 12, weight="700", fill=C["green"]), text(430, 150, "failure 0.4", 12, weight="700", fill=C["red"]),
    text(430, 250, "high demand 0.7", 12, weight="700", fill=C["green"]), text(430, 322, "low demand 0.3", 12, weight="700", fill=C["red"]),
    text(570, 60, "£200k", 14, "start", weight="700"), text(570, 160, "£40k", 14, "start", weight="700"),
    text(570, 240, "£100k", 14, "start", weight="700"), text(570, 330, "£60k", 14, "start", weight="700"),
    g(box(300, 50, 210, 30, "EV = 0.6×200 + 0.4×40 = £136k", "blue", 11, fo=.15), s="2"),
    g(box(300, 230, 210, 30, "EV = 0.7×100 + 0.3×60 = £88k", "blue", 11, fo=.15), s="3"),
    g(box(720, 110, 170, 30, "net: 136 − 50 = £86k", "green", 12, fo=.25), box(720, 290, 170, 30, "net: 88 − 20 = £68k", "orange", 12, fo=.2), s="4"),
    g(text(150, 226, "//", 20, weight="700", fill=C["red"]), text(150, 250, "//", 20, weight="700", fill=C["red"]), box(80, 270, 130, 30, "choose: launch", "green", 12, fo=.25), s="5"),
)
DT_CAPS = [
    "A <b>square</b> is a decision; <b>circles</b> are chance nodes. Probabilities on each chance node must add to 1. Costs go on the decision branches, payoffs at the ends.",
    "Work <b>right to left</b>. Expected value at A = (0.6 × £200k) + (0.4 × £40k) = £136k.",
    "Expected value at B = (0.7 × £100k) + (0.3 × £60k) = £88k.",
    "Subtract the cost of each decision: launch = £136k − £50k = <b>£86k</b>; upgrade = £88k − £20k = <b>£68k</b>; do nothing = £0.",
    "Choose the option with the highest net expected value (<b>launch</b>) and mark the rejected branches with //. Then evaluate: are the probabilities reliable, and can the firm survive the £40k bad outcome?",
]

# ---------------------------------------------------------------- break-even chart
def bx(u):
    return 100 + u * 0.15


def by(v):
    return 340 - v * 0.003


BE = svg(820, 400,
    axes(100, 340, 700, 40, "output / units", "£", [(bx(u), f"{u:,}") for u in range(0, 4001, 1000)], [(by(v), f"£{v // 1000}k") for v in range(0, 100001, 20000)]),
    line(bx(0), by(20000), bx(4000), by(20000), "grey", 2.5, arrow=False), text(bx(4000) + 6, by(20000), "fixed costs", 12, "start", weight="700", fill=C["grey"]),
    line(bx(0), by(20000), bx(4000), by(80000), "red", 3, arrow=False), text(bx(4000) + 6, by(80000), "total costs", 12, "start", weight="700", fill=C["red"]),
    line(bx(0), by(0), bx(4000), by(100000), "green", 3, arrow=False), text(bx(4000) + 6, by(100000), "total revenue", 12, "start", weight="700", fill=C["green"]),
    circle(bx(2000), by(50000), 7, "ink", fo=1), line(bx(2000), by(50000), bx(2000), by(0), "ink", 1.5, arrow=False, dash="5 4"),
    text(bx(2000) - 10, by(50000) - 16, "break-even: 2,000 units", 13, "end", weight="700"),
    line(bx(3000), by(75000), bx(3000), by(0), "blue", 1.5, arrow=False, dash="5 4"), text(bx(3000), by(0) - 10, "actual output 3,000", 11, weight="700", fill=C["blue"]),
    line(bx(2000), 300, bx(3000), 300, "purple", 2.5, both=True), text(bx(2500), 288, "margin of safety 1,000", 12, weight="700", fill=C["purple"]),
    '<polygon points="%.0f,%.0f %.0f,%.0f %.0f,%.0f %.0f,%.0f" fill="#22a06b" fill-opacity=".18"/>' % (bx(2000), by(50000), bx(4000), by(100000), bx(4000), by(80000), bx(2000), by(50000)),
    text(bx(3500), by(80000), "profit", 13, weight="700", fill=C["green"]), text(bx(800), by(30000), "loss", 13, weight="700", fill=C["red"]),
)

DEEP = [
    dict(topic="decision-techniques", title="Decision trees and investment appraisal, worked",
         intro="Calculation marks are easy to secure; the A* comes from <b>evaluating the limitations</b> of the numbers in the context of the business.",
         blocks=[
             ("anim", "Solving a decision tree", DT, DT_CAPS),
             ("h", "Investment appraisal: one project, three methods"),
             ("table", ["Year", "Net cash flow", "Cumulative", "Discount factor (10%)", "Present value"], [
                 ["0", "(£100,000)", "(£100,000)", "1.000", "(£100,000)"], ["1", "£30,000", "(£70,000)", "0.909", "£27,270"],
                 ["2", "£40,000", "(£30,000)", "0.826", "£33,040"], ["3", "£50,000", "£20,000", "0.751", "£37,550"], ["4", "£30,000", "£50,000", "0.683", "£20,490"],
             ]),
             ("steps", [
                 ("Payback", "After year 2, £30,000 is still needed; year 3 earns £50,000 (£4,167/month). 30,000 ÷ 4,167 = 7.2 months. Payback = <b>2 years 7 months</b>."),
                 ("ARR", "Total profit = 150,000 − 100,000 = £50,000; per year = 50,000 ÷ 4 = £12,500. ARR = 12,500 ÷ 100,000 × 100 = <b>12.5%</b>."),
                 ("NPV", "Sum of PVs = 27,270 + 33,040 + 37,550 + 20,490 = 118,350; NPV = 118,350 − 100,000 = <b>£18,350</b>: positive, so worthwhile at a 10% discount rate."),
             ]),
             ("tip", "Evaluate with <b>qualitative factors</b> too: forecast cash flows are estimates, the discount rate may change with interest rates, and the project may fit (or not) the firm's objectives, brand and workforce."),
             ("pitfalls", ["Forgetting to subtract the cost of the decision at the end of a branch.", "Probabilities that do not sum to 1.", "Calculating ARR on total rather than annual profit."]),
         ]),
    dict(topic="managing-finance", title="Break-even, contribution and margin of safety",
         intro="Use the <b>contribution</b> method for speed and the chart to <b>show what-ifs</b>.",
         blocks=[
             ("fig", BE, "Fixed costs £20,000; price £25; variable cost £15 per unit."),
             ("steps", [
                 ("Contribution per unit", "Price − variable cost = £25 − £15 = £10."),
                 ("Break-even output", "Fixed costs ÷ contribution per unit = 20,000 ÷ 10 = <b>2,000 units</b>."),
                 ("Margin of safety", "Actual output − break-even output = 3,000 − 2,000 = 1,000 units (33% of output)."),
                 ("Profit", "Total contribution − fixed costs = 3,000 × 10 − 20,000 = £10,000."),
                 ("What-if", "If price rises to £27, contribution = £12 and break-even falls to 1,667 units, but sales may fall depending on PED."),
             ]),
             ("pitfalls", ["Dividing fixed costs by price instead of contribution.", "Drawing total costs starting at zero.", "Ignoring that the model assumes all output is sold at one price."]),
         ]),
    dict(topic="motivation-leadership", title="An annotated 20-mark answer",
         intro="20-mark questions need <b>developed chains of reasoning on both sides</b> and a <b>judgement that depends on the context</b>.",
         blocks=[
             ("essay", "Evaluate whether financial incentives are the most effective way for a large retailer to motivate its shop-floor staff. [20]", [
                 ("Financial incentives such as piece rate, commission and bonuses link pay to performance. Taylor's scientific management assumes workers are motivated mainly by money, so commission on sales should lead staff to work harder, increasing sales per employee and revenue for the retailer.",
                  "<b>Knowledge + application:</b> theory linked to the specific context (shop-floor retail)."),
                 ("This may work in retail because sales are measurable. If commission raises sales by 5% while wages rise by 2%, labour productivity and profit margins improve. However, commission can cause pressure selling, damaging customer service and the brand, which matters for a retailer competing on experience.",
                  "<b>Analysis:</b> a developed chain of reasoning (cause → effect → consequence for the firm), then a limitation in context."),
                 ("Herzberg would argue pay is a hygiene factor: it prevents dissatisfaction but does not motivate in the long run. Non-financial methods such as job enrichment, empowerment and team working target his motivators (recognition, responsibility). They also suit Maslow's higher needs, which matter more for staff whose basic needs are met.",
                  "<b>Counter-argument</b> using a second theory, applied to the question rather than described."),
                 ("Non-financial methods have costs and limits: training for empowerment takes time, and for low-paid shop-floor staff financial security may still be the priority, so Maslow suggests money matters more for them than for managers.",
                  "<b>Evaluation within the paragraph:</b> weighing, not just listing."),
                 ("Overall, financial incentives are effective for short-term, measurable targets, but are not the most effective on their own. The best approach depends on pay levels, the retailer's positioning and its labour turnover; a combination of a fair basic wage, team-based bonuses and non-financial motivators is likely to work best for a large retailer.",
                  "<b>Judgement:</b> answers the question, uses “it depends on” with specific factors, and proposes a supported conclusion."),
             ], "Level 4 (17–20): accurate knowledge, well-developed chains of reasoning, balanced evaluation and a fully supported judgement that recognises the significance of the context."),
             ("pitfalls", ["Describing Maslow or Herzberg with no link to the business in the question.", "One-sided answers.", "A conclusion that repeats points instead of judging."]),
         ]),
    dict(topic="the-market", title="Price elasticity of demand: calculate and use it",
         intro="Elasticity questions reward linking the <b>number</b> to a <b>pricing decision and revenue</b>.",
         blocks=[
             ("steps", [
                 ("Formula", "PED = % change in quantity demanded ÷ % change in price."),
                 ("Worked", "Price rises from £20 to £22 (+10%); sales fall from 5,000 to 4,600 (−8%). PED = −8 ÷ 10 = <b>−0.8</b>: price inelastic."),
                 ("Revenue", "Before: 20 × 5,000 = £100,000. After: 22 × 4,600 = £101,200: revenue rises, as expected when demand is inelastic."),
                 ("YED", "Income elasticity = % change in quantity demanded ÷ % change in income. Positive: normal good; negative: inferior good; above +1: luxury."),
             ]),
             ("table", ["PED value", "Description", "Price rise effect on revenue"], [
                 ["0 to −1", "Inelastic", "Revenue rises"], ["−1", "Unitary", "Revenue unchanged"], ["Below −1", "Elastic", "Revenue falls"],
             ]),
             ("pitfalls", ["Dividing price change by quantity change.", "Forgetting the negative sign or what it means.", "Assuming PED is constant at all prices and over time."]),
         ]),
]
