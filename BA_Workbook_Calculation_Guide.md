# Business Analyst Assessment — Workbook Calculation Guide

This document explains how every answer in `BA_Data_Assessment_UditaDas.xlsx` is calculated: which sheet, which columns, which formulas, and which source fields they pull from.

---

## Workbook Structure Overview

| Sheet | Purpose |
|-------|---------|
| **Raw_Source** | Full transaction data + helper/flag columns (AF–AR) |
| **Q1 – Total** | Distinct orders, units, gross sales |
| **Q2 – Monthly** | Monthly sales, MoM changes |
| **Q3 – Trend** | Linear trend, R², p-value |
| **Q4 – Brand Sales** | Brand ranking, 80% contribution |
| **Q5 – Brand Metrics** | ASP, avg units/order, return rates (with/without 100-unit filter) |
| **Q6 – Garment** | Garment return rates (≥100 units) |
| **Q7 – Insights** | Ranked additional insights |
| **Q8 – Returns** | Account & state return rates |
| **Q9 – Price Bands** | Net-proceeds ratio by unit-price band |
| **Q10 – Loss Lines** | Negative Product Net Sales analysis |
| **Q11 – Advertising** | Cherokee Workwear ad-budget recommendation |
| **Q12 – Bonus** | Target-margin pricing (requires COGS input) |
| **Assumptions & Decisions** | Definitions, judgment calls, STATE lookup table |

---

## Raw_Source — Helper / Flag Columns

All answer sheets rely on these pre-calculated helper columns (row 2 formulas are copied down to row 7689).

| Col | Header | Formula (row 2) | Meaning |
|-----|--------|-----------------|---------|
| **AF** | Order Flag | `=--($A2="Order")` | 1 if Transaction Type = "Order", else 0 |
| **AG** | Refund Flag | `=--($A2="Refund")` | 1 if Transaction Type = "Refund", else 0 |
| **AH** | First Order ID Flag | `=IF(AND($A2="Order",COUNTIFS($B$2:$B2,$B2,$A$2:$A2,"Order")=1),1,0)` | 1 on the first Order row of each distinct Order ID (used for distinct-order count) |
| **AI** | Order Units | `=IF($A2="Order",$D2,0)` | UNIT QTY only for Order rows |
| **AJ** | Refund Units | `=IF($A2="Refund",$D2,0)` | UNIT QTY only for Refund rows |
| **AK** | Order Gross Sales | `=IF($A2="Order",$I2,0)` | Product Gross Sales only for Order rows |
| **AL** | Refund Gross Sales | `=IF($A2="Refund",$I2,0)` | Product Gross Sales only for Refund rows |
| **AM** | Order Net Sales | `=IF($A2="Order",$V2,0)` | Product Net Sales only for Order rows |
| **AN** | Refund Net Sales | `=IF($A2="Refund",$V2,0)` | Product Net Sales only for Refund rows |
| **AO** | Unit Selling Price | `=IFERROR($I2/$D2,0)` | Product Gross Sales ÷ UNIT QTY (effective unit price) |
| **AP** | Loss-Making Order Line Flag | `=IF(AND($A2="Order",$V2<0),1,0)` | 1 when an Order row has Product Net Sales < 0 |
| **AQ** | Normalized State | `=IF($G2="","Unknown",IFERROR(VLOOKUP(TRIM($G2),'Assumptions & Decisions'!$A$26:$B$131,2,FALSE()),"Unmapped / non-US"))` | Maps raw STATE (col G) to a clean US-state name via the lookup table on Assumptions sheet |
| **AR** | First Brand-Order Flag | `=IF(AND($A2="Order",COUNTIFS($B$2:$B2,$B2,$AB$2:$AB2,$AB2,$A$2:$A2,"Order")=1),1,0)` | 1 on the first Order row of each distinct Order-ID × Brand combination (used for distinct brand-order counts) |

**Key source columns used everywhere:**

- `A` – Transaction Type  
- `B` – Order ID's  
- `D` – UNIT QTY  
- `I` – Product Gross Sales  
- `V` – Product Net Sales  
- `X` – Month  
- `AB` – Brand  
- `AD` – Garment  
- `G` – STATE (raw)

---

## Q1 – Total

| Cell | Label | Formula | Calculation logic |
|------|-------|---------|-------------------|
| **B5** | Distinct order count | `=SUM(Raw_Source!$AH$2:$AH$7689)` | Sum of First Order ID Flag → counts each Order ID once |
| **B6** | Units sold | `=SUM(Raw_Source!AI2:AI7689)` | Sum of Order Units (UNIT QTY on Order rows only) |
| **B7** | Gross sales | `=SUM(Raw_Source!$AK$2:$AK$7689)` | Sum of Order Gross Sales (Product Gross Sales on Order rows) |
| **B8** | Refund units | `=SUM(Raw_Source!$AJ$2:$AJ$7689)` | Sum of Refund Units |
| **B9** | Refund gross sales | `=SUM(Raw_Source!$AL$2:$AL$7689)` | Sum of Refund Gross Sales |

