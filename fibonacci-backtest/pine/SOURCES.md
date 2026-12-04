# Rule sources (2026-12-03)

No TradingView script is ported for this family. The rules come from the research report
`../reports/Fibonacci trading strategies.md` and its notes in `../research_notes/Fibonacci trading strategies/`,
which survey the practitioner conventions (Babypips, Investopedia, StockCharts, DiNapoli, Carney, ICT
education sites, TradingView scripts) and the placebo-controlled studies (Merrill 1977, Batchelor & Ramyar
2006, Kempen 2016, Tsinaslanidis et al. 2022).

| Piece | Source convention | Where |
|---|---|---|
| Retracement level P = H - r x (H - L) | standard two-point retracement | `backtest.leg_level` |
| Fibonacci levels 0.382 / 0.5 / 0.618 / 0.786 | classic set (0.5 is Dow Theory, not a Fibonacci ratio) | `config.FIB_LEVELS` |
| 0.705 | ICT "optimal trade entry" midline (0.62-0.79 band) | `config.FIB_LEVELS` |
| Placebos 0.45 / 0.55 / 0.66 / 0.73 | the report's matched non-Fibonacci controls | `config.PLACEBO_LEVELS` |
| N-bar pivots, confirmed N bars later | TradingView `ta.pivothigh/low`; repainting guard from the report | `backtest.pivot_legs` |
| Overnight (Globex) and prior-day anchors | intraday futures practice (the report's "consensus anchors") | `backtest.session_legs` |
| Stop beyond the leg origin (1.0) | ICT OTE / classic | `stop = origin` |
| Extension targets 1.272 / 1.618 (two-point, beyond H) | classic extension ladder | `target = ext1.272 / ext1.618` |
| 1-tick trade-through for limit fills, worse case on same-bar ambiguity | the report's fill guards | `backtest.simulate_fb` |
