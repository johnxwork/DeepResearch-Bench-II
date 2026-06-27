# Financial Market Risk Sentiment During the Early COVID-19 Pandemic: VIX, GVZ, and OVX Volatility Analysis

**Research Period:** 2010-03-12 to 2021-02-26  
**Generated:** 2026-06-15

---

## 1. Index Definitions

### 1.1 VIX — CBOE Volatility Index

| Attribute | Detail |
|---|---|
| **Full Name** | CBOE Volatility Index |
| **Ticker** | VIX (^VIX) |
| **What It Measures** | 30-day expected (implied) volatility of the U.S. large-cap equity market |
| **Underlying Financial Product** | S&P 500 Index (SPX) options — both calls and puts across a wide range of strike prices |
| **Issuing Institution** | CBOE Exchange, Inc. (formerly Chicago Board Options Exchange) |
| **First Introduced** | 1993 (updated to current methodology in 2003) |
| **FRED Series** | VIXCLS |

The VIX is colloquially known as the "fear gauge" or "fear index" of Wall Street. It is computed using a model-free, variance-swap methodology that aggregates the mid-quotes of out-of-the-money SPX put and call options across all available strike prices. When the VIX is high (typically above 30), it implies that investors expect significant turbulence ahead in the S&P 500. When it is low (below ~15), it signals market complacency.

---

### 1.2 GVZ — CBOE Gold ETF Volatility Index

| Attribute | Detail |
|---|---|
| **Full Name** | CBOE Gold ETF Volatility Index |
| **Ticker** | GVZ (^GVZ) |
| **What It Measures** | 30-day expected (implied) volatility of gold prices |
| **Underlying Financial Product** | SPDR Gold Shares ETF (GLD) options |
| **Issuing Institution** | CBOE Exchange, Inc. |
| **First Introduced** | August 2008 |
| **FRED Series** | GVZCLS |

The GVZ applies the same VIX-style variance-swap methodology to the options on the SPDR Gold Trust ETF (GLD), one of the world's largest physically-backed gold exchange-traded funds. Because GLD tracks the spot price of gold bullion, the GVZ effectively captures the market's expectation of near-term gold price volatility. Gold is traditionally viewed as a safe-haven asset, so the GVZ tends to spike during periods of heightened macroeconomic uncertainty, though generally less dramatically than the VIX.

---

### 1.3 OVX — CBOE Crude Oil ETF Volatility Index

| Attribute | Detail |
|---|---|
| **Full Name** | CBOE Crude Oil ETF Volatility Index |
| **Ticker** | OVX (^OVX) |
| **What It Measures** | 30-day expected (implied) volatility of crude oil prices |
| **Underlying Financial Product** | United States Oil Fund ETF (USO) options |
| **Issuing Institution** | CBOE Exchange, Inc. |
| **First Introduced** | May 2007 |
| **FRED Series** | OVXCLS |

Like the GVZ, the OVX employs the VIX methodology but applies it to USO options. The United States Oil Fund (USO) is an ETF that seeks to track the daily price movements of West Texas Intermediate (WTI) light, sweet crude oil. Consequently, the OVX reflects the market's consensus expectation of 30-day crude oil price volatility. OVX is structurally higher than both VIX and GVZ because crude oil is inherently a more volatile asset class than equities or gold.

---

## 2. Descriptive Statistics (Full Sample: 2010-03-12 to 2021-02-26)

The table below presents the descriptive statistics of daily closing prices for VIX, GVZ, and OVX over 2,760 observations.

| Index | Mean | SD | Min | Max | Skewness | Kurtosis (Excess) |
|---|---|---|---|---|---|---|
| **VIX** | 18.02 | 7.48 | 9.14 | 82.69 | 2.59 | 11.41 |
| **GVZ** | 17.36 | 5.13 | 8.88 | 48.98 | 1.13 | 2.45 |
| **OVX** | 36.16 | 19.03 | 14.50 | 325.15 | 5.42 | 47.61 |

### Key observations:

- **OVX has the highest average level** (~36.2), roughly twice that of VIX (~18.0) and GVZ (~17.4), consistent with crude oil's inherently higher price volatility.
- **OVX exhibits extreme right-skewness and leptokurtosis** (skewness = 5.42, excess kurtosis = 47.61). This is driven almost entirely by the extraordinary events of April 2020, when WTI crude oil futures briefly traded at **negative prices** (approximately −$37/barrel on April 20, 2020). On April 21, 2020, the OVX reached an all-time high of **325.15** — a value more than 15 standard deviations above its mean.
- **VIX is also positively skewed** (2.59) with heavy tails (excess kurtosis = 11.41), primarily due to the COVID-19 crash in March 2020 (max = 82.69 on March 16, 2020).
- **GVZ is the least extreme of the three**, with relatively moderate skewness (1.13) and kurtosis (2.45). Even during the COVID crisis, gold volatility peaked at ~49, far below the extremes seen in equity and oil volatility.

