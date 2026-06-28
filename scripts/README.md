# AseFinTech — New Hire 90-Day Probation Optimization
 
**Role:** Business Analyst (Simulated)
**Tools:** SQL (SQLite), Python, Tableau
**Type:** Portfolio Project
 
---
 
## Problem Statement
 
AseFinTech gives new hires a 90-day probation period to prove they're a good fit for the role. A 1,000-row dataset was analyzed to understand why such a high percentage of new hires were failing or resigning during this period.
 
Key findings:
- **38% of new hires failed** their probation period
- **27.6% resigned** before completing probation
- Only **34.4% passed**
---
 
## Solution
 
Acting as the BA, I analyzed six key areas of the onboarding and probation process to identify root causes and recommend improvements:
 
1. **Training Score** — assessment performance during onboarding
2. **Onboarding Completion** — percentage of onboarding program completed
3. **Manager Check-Ins** — frequency of 1-on-1s during the 90-day period
4. **IT Setup Delay** — time to receive equipment and system access
5. **Time to First Task** — days until given meaningful work
6. **Probation Outcome** — final result (Passed / Failed / Resigned)
---
 
## Deliverables
 
### Stakeholder Analysis
Identified 8 key stakeholders (Employee, Department Heads, Manager, HR Team, Peer, IT Department, Senior Leadership, Learning & Development) and mapped their influence, interest, role, and engagement strategy.
 
### Gap Analysis
Compared current state vs. desired state across all 6 process areas, identifying root causes and recommending specific actions to close each gap.
 
### Requirements Traceability Matrix (RTM)
Linked 6 business requirements to corresponding user stories and test cases, ensuring every proposed solution is actionable and measurable.
 
### Dataset
1,000-row CSV simulating new hire behavior across 12 variables including department, training score, manager check-ins, IT setup delay, and probation outcome.
 
### SQL Queries (SQLite)
Six queries calculating:
1. Average training score
2. Average onboarding completion percentage
3. Average manager check-in count
4. Average IT setup delay
5. Average days to first task
6. Probation outcome breakdown (Passed / Failed / Resigned)
### Python
Database setup script and individual query scripts tied together with a `main.py` menu for easy access to each insight.
 
### Dashboard
Tableau dashboard visualizing KPIs including probation outcome breakdown, average training score, onboarding completion rate, and process delays by department.
 
---
 
## Key Findings
 
| Metric | Current State | Desired State |
|---|---|---|
| Training Score | 69.74% | 85%+ |
| Onboarding Completion | 65.35% | 80%+ |
| Manager Check-Ins | 6 | 10+ |
| IT Setup Delay | 8 days | ≤3 days |
| Time to First Task | 16 days | ≤7 days |
| Failure + Resignation Rate | 65.6% | <45% |
 
---
 
## Project Structure
 
```
AseFinTech Project/
├── data/
│   └── asefintech_new_hire.csv
├── database/
│   └── asefintech.db
├── scripts/
│   ├── database_setup.py
│   ├── viewTrainingScore.py
│   ├── viewOnboardingCompletion.py
│   ├── viewManagerCheckIns.py
│   ├── viewITSetupDelay.py
│   ├── viewTimeToFirstTask.py
│   └── viewProbationOutcome.py
├── docs/
│   ├── AseFinTech_Stakeholder_Analysis.docx
│   ├── AseFinTech_Gap_Analysis.docx
│   └── AseFinTech_RTM.docx
├── dashboard/
│   └── AseFinTech_Dashboard.pdf
├── main.py
└── README.md
```
 
---
 
## Author
 
**Asef Ajmain**
Information Systems — Drexel University