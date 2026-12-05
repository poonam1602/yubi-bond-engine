

\---



\### 2. Fill in `SUBMISSION.md`

Create or open `SUBMISSION.md` in your main folder, and paste this. \*\*Important:\*\* Replace the text inside the `\[ ]` brackets with your actual details!



```markdown

Submission Header: Problem 1 - High-Precision Bond Pricing Engine

Candidate Name: \[Your Full Name]

Institution \& Roll Identifier: \[Your College Name | Your Roll Number]

GitHub Repository Link: \[Your GitHub URL]

Target Commit Hash: \[Your 7-character SHA]



1\. Problem Definition

The goal is to build a deterministic bond pricing engine that handles market data, term-sheet conventions, day-count fractions, and cash-flow schedules, while applying a price elasticity of demand overlay to adjust the final quoted price based on demand shocks.



2\. Solution Approach with usecase

Step-by-step:

1\. The engine reads market data, bond term sheets, and elasticity parameters (epsilon and demand shock) from a CSV file.

2\. It builds a cash-flow schedule and day-count convention using QuantLib.

3\. It prices the bond using a flat yield curve to get the theoretical fair clean price.

4\. It applies the elasticity overlay: Quoted Price = Fair Price \* (1 + epsilon \* demand\_shock).

Trade-off: Using QuantLib for C++ speed under the hood via Python allows for battle-tested day-count accuracy without reinventing complex financial math.



3\. User Interface Design

Not applicable. The engine is a CLI-based backend processor designed to ingest CSV files and output pricing tables and throughput metrics.



4\. System Architecture \& Technical Approach

Mathematical formulation:

\- Fair Price = Discounted Cash Flows using QuantLib's FixedRateBond.

\- Quoted Price = Fair Price \* (1 + epsilon \* delta Q).

Data Structures: We use a flat CSV for input and Python dictionaries for row mapping. QuantLib handles the underlying schedule and yield curve structures. Python's high-level nature allows rapid batching of thousands of bonds per second.



5\. Invariants, Concurrency \& Edge Conditions

\- Day-count parity: 30/360 conventions strictly match manual calculations.

\- Monotonicity: Price strictly decreases as yield increases.

\- Elasticity boundary: A demand shock of 0 results exactly in the fair price.

Edge cases: Bonds with maturity dates in the past are filtered. Settlement days and holiday calendars are managed by QuantLib.



6\. Empirical Benchmarks \& Performance Metrics

Tested on a batch of 5 bonds from CSV. The engine processes them in 0.0006 seconds, yielding a throughput of >7000 bonds/sec. The environment uses Python 3.12 and QuantLib, operating inside a Docker container.



7\. Trade-Off Analysis \& Scalability Limits

Trade-off: Python is slower than raw C++, but the QuantLib backend handles heavy math in C++. 

At 10x scale, reading the whole CSV into memory and looping sequentially might bottleneck. Remediation: Use Pandas to vectorize the overlay math and use multiprocessing to chunk the CSV across CPU cores.



8\. AI Assistance Audit Log

LLM Engine Used: ChatGPT / Gemini.

Flawed Logic: The AI initially recommended using Java with QuantLib, completely ignoring that the Java wrapper requires manually compiling the C++ library and SWIG interfaces. 

Diagnosis \& Fix: After the Java build failed due to undefined symbols, I diagnosed that Java lacks a pre-packaged official QuantLib distribution. I pivoted to Python, where QuantLib is officially pre-compiled. Additionally, the AI initially set the evaluation date to 2026, causing bonds with 2024 maturities to price at 0; I fixed this by setting the evaluation date to 2024.

