# Volatility Indices: VIX, GVZ, and OVX -- Reference Report

**Date:** June 15, 2026

---

## 1. VIX -- Cboe Volatility Index

### 1.1 Full Name
**Cboe Volatility Index (VIX)**. Originally launched as the "CBOE Market Volatility Index."

### 1.2 What It Measures
The VIX is a measure of the market's expectation of **30-day forward-looking volatility** of the U.S. equity market. It estimates the expected annualized change (standard deviation) of the S&P 500 Index over the subsequent 30 calendar days, as conveyed by S&P 500 Index option prices. It is often referred to colloquially as the "fear index" or "fear gauge."

Mathematically, the VIX represents the square root of the risk-neutral expected variance of the S&P 500 over the next 30 days, expressed as an annualized percentage. It can be interpreted as the square root of the implied volatility of a 30-day variance swap on the S&P 500.

### 1.3 Financial Products / Instruments Used in Calculation
The VIX is calculated from **real-time prices of S&P 500 Index (SPX) options** -- specifically, a weighted portfolio of out-of-the-money (OTM) SPX puts and calls across a wide range of strike prices. The calculation uses two sets of option expirations:
- **Near-term options:** the closest expiration with more than 23 days remaining
- **Next-term options:** the next expiration with fewer than 37 days remaining

These two expiration dates bracket a 30-day period. The calculation also uses risk-free interest rates derived from U.S. Treasury bill yields. The weight of each option is proportional to the inverse square of its strike price (1/K^2). Options with zero bid prices are excluded, as are options beyond two consecutive zero bids.

### 1.4 Institution / Exchange That Publishes It
**Cboe Global Markets** (formerly the Chicago Board Options Exchange, CBOE). Cboe calculates and disseminates the VIX in real time during U.S. trading hours.

### 1.5 Introduction Date
- **January 19, 1993**: CBOE held a press conference launching real-time reporting of the VIX. The original methodology was based on **at-the-money S&P 100 Index (OEX) options**, developed by Professor Robert E. Whaley of Duke University.
- **2003**: CBOE, in collaboration with Goldman Sachs, substantially revised the methodology. The updated VIX switched the underlying from the S&P 100 (OEX) to the **S&P 500 (SPX)**, and adopted the model-free variance-swap approach (using a weighted portfolio of OTM options across all strikes) that remains in use today. The original 1993-vintage index was renamed **VXO**.
- March 26, 2004: VIX futures began trading on the CBOE Futures Exchange (CFE).
- February 24, 2006: VIX options began trading.

### Sources
- Cboe VIX product page: https://www.cboe.com/tradable_products/vix/
- Cboe VIX dashboard description: "The Cboe Volatility Index (VIX) is based on real-time prices of options on the S&P 500 Index (SPX) and is designed to reflect investors' consensus view of future (30-day) expected stock market volatility."
- Cboe Volatility Index Methodology white paper (2025): https://cdn.cboe.com/api/global/us_indices/governance/Volatility_Index_Methodology_Selected_Broad_Based_Index_Equity_and_ETF_Volatility_Indices.pdf
- Wikipedia: "VIX" -- https://en.wikipedia.org/wiki/VIX

---

## 2. GVZ -- Cboe Gold ETF Volatility Index

### 2.1 Full Name
**Cboe Gold ETF Volatility Index (GVZ)**.

### 2.2 What It Measures
The GVZ is an estimate of the **expected 30-day volatility of returns** on the **SPDR Gold Shares ETF (GLD)**. It applies the same VIX-style methodology to the gold market: it measures the market's consensus expectation of how volatile gold prices (as proxied by GLD) will be over the next 30 calendar days, expressed as an annualized percentage.

### 2.3 Financial Products / Instruments Used in Calculation
The GVZ is calculated from **real-time prices of options on the SPDR Gold Shares ETF (GLD)**. Specifically, it uses:
- **PM-settled GLD option contracts** expiring on the **third Friday** of the month
- Near-term and next-term expirations that bracket a 30-day period
- Options with fewer than 7 days to expiration are excluded from the calculation
- The same VIX methodology (time-weighted sum of OTM option mid-quote values, weighted by 1/K^2, annualized, square root) is applied

### 2.4 Institution / Exchange That Publishes It
**Cboe Global Markets** (Cboe Exchange, Inc.). The GVZ is part of the Cboe Global Indices suite.

### 2.5 Introduction Date
The earliest available data point in the Cboe historical data file for GVZ is **September 18, 2009**. Both GVZ and OVX were launched simultaneously as part of Cboe's expansion of its volatility index franchise to commodity ETFs. The GVZ is calculated with historical data back to that date.

### Sources
- Cboe GVZ dashboard: https://www.cboe.com/us/indices/dashboard/gvz/
- Cboe GVZ dashboard description: "The Cboe Gold ETF Volatility Index (GVZ) is an estimate of the expected 30-day volatility of returns on the SPDR Gold Shares ETF (GLD). Like the Cboe VIX Index, GVZ is calculated by interpolating between two time-weighted sums of option mid-quote values -- in this case, options on GLD."
- Cboe Volatility Index Methodology white paper (2025), Section 2.1: "GVZ -- 30 days -- PM-settled GLD option contracts expiring on the third Friday of the month -- Series excluded if Days to Expiration is Less than 7 Days"
- Cboe GVZ historical data: https://cdn.cboe.com/api/global/us_indices/daily_prices/GVZ_History.csv (earliest record: 09/18/2009)

