# DataraFlow Cohort 2 · Data Science, SQL Engineering & DSA Portfolio

**Author:** Raji Faruq Ishola ([rajifaruq2021@gmail.com](mailto:rajifaruq2021@gmail.com))  
**GitHub:** [@rajifaruq2021-hue](https://github.com/rajifaruq2021-hue)  
**Stack:** Python (3.12) · SQL Server (T-SQL) · Pandas · NumPy · Matplotlib · Seaborn · Data Structures & Algorithms · Jupyter

An end-to-end engineering portfolio from the intensive **DataraFlow Cohort 2** program, progression-tested from foundational Python & Object-Oriented Design to cloud **SQL Server analytics**, **large-scale UN Comtrade / World Bank data pipelines**, and **100% Distinction-graded Data Structures & Algorithms (DSA)**.

---

## Verified Program Outcomes & Portfolio Index

| Week | Module & Executed Notebook | Core Competencies | Autograder / Verified Results |
| :---: | :--- | :--- | :--- |
| **01** | **[Python Foundations & Logic](Week-1%20(Overview,%20Intro,%20Setup)/Week-1%20Take%20Home.ipynb)** | Control flow, functions, loops, string parsing, basic file I/O | Complete executed solution set (`37` notebook cells) |
| **02** | **[Object-Oriented Programming & Scope](Week-2%20(Python%20-%202)/Take%20Home.ipynb)** | Classes, inheritance, custom iterators (`FileLineReader`), polymorphism, LEGB scope | Complete executed suite + [Medium Technical Article](https://medium.com/@faruqraji604/mastering-advanced-python-object-oriented-programming-polymorphism-and-beyond-9f699b43ce34) |
| **03** | **[Modules, JSON, Dates & Error Handling](week%203/Take%20Home.ipynb)** | `math`, `datetime`, `json` persistence, robust `try/except`, `venv` tooling | All 30 coding tasks & assignments executed cleanly |
| **06** | **[NumPy, Pandas & Intermediate SQL](Week-06%20(NumPy,%20Pandas%20&%20SQL%20Foundations)/Take%20Home.ipynb)** ([Assignment File](Week-06%20(NumPy,%20Pandas%20&%20SQL%20Foundations)/16.%20Take%20Home%20(Assignment%20File).ipynb)) | Vectorized NumPy checks, WHO TB & 6-city weather analytics, SQL schema profiling, `CASE`, `HAVING`, `JOIN`, anti-joins, `UNION ALL`, window running totals | **SQL Autograder: 10 / 10 (100%)** + data leakage diagnostics on `week17.loan_approval_prediction` · [Medium Article](https://medium.com/@faruqraji604/dataraflow-week6-like-datarawolf-a-greatest-skill-won-with-honest-toil-f32fb3227b2c) |
| **07** | **[Data Wrangling, World Bank GDP & SQL](Week-07%20(Data%20Wrangling,%20GDP-Life%20Expectancy%20&%20SQL)/Take%20Home.ipynb)** | Cleaning messy indicators, multi-source merging (World Bank GDP + Life Expectancy), date-range SQL filtering | **SQL Autograder: 5 / 5 (100%)** + correlation & scatter analysis · [Medium Article](https://medium.com/@faruqraji6/mastering-data-cleaning-and-transformations) |
| **08** | **[UN Comtrade Trade Flow Analytics & SQL](Week-08%20(Comtrade%20Trade%20Analytics,%20Seaborn%20&%20SQL)/Take%20Home.ipynb)** | Split-Apply-Combine aggregations, UK milk exports/imports pivot tables, `GROUPING SETS`, Seaborn visualizations | **SQL Autograder: 5 / 5 (100%)** · trade partner & balance analytics |
| **11** | **[Data Structures & Algorithms I + SQL](Week-11%20(DSA%20Foundations%20&%20SQL)/Take%20Home.ipynb)** | Sliding window, two pointers (`O(1)` space), hashing, linked-list reversal, monotonic stack, recursion, binary search on answer space + SQL equivalents | **DSA Grader: 29.0 / 29 (100% Distinction)** · Speed bonus (`3.4–10.6 ms` vs `50 ms`) · **SQL Practice: 4 / 4 (100%)** |
| **12** | **[DSA II (Trees, Graphs, DP, Backtracking) + SQL](Week-12%20(DSA%20Trees,%20Graphs,%20DP,%20Backtracking%20&%20SQL)/Take%20Home.ipynb)** | Sorting intervals, strict BST validation, Top-K min-heaps (`_FreqItem`), BFS islands, Kahn's topological sort, Dijkstra shortest path, 1D/2D DP (`min_coins`, `edit_distance`), backtracking + SQL graphs & gaps-and-islands | **DSA Grader: 30.0 / 30 (100% Distinction)** · ₦10,000 DP Speed bonus (**21.7 ms** vs `500 ms`) · **SQL Practice: 5 / 5 (100%)** |

---

## Engineering Highlights Demonstrated

### 1. Algorithmic Efficiency & Complexity Discipline
- Replaced naive $O(n^2)$ and exponential brute-force approaches with optimal $O(n)$, $O(n \log n)$, $O(V + E)$, and $O((V + E) \log V)$ designs validated under strict automated timing constraints.
- Documented formal complexity analyses (time, auxiliary space, base/recursive invariants, monotonicity proofs, and real-world pipeline scalability) across Weeks 11 and 12.

### 2. Production-Style SQL Analytics (`Azure SQL Server`)
- **Window Functions & Ranking:** `RANK()`, `DENSE_RANK()`, `ROW_NUMBER() OVER (PARTITION BY ...)`, running `SUM(...) OVER (ROWS UNBOUNDED PRECEDING)`, and `LAG()` prefix differencing.
- **Graph & Temporal Patterns in SQL:** Bidirectional self-join trade graphs, recursive CTE calendar generation (`DATEADD`), short-circuit `NOT EXISTS` anti-joins, and **Gaps-and-Islands** streak detection.
- **Data Quality Auditing:** Identified synthetic target leakage / complete separation (`0.0%` Rural vs `100.0%` Urban/Semiurban approval) and cross-dataset entity naming mismatches (`28` WHO vs World Bank country names).

### 3. Modularity & Security Hygiene
- Reusable database access (`db/dataraflow_db.py`) powered by `SQLAlchemy`, `pymssql`, and `python-dotenv` with environment-variable credential isolation (`.env` excluded via `.gitignore`; template provided in `.env.example`).
- Custom Python testing and tree/linked-list utilities (`dsa_kit.py`).

---

## Repository Structure

```text
dataraflow-cohort-2-main/
├── Week-1 (Overview, Intro, Setup)/
├── Week-2 (Python - 2)/
├── week 3/
├── Week-06 (NumPy, Pandas & SQL Foundations)/
│   ├── Take Home.ipynb
│   ├── 16. Take Home (Assignment File).ipynb
│   └── db/
├── Week-07 (Data Wrangling, GDP-Life Expectancy & SQL)/
├── Week-08 (Comtrade Trade Analytics, Seaborn & SQL)/
├── Week-11 (DSA Foundations & SQL)/
│   ├── Take Home.ipynb
│   ├── dsa_kit.py
│   ├── db/
│   └── screenshots/
├── Week-12 (DSA Trees, Graphs, DP, Backtracking & SQL)/
│   ├── Take Home.ipynb
│   ├── dsa_kit.py
│   ├── db/
│   └── screenshots/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Configure cohort database credentials (optional for SQL notebooks; notebooks already contain executed outputs):**
   ```bash
   cp .env.example .env
   # Edit .env with your read-only SQL Server credentials
   ```
3. **Launch Jupyter:**
   ```bash
   jupyter lab
   ```

---

## Related Portfolio Repositories
- 🧠 **[Applied Data Science & ML Portfolio](https://github.com/rajifaruq2021-hue/applied-data-science-ml-portfolio)** — 7 end-to-end statistical inference (`OLS`, `Logit`), regression, and clinical/credit risk classification projects.
- 👤 **[GitHub Profile](https://github.com/rajifaruq2021-hue)** — Full technical CV, Deep Learning, Computer Vision, NLP, and PetroCalc AI repositories.
