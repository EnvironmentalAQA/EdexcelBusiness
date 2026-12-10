"""Standard economics diagrams for notes, questions and mark schemes (gen.model.D, coordinates 0-10).
Each function returns a D; `cap` sets the caption."""
from gen.model import D


def _line(a, b):
    return [a, b]


def _u(xmin, ymin, k, x0=0.8, x1=9.6, n=40, cap=9.6):
    """U-shaped cost curve y = ymin + k (x - xmin)^2, clipped at the top of the axes."""
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = ymin + k * (x - xmin) ** 2
        if y <= cap:
            pts.append((round(x, 3), round(y, 3)))
    return pts


def demand_shift(right=True, cap="Figure: an increase in demand"):
    d0, d1 = [(1, 9), (8, 2)], ([(2.5, 9.5), (9.5, 2.5)] if right else [(0.5, 7.5), (6.5, 1.5)])
    e1 = (6, 6) if right else (4, 4)
    return D("Quantity", "Price", [("S", [(1.5, 1.5), (9, 9)], "-"), ("D", d0, "-"), ("D1", d1, "--")],
             guides=[(5, 5), e1], xt={5: "Q", e1[0]: "Q1"}, yt={5: "P", e1[1]: "P1"},
             arrows=[((6.2, 3.8), (7.3, 4.6))] if right else [((6.4, 3.6), (5.4, 2.8))], caption=cap)


def supply_shift(left=True, cap="Figure: a decrease in supply"):
    s1 = [(0.5, 3), (7, 9.5)] if left else [(2.5, 0.5), (9.5, 7.5)]
    e1 = (4, 6) if left else (6, 4)
    return D("Quantity", "Price", [("D", [(1, 9), (9, 1)], "-"), ("S", [(1.5, 1.5), (9, 9)], "-"), ("S1", s1, "--")],
             guides=[(5, 5), e1], xt={5: "Q", e1[0]: "Q1"}, yt={5: "P", e1[1]: "P1"},
             arrows=[((7.2, 7.2), (6.0, 8.0))] if left else [((7.2, 7.2), (8.2, 6.4))], caption=cap)



def lrac(cap="Figure: long-run average cost – economies and diseconomies of scale"):
    return D("Output", "Average cost", [("LRAC", _u(5, 3.5, 0.17, x0=0.6, x1=9.6), "-")], guides=[(5, 3.5)], xt={5: "MES"},
             notes=[(2.2, 3.3, "economies"), (8, 3.3, "diseconomies")], caption=cap)


def break_even(cap="Figure: a break-even chart"):
    # FC 3, TC = 3 + 0.5x, TR = 0.9x -> BE at x = 7.5
    return D("Output (units)", "Costs and revenue (£)", [("Total revenue", [(0, 0), (10, 9)], "-"), ("Total costs", [(0, 3), (10, 8)], "-"),
                                                          ("Fixed costs", [(0, 3), (10, 3)], "--")],
             guides=[(7.5, 6.75)], xt={7.5: "BE output"}, notes=[(3.3, 2.0, "loss"), (9.2, 7.2, "profit")],
             caption=cap)


def plc(cap="Figure: the product life cycle with an extension strategy"):
    import math
    pts = [(x / 10, round(8 / (1 + math.exp(-(x / 10 - 3.6) * 1.6)) - (0.45 * (x / 10 - 6.2) ** 2 if x > 62 else 0), 3)) for x in range(3, 96)]
    ext = [(6.6, 7.7), (7.4, 8.3), (8.2, 8.5), (9.0, 8.2)]
    return D("Time", "Sales", [("", pts, "-"), ("Extension", ext, "--")],
             notes=[(1, 9.4, "Intro"), (3.3, 9.4, "Growth"), (5.6, 9.4, "Maturity"), (8.1, 9.4, "Decline")], caption=cap)