---

## 3. OVX -- Cboe Crude Oil ETF Volatility Index

### 3.1 Full Name
**Cboe Crude Oil ETF Volatility Index (OVX)**.

### 3.2 What It Measures
The OVX is an estimate of the **expected 30-day volatility of crude oil** as priced by the **United States Oil Fund (USO)**. It measures the market's consensus expectation of how volatile crude oil prices (as proxied by USO) will be over the next 30 calendar days, expressed as an annualized percentage.

### 3.3 Financial Products / Instruments Used in Calculation
The OVX is calculated from **real-time prices of options on the United States Oil Fund ETF (USO)**. Specifically, it uses:
- **PM-settled USO option contracts** expiring on the **third Friday** of the month
- Near-term and next-term expirations that bracket a 30-day period
- Options with fewer than 7 days to expiration are excluded from the calculation
- The same VIX methodology (time-weighted sum of OTM option mid-quote values, weighted by 1/K^2, annualized, square root) is applied

### 3.4 Institution / Exchange That Publishes It
**Cboe Global Markets** (Cboe Exchange, Inc.). The OVX is part of the Cboe Global Indices suite.

### 3.5 Introduction Date
The earliest available data point in the Cboe historical data file for OVX is **September 18, 2009**. Both OVX and GVZ were launched simultaneously as part of Cboe's expansion of its volatility index franchise to commodity ETFs. The OVX is calculated with historical data back to that date.

### Sources
- Cboe OVX dashboard: https://www.cboe.com/us/indices/dashboard/ovx/
- Cboe OVX dashboard description: "The Cboe Crude Oil ETF Volatility Index (OVX) is an estimate of the expected 30-day volatility of crude oil as priced by the United States Oil Fund (USO). Like the Cboe VIX Index, OVX is calculated by interpolating between two time-weighted sums of option mid-quote values -- in this case, options on the USO ETF."
- Cboe Volatility Index Methodology white paper (2025), Section 2.1: "OVX -- 30 days -- PM-settled USO option contracts expiring on the third Friday of the month -- Series excluded if Days to Expiration is Less than 7 Days"
- Cboe OVX historical data: https://cdn.cboe.com/api/global/us_indices/daily_prices/OVX_History.csv (earliest record: 09/18/2009)

---

## Summary Table

| Property | VIX | GVZ | OVX |
|---|---|---|---|
| **Full Name** | Cboe Volatility Index | Cboe Gold ETF Volatility Index | Cboe Crude Oil ETF Volatility Index |
| **Measures** | 30-day expected volatility of S&P 500 | 30-day expected volatility of gold (via GLD) | 30-day expected volatility of crude oil (via USO) |
| **Calculated From** | Options on S&P 500 Index (SPX) | Options on SPDR Gold Shares ETF (GLD) | Options on United States Oil Fund ETF (USO) |
| **Publisher** | Cboe Global Markets | Cboe Global Markets | Cboe Global Markets |
| **Introduced** | January 19, 1993 (revised 2003) | September 18, 2009 | September 18, 2009 |
| **Methodology** | VIX formula (model-free variance, 1/K^2 weighted OTM options) | Same VIX methodology | Same VIX methodology |
| **Contract Type** | SPX options (various expirations) | PM-settled GLD options, 3rd Friday | PM-settled USO options, 3rd Friday |
| **Exclusion** | Zero-bid options | Options with < 7 days to expiration | Options with < 7 days to expiration |

---

## Key Methodology Note

All three indices employ the same fundamental calculation methodology (the "VIX formula"). The methodology was originally developed with Goldman Sachs and introduced for the VIX in 2003. It computes the 30-day expected variance as a weighted integral of OTM option prices across strikes, where each option's contribution is weighted by the inverse square of its strike price (1/K^2). The index value is the square root of the annualized expected variance, expressed in percentage points.

The primary difference between the three indices is the **underlying option class** used as input:
- VIX: SPX options (S&P 500 Index)
- GVZ: GLD options (SPDR Gold Shares ETF)
- OVX: USO options (United States Oil Fund ETF)

Both GVZ and OVX exclude options with fewer than 7 days to expiration, while the VIX uses a 23-day/37-day bracket approach for selecting near-term and next-term expirations. The VIX also has a much longer history, with data backfilled to January 1990.

---

**Primary Sources:**
1. Cboe VIX Product Page: https://www.cboe.com/tradable_products/vix/
2. Cboe GVZ Dashboard: https://www.cboe.com/us/indices/dashboard/gvz/
3. Cboe OVX Dashboard: https://www.cboe.com/us/indices/dashboard/ovx/
4. Cboe Volatility Index Methodology White Paper (2025): https://cdn.cboe.com/api/global/us_indices/governance/Volatility_Index_Methodology_Selected_Broad_Based_Index_Equity_and_ETF_Volatility_Indices.pdf
5. Wikipedia: VIX: https://en.wikipedia.org/wiki/VIX
6. Cboe GVZ Historical Data: https://cdn.cboe.com/api/global/us_indices/daily_prices/GVZ_History.csv
7. Cboe OVX Historical Data: https://cdn.cboe.com/api/global/us_indices/daily_prices/OVX_History.csv