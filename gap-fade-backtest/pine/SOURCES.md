# Sources

No TradingView script is ported. The rule is the folk "gap fill" day-trading edge: an index future that opens
away from the previous session's close tends to trade back to it during the morning. It is widely quoted (gap-fill
statistics, "opening range gap fill" in the repo's ICT report, ranked third and never run) but no rigorous test of it
was found. The grid adds a control (the gap measured to the previous range's midpoint) so the prior close's role as
a magnet can be told apart from plain opening mean reversion.
