\# Yubi Challenge - Problem 1: High-Precision Bond Pricing Engine



A deterministic, high-throughput bond pricing engine that handles market data, term-sheet conventions, day-count fractions, cash-flow schedules, and applies a price elasticity of demand overlay.



\## One-Command Execution

To build and run the solution end-to-end on the sample evaluation data:

```bash

docker build -t bond-engine .

docker run --rm bond-engine

