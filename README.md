# NC3 — Lansing Economic Ecosystem and Community Wealth Analysis

**Repository:** <https://github.com/Ajsparty/NC3>

An annually refreshable scorecard of how Lansing's four largest institutions — Michigan State University, General Motors, State Government, and Local and Regional Governments (the "Big 4") — affect local jobs, the tax base, and community wealth. Built with public data for the **Lansing Growth Fund** (contact: Chris Miller, <chris@nc3now.org>) as a CMSE 495 capstone project at Michigan State University.

## Directory Structure

The repository has been reorganized toward a standard scientific Python package layout while preserving all original files and content:

```
.
├── .gitignore
├── docs/
│   ├── package_name/
│   │   ├── module1.html
│   │   └── module2.html
│   └── images/
├── environments.yml
├── Demo.ipynb
├── Figure1_Reproducabiliy_instructions.ipynb
├── Figure2-5_Reproducability_instructions.ipynb
├── Figure6_Reproducability_instructions.ipynb
├── Examples/
├── LICENSE.txt
├── makefile
├── package_name/
│   ├── __init__.py
│   ├── module1.py
│   ├── module2.py
│   └── test/
├── README.md
├── setup.py
└── (original folders retained: notebooks/, Data_Files/, figure_instructions/, Project_Deliverables/, etc.)
```

All original analysis notebooks, data loaders, figures, and deliverables remain in their previous locations. The new `package_name/` directory provides a starting point for reusable library code, `Examples/` holds catalog and loader scripts, and packaging files (`setup.py`, `makefile`, `environments.yml`) support installation and testing.

## Start here

1. **Install** — follow [INSTALL.md](INSTALL.md): create the environment, get the data package, and run the installation test. Alternatively, `make install` or `pip install -e .` after the environment is active.
2. **Run the analysis, in order:**
   1. [notebooks/01_footprint.ipynb](notebooks/01_footprint.ipynb) — how big is each institution?
   2. [notebooks/02_retention.ipynb](notebooks/02_retention.ipynb) — how much of its activity stays local?
   3. [notebooks/03_benefit.ipynb](notebooks/03_benefit.ipynb) — what do residents nearby actually have?
   4. [notebooks/04_impact.ipynb](notebooks/04_impact.ipynb) — how do we draw impact from the baseline, and when is a change real?
   5. [notebooks/05_scorecard.ipynb](notebooks/05_scorecard.ipynb) — the one-page scorecard (preferred and alternative estimate for every indicator). It also writes the printable scorecard web page, `Project_Deliverables/NC3_Scorecard_2025.html`.
   - **Regional and partner-meeting context:** [baseline_visualizations.ipynb](notebooks/baseline_visualizations.ipynb) (labor market, employment by ownership, income) and four notebooks prepared for the November 2026 partner meeting — GM footprint, county comparison, tract rankings, and a meeting snapshot. They are listed in [notebooks/README.md](notebooks/README.md) and can be run in any order.
3. **Reproduce every project figure** — run [figure_instructions/reproduce_figures.ipynb](figure_instructions/reproduce_figures.ipynb). Steps and the figure index are in [figure_instructions/README.md](figure_instructions/README.md).
4. **Read the results** — the scorecard web page (open it in any browser), the report draft and presentations are in [Project_Deliverables/](Project_Deliverables/README.md).

Original content and instructions above remain fully valid. The added structure supports future packaging and distribution of reusable components.
