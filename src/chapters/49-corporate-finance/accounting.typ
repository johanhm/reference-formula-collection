#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("BUSINESS, PEOPLE & SAFETY", "Accounting & Company Health", "49A", "Three statements · return · ratios · break-even · cash cycle")
#sheet(
  wide-card("49A-01", "How the three financial statements connect", rows: 2,
    [$ "assets" = "liabilities" + "equity", quad Delta "equity" = "profit" - "dividend" $],
    [Profit is not cash: a sale counts when delivered, cash when paid. Investment is cash out today but becomes cost (depreciation) over the years of use. A growing company can be profitable and still run out of cash.],
    [One small example company, in thousand EUR. Solid arrows: profit and cash flow into the closing balance. Dashed: investment.]),
  fig-card("49A-02", "Return on equity (DuPont)",
    [$ "ROE" = "profit"/"sales" dot.op "sales"/"assets" dot.op "assets"/"equity" $],
    [Shows where the return comes from: good prices, fast use of capital, or borrowed money. Closing values used here; averages of the year are better. $"ROCE" = "EBIT"\/("equity" + "debt")$ compares firms with different loans.],
    [Same company as above.]),
  fig-card("49A-03", "Health check ratios",
    [$ "EBITDA" = "EBIT" + "depreciation and amortization" $],
    [EBITDA is a rough measure of operating cash before investment. Limits are rules of thumb: compare with the same industry and over several years. Example uses customer bills of 90 within the 225.],
    [Five questions to ask any balance sheet.]),
  fig-card("49A-04", "Break-even point",
    [$ Q_"BE" = F/(p - v), quad "margin of safety" = (Q - Q_"BE")/Q $],
    [Fixed cost $F$, price $p$ and variable cost $v$ per unit; $p - v$ is the contribution margin. Below $Q_"BE"$ each extra unit still helps to cover $F$. High fixed cost means high risk and high reward.],
    [Price 50 EUR, variable cost 30 EUR, fixed cost 400 000 EUR.]),
  fig-card("49A-05", "Cash conversion cycle",
    [$ "CCC" = "stock days" + "customer days" - "supplier days" $],
    [$"stock days" = 365 dot.op "stock"\/"cost of goods"$; customer and supplier days use unpaid bills over yearly sales or purchases. Each day costs capital. Less stock and earlier payment free cash without selling more.],
    [The company must finance the gray gap.]),
)
#page-footer([Simplified layout; reporting follows national rules or the International Financial Reporting Standards (IFRS). Return on projects: see 49B.])