def stock_control(cap="Figure: a stock control diagram"):
    saw = [(0, 8), (3, 2), (3, 8), (6, 2), (6, 8), (9, 2), (9, 8)]
    return D("Time (weeks)", "Stock (units)", [("", saw, "-"), ("re-order", [(0, 4), (9, 4)], "--"), ("buffer", [(0, 2), (9, 2)], "--")],
             notes=[(4.5, 0.9, "lead time = 1 week"), (4.5, 9.0, "maximum stock")], caption=cap)


def market_map(cap="Figure: a market map (price against quality)"):
    return D("Low quality ← → High quality", "Low price ← → High price", [("", [(5, 0.3), (5, 9.7)], "--"), ("", [(0.3, 5), (9.7, 5)], "--")],
             notes=[(7.6, 8.4, "Premium brand"), (2.3, 2.0, "Discount brand"), (7.6, 2.0, "Gap? (high quality, low price)"), (3.0, 7.0, "Rival A")],
             caption=cap, size=(4.2, 3.6))


def boston(cap="Figure: the Boston matrix"):
    return D("Market share (high ← → low)", "Market growth (low ← → high)", [("", [(5, 0.3), (5, 9.7)], "-"), ("", [(0.3, 5), (9.7, 5)], "-")],
             notes=[(2.5, 7.6, "Star"), (7.5, 7.6, "Question mark"), (2.5, 2.6, "Cash cow"), (7.5, 2.6, "Dog")], caption=cap, size=(4.0, 3.4))


def ansoff(cap="Figure: Ansoff's matrix"):
    return D("Products (existing ← → new)", "Markets (existing ← → new)", [("", [(5, 0.3), (5, 9.7)], "-"), ("", [(0.3, 5), (9.7, 5)], "-")],
             notes=[(2.5, 2.6, "Market penetration"), (7.5, 2.6, "Product development"), (2.5, 7.6, "Market development"), (7.5, 7.6, "Diversification")],
             caption=cap, size=(4.0, 3.4))


def porter_generic(cap="Figure: Porter's strategic matrix"):
    return D("Source of advantage (low cost ← → differentiation)", "Scope (narrow ← → broad)", [("", [(5, 0.3), (5, 9.7)], "-"), ("", [(0.3, 5), (9.7, 5)], "-")],
             notes=[(2.5, 7.6, "Cost leadership"), (7.5, 7.6, "Differentiation"), (2.5, 2.6, "Cost focus"), (7.5, 2.6, "Differentiation focus")],
             caption=cap, size=(4.0, 3.4))


def ped_slopes(cap="Figure: price elastic (De) and price inelastic (Di) demand"):
    return D("Quantity", "Price", [("De", [(1, 6), (9, 4)], "-"), ("Di", [(4, 9.5), (6, 0.5)], "-")], guides=[(5, 5)], xt={5: "Q"}, yt={5: "P"}, caption=cap)


def stakeholder_map(cap="Figure: Mendelow's stakeholder map"):
    return D("Interest (low ← → high)", "Power (low ← → high)", [("", [(5, 0.3), (5, 9.7)], "-"), ("", [(0.3, 5), (9.7, 5)], "-")],
             notes=[(2.5, 7.6, "Keep satisfied"), (7.5, 7.6, "Manage closely"), (2.5, 2.6, "Monitor"), (7.5, 2.6, "Keep informed")], caption=cap, size=(4.0, 3.4))


def decision_tree(cap="Figure: a decision tree (£000)"):
    return D("", "", [("", [(0.8, 5), (3, 7.5)], "-"), ("", [(0.8, 5), (3, 2.5)], "-"), ("", [(3, 7.5), (6.5, 9)], "-"), ("", [(3, 7.5), (6.5, 6)], "-"),
                      ("", [(3, 2.5), (6.5, 2.5)], "-")],
             notes=[(0.6, 5.6, "■"), (3.1, 8.1, "●"), (1.0, 7.0, "Launch (cost 100)"), (1.4, 3.2, "Do not launch"), (5.0, 9.4, "Success 0.6: 400"),
                    (5.0, 5.3, "Failure 0.4: 50"), (5.0, 3.0, "0")], caption=cap, size=(4.4, 3.0))
