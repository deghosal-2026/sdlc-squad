# 07 — Fence, forward-pointers, release mechanics

> **Status (2026-11-28):** the fence is **decided**. D8 is resolved: 0.1.3 keeps its name
> and takes the larger scope (D8-b plus the pulled-in items below), as a recorded fence
> exception. Release mechanics are not started. Master table: [`README`](README.md).

## S1 — In scope / 0.2.0 / refused (under the recommended D8-b)

| Class | Items |
|---|---|
| **0.1.3: fixes** | E1–E11 (E3/E4-A via D9) |
| **0.1.3: tooling** | L1–L6 as scripts + `make` targets (D10-a); K9 inside L3; L9 calculators as scripts (D19-a); L10 scrubber; L12 staleness + L13 Mermaid inside L3; U7 `make new-skill`; L11 version stamp (if D17-a) |
| **0.1.3: docs** | L7, U5, U6 (optional), U3 phase 1 mapping page (D13-a), `LIMITATIONS.md` update when L1 lands |
| **0.1.3: evidence** | P1, P2, P4, P3 (TPM status/RAID + SDE PR/deploy), P5 (owner-run), P6 draft, P7 red-team fixtures |
| **0.1.3: generated** | U1 Agent Skills tree (if D11); P8 lite bundles; U9 gallery build (publish per D18) |
| **New roles (D23)** | NR1–NR11: four roles, nine skills, nine schemas, RACI to eight columns ([13](13-new-roles.md)) |
| **Pulled in (owner direction 2026-11-28; release name per D8)** | U2 `list` / `--org` / `init` · U11 `pack` · U4 Jira CSV exporter · U12 calendar export · K1 RAID + program-status + PR-description schemas · K3 ADR skill · K8 handoff section · K2 design-led mode (docs) · L14 throughput calculator · L15 provenance footer |
| **0.2.0 forward-pointers** | U2 `--copy` / `--context` / `doctor` / `lint`-`trace` wrappers (D1/D10) · U3 transforms · L8 regression harness · K1 remaining 9 schemas · K4 + K13 new skills · K14 OKR skill · K15 org intake mode · K5 EARS · K6 delta mode · K7 operating modes · K12 peer-review mode · U8 team pack (D18) · U10 output-language slot · L9 skills requiring calculators (D19) · machine-readable schema rules · P3 remainder |
| **Refused (charter)** | K10 numeric complexity scores · running or calling external tools (Spec Kit, OpenSpec, Kiro, Task Master) · IDE/runtime hooks shipped by the kit · multi-role "team" bundles in one session (BMAD-style) · research/web modes inside skills · code implementation commands · MCP servers or API clients · telemetry |

Still-open 0.1.1/0.1.2 forward-pointers not absorbed above: destination **binding**
(skills emitting per-destination contracts), the **artifact provenance footer**, the formal
**`[CONFIRM]`-resolution** convention, and **G5 Track 2** vendoring with attribution.

## S2 — What must not regress

1. **`[CONFIRM]` over invention.** The linter warns on zero markers but never pushes a model
   toward inventing, and never "fixes" an artifact by filling values.
2. **One role per session.** U1's generated skills each carry exactly one role.
3. **Evidence before status.** Every schema change re-runs its skills in the same change (the
   rule 0.1.2 missed, per E1/E2).
4. **Offline and inert.** Scripts read local files only, the kit makes no model calls, and
   nothing is installed into the user's hooks.
5. **Single sources of truth.** Linter rules are tested against the schemas (L2), and the
   load order is defined once (E7).

## S3 — Release mechanics (only when the work is done and the owner says go)

1. **Gate:** `make gate` green, extended with L5 checks, L6 dogfood, E7 test, and U1
   freshness if D11.
2. **Recorded runs present:** E2, P1, P2 (and the rest of P as decided) under
   `tests/results/`.
3. **Docs to release state:** `README.md` (status, skills table, layout), `PKG-README.md`,
   `ROADMAP.md` (a v0.1.3 milestone), `CHANGELOG.md` (entry in the same commit as each
   change), `docs/README.md` (index row for `0.1.3-plans/`), `docs/LIMITATIONS.md`,
   `docs/UPGRADING.md` (0.1.3 note: `my-org.md` untouched; schema changes listed).
4. **Version bump:** `pyproject.toml`, `sdlc_squad/__init__.py`.
5. **Security scans** (`make security`): release-time only.
6. **Build, `twine check`, upload, tag, GitHub release:** the owner runs these, or approves
   each step explicitly.

## Related

- [`../0.1.2-plans/07-scope-and-release.md`](../0.1.2-plans/07-scope-and-release.md): the
  prior fence and its forward-pointers
