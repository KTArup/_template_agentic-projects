# <Project> steel connections (template)

Created by: Kiet Tran

Copy this file to `<Project>_steel_connections.md` and replace every `<...>`. Give the drawing number
and page for each rule. Keep **Verified** (read on the drawing or measured in the IFC) separate from
**Assumed**.

## Workflow branch and proposal basis

- Branch: `<reconstruction / proposal / mixed; identify the families for each>`.
- Knowledge run and source priority: `<run ID; standards-first or projects-first>`.
- Model hash, units and in-scope node/member ends: `<...>`.
- Load-transfer intent, code, grades, fabrication/erection constraints: `<known facts and sources>`.
- Missing information: `<unknown values; do not invent them>`.

For a proposal, follow `../agentic-gsa10.2-toolkit/docs/connection-proposals.md`. Preserve prior
proposal/review revisions when new references arrive.

## Proposal candidates and applicability (when details are missing)

| Joint family / node-member scope | Candidate / alternative | Source rule / drawing / page | Why applicable / differences | Proposed dimensions / assumptions | Pending checks | Status / reviewer evidence |
|---|---|---|---|---|---|---|
| `<family and IDs>` | `<type; reason for selection>` | `<current-project / standard / analogy / generic>` | `<shape, angle, hierarchy, alignment, load path>` | `<separate from verified facts>` | `<capacity, standard validity, fit, erection>` | `<proposed / needs_information / geometry_checked / engineer_reviewed>` |

## Scope coverage

| In-scope family / node-member ends | Proposed and drawn | Unresolved and reason | Outside scope |
|---|---|---|---|
| `<IDs or explicit group definition>` | `<IDs / count / viewer targets>` | `<IDs / count / reason>` | `<exclusions>` |

Every in-scope end must be accounted for; geometry_checked/engineer_reviewed does not mean
capacity verified or approved for construction.

## Sources

| File | Kind | Pages / zones | Read on |
|---|---|---|---|
| `<project> connection.pdf` | Connection drawings | `<n>` pages | `<date>` |
| `<project> IFC\<file>.ifc` | Fabricator model (reference only) | `<zones>` | `<date>` |
| `<model>.gwb` | GSA model (snapshot sha256 `<first 12>`) | n/a | `<date>` |

## Member naming and hierarchy

- Section name pattern: `<prefix>-<zone>-<type>_<n>`, e.g. `<examples>`.
- Hierarchy (highest first), as schedule `welded_nodes.member_hierarchy`:
  `<column/stub/post> > <main truss> > <secondary truss> > <main beam> > <edge beam> > <secondary beam> > <bracing>`.
- Truss roles (`truss_roles`): top `<patterns>`, bottom `<patterns>`, diagonal `<patterns>`, vertical `<patterns>`.

## Rules found on the drawings

| Topic | Rule | Drawing / page | Verified or assumed |
|---|---|---|---|
| Truss node continuity | `<which member runs through, which stops>` | | |
| Section transition (clearance, taper, plates) | `<min(200, 0.5 H1)?, 1:4, stf1, end plate>` | | |
| Kinked chord | `<bent on the bisector plane, then taper>` | | |
| Local enlargement (side by alignment) | `<which member grows, to what; top-aligned grows down>` | | |
| Crossing chords | `<H2,3 = H1?>` | | |
| Edge beam | `<continuous? splices? where?>` | | |
| End-plate splices | `<table: type, sections, plate, bolts, ribs, MIN distance>` | | |
| Column heads and bases | `<stub, cap, base plate, anchors, RC stop level>` | | |
| Bolted rows (fin plates, bracing) | `<table and marks>` | | |
| Pinned in GSA but not released | `<BAR elements are pinned>` | | |

## Schedule

- Path: `data/outputs/connections/<NAME>_connection_schedule.json` (local data, not committed).
- Keys used: `rows`, `welded_nodes` (`member_hierarchy`, `truss_roles`, `transitions`,
  `enlargements`, `widen_landing_roles`), `end_plate_splices`, `column_bases`,
  `standard_fin_plates`.

## Viewer and checks

- Registry entry `<NAME>` in `data/outputs/connections/viewer_registry.json` with `expect` counts.
- Last build: `<date>`, counts `<assigned, transitions, splices, enlargements, bases>`.
- Typical joints exported with `gsa-toolkit connection-drawings`: `<targets>`.

## Not applied, gaps and assumptions

- `<rule not modelled and why>`
- `<missing drawing (e.g. splice keyplan) and the assumption used instead>`