**Leadership recommendation (C10):** Present distinct orders, units, gross sales **and** the return rate together so scale and return exposure are both visible without mixing order-lines with orders.

---

## Q2 – Monthly

Header row: Month | Order Lines | Units Sold | Gross Sales | MoM Change ($) | MoM Change (%) | Month No.

For each month (e.g. January = row 3):

| Column | Formula pattern | Source |
|--------|-----------------|--------|
| **B** (Order Lines) | `=COUNTIFS(Raw_Source!$X$2:$X$7689,$A3,Raw_Source!$AF$2:$AF$7689,1)` | Count Order-flagged rows whose Month = month name |
| **C** (Units Sold) | `=SUMIFS(Raw_Source!$AI$2:$AI$7689,Raw_Source!$X$2:$X$7689,$A3)` | Sum Order Units for that month |
| **D** (Gross Sales) | `=SUMIFS(Raw_Source!$AK$2:$AK$7689,Raw_Source!$X$2:$X$7689,$A3)` | Sum Order Gross Sales for that month |
| **E** (MoM $) | `=D4-D3` (from Feb onward) | Current month Gross Sales − previous month |
| **F** (MoM %) | `=IFERROR(D4/D3-1,0)` | Relative change |
| **G** (Month No.) | Hard-coded 1–12 | Used by Q3 regression |

**Summary answers (rows 16–19):**

- Highest gross sales month → `=INDEX(A3:A14,MATCH(MAX(D3:D14),D3:D14,0))` → **December**
- Lowest → `=INDEX(...,MATCH(MIN(...)))` → **May**
- Largest MoM increase → `=INDEX(A4:A14,MATCH(MAX(E4:E14),E4:E14,0))` → **June**
- Largest MoM decrease → `=INDEX(...,MATCH(MIN(...)))` → **July**

---

## Q3 – Trend

| Cell | Metric | Formula | Interpretation |
|------|--------|---------|----------------|
| **B2** | Linear trend ($ / month) | `=SLOPE('Q2 - Monthly'!D3:D14,'Q2 - Monthly'!G3:G14)` | Ordinary-least-squares slope of monthly Gross Sales vs Month No. |
| **B3** | Trend rate | `=B2/AVERAGE('Q2 - Monthly'!D3:D14)` | Slope as % of average monthly sales |
| **B4** | R-squared | `=RSQ('Q2 - Monthly'!D3:D14,'Q2 - Monthly'!G3:G14)` | Share of variance explained by the straight line |
| **B5** | Slope p-value | `=TDIST(ABS(B2/STEYX(...)*SQRT(DEVSQ(...))),10,2)` | Two-tailed p-value for the slope (df = 10) |

**Conclusion:** Slight upward trend, but low confidence (only 12 points, low R² ≈ 0.11, p ≈ 0.29).

---

## Q4 – Brand Sales

Brands are listed in descending order of Gross Sales (Cherokee Workwear first).

| Column | Formula pattern | Meaning |
|--------|-----------------|---------|
| **B** Order Lines | `=COUNTIFS(Raw_Source!$AB$2:$AB$7689,$A3,Raw_Source!$AF$2:$AF$7689,1)` | Order-flagged rows for that Brand |
| **C** Units Sold | `=SUMIFS(Raw_Source!$AI$2:$AI$7689,Raw_Source!$AB$2:$AB$7689,$A3)` | Order Units by Brand |
| **D** Gross Sales | `=SUMIFS(Raw_Source!$AK$2:$AK$7689,Raw_Source!$AB$2:$AB$7689,$A3)` | Order Gross Sales by Brand |
| **E** Sales Share | `=IFERROR(D3/SUM($D$3:$D$13),0)` | Brand Gross Sales ÷ total Gross Sales |
| **F** Cumulative Share | `=SUM($E$3:E3)` | Running sum of Sales Share |
| **G** Distinct Brand Orders | `=SUMIFS(Raw_Source!$AR$2:$AR$7689,Raw_Source!$AB$2:$AB$7689,$A3)` | First Brand-Order Flag sum |
| **H** Avg Units / Order | `=IFERROR(C3/G3,0)` | Units ÷ distinct brand-orders |
| **I** ASP | `=IFERROR(D3/C3,0)` | Gross Sales ÷ Units |
| **J** Refund Units | `=SUMIFS(Raw_Source!$AJ$2:$AJ$7689,...)` | Refund Units by Brand |
| **K** Return Rate | `=IFERROR(J3/C3,0)` | Refund Units ÷ Order Units |
| **L** Loss Lines | `=SUMIFS(Raw_Source!$AP$2:$AP$7689,...)` | Loss-Making Order Line Flag sum |
| **M** Loss-line Share | `=IFERROR(L3/B3,0)` | Loss lines ÷ Order Lines |