---

## 3. Relationship Analysis

### 3.1 Correlation Matrix (Levels, Full Sample)

|  | VIX | GVZ | OVX |
|---|---|---|---|
| **VIX** | 1.0000 | 0.6783 | 0.6769 |
| **GVZ** | 0.6783 | 1.0000 | 0.4447 |
| **OVX** | 0.6769 | 0.4447 | 1.0000 |

**Interpretation:** Over the entire decade-plus sample, all three volatility indices are positively correlated. VIX is strongly correlated with both GVZ (0.68) and OVX (0.68), while GVZ and OVX are only moderately correlated (0.44). This pattern is intuitive: episodes of heightened macroeconomic or financial uncertainty tend to drive up expected volatility across all asset classes, but the link between gold volatility and oil volatility is weaker because their fundamental drivers (geopolitical risk, supply-demand dynamics, the U.S. dollar) differ more from each other than either does from broad equity market risk.

---

### 3.2 Granger Causality Analysis (Full Sample)

We conducted pair-wise Granger causality tests on the logarithmic returns (i.e., daily percentage changes) of the three indices. Lag lengths from 1 to 10 trading days were examined, and the minimum p-value across lags is reported.

| Null Hypothesis (X does NOT Granger-cause Y) | Min. p-value | Best Lag | Conclusion (at 5% level) |
|---|---|---|---|
| **VIX → GVZ** | **0.0032** | 4 | **Rejected: VIX Granger-causes GVZ** |
| **VIX → OVX** | **0.0014** | 10 | **Rejected: VIX Granger-causes OVX** |
| GVZ → VIX | 0.6691 | 1 | Not rejected |
| **GVZ → OVX** | **0.0138** | 3 | **Rejected: GVZ Granger-causes OVX** |
| OVX → VIX | 0.1166 | 5 | Not rejected |
| **OVX → GVZ** | **0.0097** | 5 | **Rejected: OVX Granger-causes GVZ** |

**Summary of causal structure:**

1. **VIX is the dominant source of volatility shocks.** Changes in VIX significantly Granger-cause subsequent changes in both GVZ and OVX, while neither GVZ nor OVX significantly Granger-causes VIX. This establishes the U.S. equity market's "fear gauge" as the leading indicator in the cross-asset volatility transmission system.

2. **Bidirectional feedback exists between GVZ and OVX.** Gold volatility and oil volatility Granger-cause each other, suggesting a more nuanced, interconnected relationship between the two commodity volatility markets.

3. **The hierarchy is clear:** VIX (equity fear) → GVZ (gold fear) and OVX (oil fear). Equity market uncertainty tends to propagate to commodity volatility, consistent with the view that U.S. equity market sentiment serves as a barometer of global risk appetite.

---

### 3.3 COVID-19 Crisis Analysis (2020-02-14 to 2020-08-06)

#### Correlation Dynamics

The table below compares the correlation structure **before** and **during** the COVID crisis:

| Correlation Pair | Pre-COVID (2010–2020.2.13) | COVID Period (2020.2.14–8.6) | Change |
|---|---|---|---|
| **VIX–GVZ** | 0.618 | **0.852** | +0.234 |
| **VIX–OVX** | 0.494 | **0.660** | +0.165 |
| **GVZ–OVX** | 0.303 | **0.704** | +0.402 |

Additionally, the 60-day rolling correlation between VIX and GVZ increased from a pre-COVID average of **0.46** to a COVID-period average of **0.79**.

**All three pair-wise correlations rose dramatically during the COVID crisis.** The most striking increase was between GVZ and OVX (from 0.30 to 0.70, a 133% increase), indicating that the crisis created an unusually synchronized "volatility-of-everything" regime.

#### Descriptive Statistics During the COVID Period

| Index | Mean | SD | Min | Max | Pre-COVID Mean |
|---|---|---|---|---|---|
| **VIX** | 36.06 | 13.81 | 13.68 | 82.69 | 16.75 |
| **GVZ** | 23.88 | 7.26 | 11.62 | 48.98 | 16.84 |
| **OVX** | 90.44 | 54.04 | 32.27 | 325.15 | 33.21 |

During the 121-trading-day COVID crisis window, the average VIX was more than double its pre-COVID level (36.1 vs. 16.8), while the average OVX nearly tripled (90.4 vs. 33.2). GVZ also rose but by a more moderate proportion (23.9 vs. 16.8).

#### Granger Causality During the COVID Period

| Null Hypothesis | Min. p-value | Conclusion |
|---|---|---|
| VIX → GVZ | 0.3916 | Not rejected |
| VIX → OVX | 0.1420 | Not rejected |
| GVZ → VIX | 0.1519 | Not rejected |
| **GVZ → OVX** | **0.0137** | Rejected |
| OVX → VIX | 0.2007 | Not rejected |
| OVX → GVZ | 0.4202 | Not rejected |

