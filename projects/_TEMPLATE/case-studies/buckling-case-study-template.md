# Buckling case study template

One page per real project, built from the textbook "Buckling modes and effective length"
(KT-agentic-html-toolkit `pages/`). The textbook holds the theory and stays free of
project numbers; each case study holds only the project's numbers and points back to the textbook.

## Fixed section order

| # | Section | What goes in it | Textbook tabs it cites |
|---|---------|-----------------|------------------------|
| Header | Trial or design banner | Say plainly if the results come from a trial combination or an incomplete model | – |
| 1 | Summary | What was analysed (software, model, combinations buckled and why, mode search limit, negative modes filtered); which modes matter (system modes and alpha_cr); false modes; first thing to do. Then one table: group, what the mode shows, how to check it, textbook section, example link. Terms list in a collapsible box | Tab 1 (alpha_cr limits), Tab 5 (which combinations; negative factors) |
| 2 | Mode findings | Strip plot of every positive mode by load factor and family; missing or unstored modes; which family is the system mode; twist-kind table (A GJ-only, B LTB, C trapped) with the model's test values and mode numbers | Tab 2 (modes), Tab 3 (energy test R), Tab 4 (twist modes in a 3D beam model) |
| 3 | Member by member | One worked example per group (E1, E2, ...), each with the real mode-shape figure and always in this order: situation, textbook method and why, result (only the numbers that drive the decision), watch, verdict | Tab 3 (three ways to get L_cr; sky-high reverse Euler), Tab 4 (M_cr, SN003, LTBeam, SCI P360), Tab 5 (truss members, Dallard, reverse Euler procedure) |
| 4 | Results | Global alpha_cr and the analysis it calls for (first order, amplify or P-delta, full second order); utilisation table per example with method used; what U leaves out | Tab 1 (the 10 and 3 limits), Tab 5 (practice) |
| 5 | Next steps and points to confirm | Numbered actions first (critical combinations, model fixes, rerun), then the questions the engineer must confirm | Tab 5 (3D roof model: what to assume, what to run) |
| – | Sources | The model file and results, plus only the code clauses actually used | – |

## Conventions

- Bilingual (Vietnamese and English) with the same VI/EN toggle and language key as the textbook.
- Single self-contained .html file, offline, same styles and canvas renderer as the textbook.
- Each worked example: mode number, lambda, section, length and design forces in the figure overlay.
- Cite the textbook by tab and section name, never copy its theory into the case study.
- Mark assumptions the engineer has not confirmed as open questions in section 5.

- Write the load factor as alpha_cr (say once that GSA calls it lambda); define U, R, mode and member numbers in the terms box.