**Answers:**

- Brand with most units → `INDEX/MATCH` on column C → **Cherokee Workwear**
- Brand with highest gross sales → same on column D → **Cherokee Workwear**
- Brands needed for 80% sales → `=MATCH(80%,F3:F13,1)+1` → **4**

---

## Q5 – Brand Metrics

Same brand table as Q4, plus two extra columns that apply a **≥100 units** filter:

| Column | Formula | Purpose |
|--------|---------|---------|
| **N** ASP (≥100 units) | `=IF(C3>=100,I3,"")` | Blank if Units Sold < 100 |
| **O** Avg units/order (≥100 units) | `=IF(C3>=100,H3,"")` | Same filter |

**Highest / lowest answers (rows 24–31):**

- Highest ASP (all) → Anywear  
- Lowest ASP (all) → Stat Medical Wear  
- Highest ASP (≥100) → Med Couture  
- Lowest ASP (≥100) → Cherokee  
- Highest Avg Units/Order (all) → Soulful Scrubs  
- Lowest Avg Units/Order (all) → Anywear  
- Highest Avg Units/Order (≥100) → Cherokee Workwear  
- Lowest Avg Units/Order (≥100) → Med Couture  

**Gross Margin %** is explicitly marked “Not calculable – COGS missing”.

---

## Q6 – Garment

| Column | Formula | Source |
|--------|---------|--------|
| **B** Order Units | `=SUMIFS(Raw_Source!$AI$2:$AI$7689,Raw_Source!$AD$2:$AD$7689,$A3)` | Order Units by Garment |
| **C** Refund Units | `=SUMIFS(Raw_Source!$AJ$2:$AJ$7689,Raw_Source!$AD$2:$AD$7689,$A3)` | Refund Units by Garment |
| **D** Return Rate | `=IFERROR(C3/B3,0)` | Refund ÷ Order Units |
| **E** Gross Margin % | Text: “Not calculable – COGS missing” | — |
| **F** Return Rate (≥100 units) | `=IF(B3>=100,D3,"")` | Only shown when Order Units ≥ 100 |

**Answers:**

- Highest return rate (≥100) → **Lab Coat**
- Lowest return rate (≥100) → **Hats**

---

## Q7 – Insights

Three ranked insights (dollar-scale ranking):

| Rank | Insight construction | Recommended action | Extra data needed |
|------|----------------------|--------------------|-------------------|
| 1 | `"Refund gross sales exposure: "&TEXT(SUM(Raw_Source!$AL$2:$AL$7689),"$#,##0")` | Analyse return drivers by SKU/brand/reason | Return reason, condition, original-order linkage |
| 2 | Under-$20 band gross-to-net difference (references cells that appear to be residual from an earlier layout) | Review fees/discounts on low-price items | COGS, fee detail, promotion attribution |
| 3 | Negative Product Net Sales magnitude & count | Review repeated negative lines | SKU cost, fee reason codes |

---

## Q8 – Returns

| Cell | Metric | Formula |
|------|--------|---------|
| **B2** | Account return rate | `=SUM(Raw_Source!$AJ$2:$AJ$7689)/SUM(Raw_Source!$AI$2:$AI$7689)` → Refund Units ÷ Order Units |
| **B3** | Brand with highest return rate | `=INDEX('Q5 - Brand Metrics'!A3:A13,MATCH(MAX('Q5 - Brand Metrics'!K3:K13),...))` → **Med Couture** |

**State table (rows 7+):**

| Column | Formula | Source |
|--------|---------|--------|
| **B** Order Units | `=SUMIFS(Raw_Source!$AI$2:$AI$7689,Raw_Source!$AQ$2:$AQ$7689,$A7)` | Uses **Normalized State** (col AQ) |
| **C** Refund Units | `=SUMIFS(Raw_Source!$AJ$2:$AJ$7689,Raw_Source!$AQ$2:$AQ$7689,$A7)` | Same |
| **D** Return Rate | `=IFERROR(C7/B7,0)` | |
| **E** Return Rate (≥100 units) | `=IF(B7>=100,D7,"")` | |

**Answers:**

- State with most returns → **California** (highest Refund Units)
- Highest return rate (≥100 units) → **California**

Unmapped / non-US values are excluded from rankings via the Normalized State lookup.

---

## Q9 – Price Bands

Unit price is taken from helper column **AO** (Unit Selling Price = Product Gross Sales ÷ UNIT QTY).