**Key finding:** During the acute phase of the COVID crisis, the pre-crisis Granger-causal dominance of VIX over GVZ and OVX statistically disappears. With only 121 observations and a regime of extreme, simultaneous volatility spikes, the statistical tests lose power to detect unidirectional causality. Only the GVZ → OVX channel remains significant, suggesting that gold market volatility continued to convey information about oil volatility even during the crisis.

---

### 3.4 Flight-to-Safety Interpretation

The "flight-to-safety" effect during the COVID crisis manifests in several nuanced ways:

#### 1. The "Everything Correlated to One" Phenomenon

The sharp increase in VIX–GVZ correlation (from 0.62 to 0.85) presents a paradox for the traditional flight-to-safety narrative. In a pure flight-to-safety episode, one would expect gold *prices* to rise while equity *prices* fall — implying a negative correlation between the two asset returns. However, what we observe is a positive correlation between their *volatilities*: when equity fear spiked, gold volatility spiked too.

This does **not** contradict the flight-to-safety thesis; rather, it illuminates its mechanism. During the panic of February–March 2020, investors rushed into gold as a safe haven, but the sheer volume and speed of the rotation into gold also generated significant price swings in the gold market. In other words, the safe-haven asset itself became volatile *because* it was the destination of the capital flight. The GVZ rising alongside the VIX reflects the turbulence in both the *source* (equities being sold) and the *destination* (gold being bought) of the flight-to-safety flows.

#### 2. The Oil Market Collapse as a Distinct Shock

The OVX spike to 325.15 on April 21, 2020 — following the unprecedented negative WTI crude oil futures settlement on April 20 — represents a shock that was fundamentally different in nature from the equity panic. The oil volatility explosion was driven not by macro uncertainty alone but by a **physical supply glut and storage capacity crisis**, making it partially distinct from the equity/gold volatility nexus. Nevertheless, its correlation with VIX also increased (from 0.49 to 0.66), confirming that the COVID crisis created an environment where all volatility regimes were elevated simultaneously.

#### 3. The "Fear Hierarchy" Remained Intact

Despite the breakdown of Granger causality during the crisis, the magnitude ordering of volatility spikes was preserved:

- **VIX peaked first** (March 16, 2020), setting the tone for the panic.
- **GVZ peaked shortly after** (March 18, 2020), as gold absorbed safe-haven flows.
- **OVX peaked last** (April 21, 2020), driven by the oil storage crisis that unfolded after the initial equity panic.

This temporal sequence — equity fear leading, gold following, and oil last — is consistent with VIX being the primary conduit of global risk sentiment, even if the statistical causality tests are weakened by the compressed time frame and extreme values of the crisis period.

---

## 4. Conclusion

This study examined the daily closing prices of VIX, GVZ, and OVX from March 12, 2010 to February 26, 2021, to understand the cross-asset volatility relationships during normal times and during the COVID-19 pandemic.

**Key findings:**

1. **VIX leads.** Across the full sample, changes in the VIX (equity fear) systematically Granger-cause changes in both GVZ (gold fear) and OVX (oil fear), establishing the U.S. stock market's implied volatility as the preeminent barometer of global risk appetite.

2. **COVID was a volatility-of-everything regime.** During the COVID crisis (February–August 2020), all three volatility indices rose to extreme levels and became far more correlated with each other. The average VIX doubled, the average GVZ rose by ~42%, and the average OVX nearly tripled relative to pre-COVID levels.

3. **Flight-to-safety was real but messy.** The elevated VIX–GVZ correlation during the crisis does not negate the flight-to-safety effect; it reflects the fact that the destination asset (gold) experienced heightened volatility precisely because of the magnitude of capital inflows seeking safety. Gold's safe-haven status was confirmed not by low volatility but by the fact that its implied volatility rose less dramatically than that of equities or oil.

4. **The oil market had its own crisis.** The OVX's all-time high of 325.15 on April 21, 2020, following negative WTI prices, represents a structural break in the oil volatility regime that was related to, but partially distinct from, the broader pandemic-driven financial panic.

---

## 5. Data Sources

- **VIX data:** Yahoo Finance (^VIX), sourced from CBOE; also available on FRED as series VIXCLS
- **GVZ data:** Yahoo Finance (^GVZ), sourced from CBOE; also available on FRED as series GVZCLS
- **OVX data:** Yahoo Finance (^OVX), sourced from CBOE; also available on FRED as series OVXCLS
- **VIX methodology:** CBOE Exchange, Inc. (https://www.cboe.com/tradable_products/vix/)
- **GVZ and OVX methodology:** Apply the VIX-style variance-swap calculation to options on GLD (SPDR Gold Trust) and USO (United States Oil Fund) ETFs, respectively. Both are published by CBOE Exchange, Inc.

---

*Analysis conducted using Python (yfinance, pandas, numpy, scipy, statsmodels). All Granger causality tests were performed on log-returns with lag lengths up to 10 trading days. Results are based on publicly available market data as of the FRED vintage date 2026-06-15.*