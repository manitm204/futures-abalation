# Sources

No TradingView script is ported. The rules come from James Dalton's Market Profile books (*Mind Over Markets*,
*Markets in Profile*): the value area (~70% of the session's volume / time around the point of control) and the
"80% rule" (an open outside the previous value area that is accepted back inside for two time periods tends to
traverse the value area). Concrete choices the books leave open (bin size, one-bin vs two-bin expansion, tie rules,
what "accepted" means on 1-minute bars, stops and targets) are fixed in `src/strategies/value_area/config.py` and
varied by the grid where practitioners disagree.