| Band | Order Lines | Units | Gross Sales | Product Net Sales | Net proceeds ratio |
|------|-------------|-------|-------------|-------------------|--------------------|
| Under $20 | `COUNTIFS(AF=1, AO≥0, AO<20)` | `SUMIFS(AI, AO≥0, AO<20)` | `SUMIFS(AK, …)` | `SUMIFS(AM, …)` | E / D |
| $20–$29.99 | same pattern with 20 ≤ AO < 30 | | | | |
| $30–$39.99 | 30 ≤ AO < 40 | | | | |
| $40 and over | AO ≥ 40 | | | | |

**Interpretation:** Net-proceeds ratio rises with price band. This is **not** gross margin (COGS unavailable).

---

## Q10 – Loss Lines

| Cell | Metric | Formula |
|------|--------|---------|
| **B2** | Order lines with negative Product Net Sales | `=SUM(Raw_Source!$AP$2:$AP$7689)` → sum of Loss-Making Order Line Flag |
| **B3** | Total dollar loss | `=-SUMIFS(Raw_Source!$AM$2:$AM$7689,Raw_Source!$AM$2:$AM$7689,"<0")` → absolute value of negative Order Net Sales |

**Brand table:**

| Column | Formula |
|--------|---------|
| **B** Order Units | `=SUMIFS(AI, Brand=…)` |
| **C** Order Lines | `=COUNTIFS(Brand=…, AF=1)` |
| **D** Loss Lines | `=SUMIFS(AP, Brand=…)` |
| **E** Loss-line Share | `=IFERROR(D/C,0)` |
| **F** Loss-line Share (≥100 units) | `=IF(B≥100,E,"")` |

Highest loss-line share (≥100 units) → **Cherokee**.

**Worth fixing?** Yes, selectively — total loss is small relative to gross sales.

---

## Q11 – Advertising

All figures are cross-sheet references:

| Cell | Value source |
|------|--------------|
| B2 Cherokee Workwear gross sales | `='Q4 - Brand Sales'!D3` |
| B3 Units | `='Q4 - Brand Sales'!C3` |
| B4 Share of account gross sales | `='Q4 - Brand Sales'!E3` |
| B5 Return rate | `='Q5 - Brand Metrics'!K3` |

**Recommendation:** Do **not** double the budget from this data alone. Run a controlled test.

**Strongest counter-argument:** It is the largest brand by sales & units and has a below-average return rate — that supports testing incremental spend.

**Additional data needed:** Ad spend, ROAS/ACOS, organic vs paid split, COGS/contribution margin, inventory, incrementality.

---

## Q12 – Bonus (Target-margin pricing)

| Cell | Content |
|------|---------|
| B2 | Top brand name (Cherokee Workwear) |
| B3 | Current ASP (linked from Q4/Q5) |
| B4 | **COGS per unit input** (yellow input cell — currently blank) |

For each target margin (60 % … 80 %):

| Column | Formula | Logic |
|--------|---------|-------|
| **B** Minimum Unit Price | `=$B$4/(1-A7)` | COGS ÷ (1 − target margin) |
| **C** Units already ≥ that price | `=SUMIFS(AI, Brand=Top, AO≥MinPrice)` | |
| **D** Share of Top Brand units | C ÷ total Top-Brand units | |
| **E** Break-even volume decline | `=1-($B$3-$B$4)/(B7-$B$4)` | 1 − (current GP per unit) / (new GP per unit) |

Until a valid COGS is entered in B4 every calculated cell shows “Enter COGS”.

**Assumptions stated on the sheet:** constant unit COGS; ignores fees, discounts, mix and demand elasticity.

---

## Assumptions & Decisions Sheet

Contains:

1. A definition table for every judgment call (what counts as an “order”, how return rate is defined, why a 100-unit minimum is applied, why gross margin cannot be calculated, etc.).
2. The **STATE standardization lookup** (raw value → normalized US state) used by the VLOOKUP in Raw_Source column AQ.

---

## Data-flow Summary

```
Raw_Source (A–AE = original columns)
        │
        ▼  helper formulas (AF–AR)
Raw_Source flags & metrics
        │
        ├──► Q1 (SUM of flags)
        ├──► Q2 (SUMIFS / COUNTIFS by Month)
        │         └──► Q3 (SLOPE / RSQ / TDIST on Q2 results)
        ├──► Q4 / Q5 (SUMIFS by Brand)
        ├──► Q6 (SUMIFS by Garment)
        ├──► Q8 (SUMIFS by Normalized State)
        ├──► Q9 (SUMIFS by Unit Selling Price band)
        ├──► Q10 (SUM of Loss flag + SUMIFS by Brand)
        ├──► Q11 (references Q4 & Q5)
        └──► Q12 (needs COGS input + SUMIFS on Unit Selling Price)
```

All numeric answers remain live Excel formulas; nothing is pasted as a static value. Changing any source row or helper formula will cascade through the answer sheets automatically.
