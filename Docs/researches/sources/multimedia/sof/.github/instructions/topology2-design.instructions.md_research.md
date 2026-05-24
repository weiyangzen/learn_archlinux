# Research: sources/multimedia/sof/.github/instructions/topology2-design.instructions.md

Source group: `group-025671-f7c2b15fe02a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/.github/instructions/copilot.md`

**Purpose**
Defines repository-level behavior for GitHub Copilot, making `.agent/rules/` the authoritative policy source for all generated output.

**Important symbols / configuration**
- Mandatory directive to read `.agent/rules/` before any response.
- Priority override: `.agent/rules/` supersedes Copilot defaults.
- Policy domains explicitly covered:
  - coding style/standards
  - architecture constraints
  - security/privacy/compliance
  - testing/docs/review expectations
- Behavioral constraints:
  - follow existing patterns/utilities
  - avoid new dependencies/patterns unless rules allow
  - use conservative interpretation when uncertain

**Dependencies**
- Hard dependency on presence and quality of `.agent/rules/`.
- Implicit dependency on repository conventions already established in code and rule files.

**Integration role**
Acts as a top-level governance shim for AI-assisted contributions, ensuring generated code/comments align with local project policy rather than generic assistant behavior.

**Risks**
- If `.agent/rules/` is incomplete/ambiguous, “conservative” interpretation may slow or over-restrict contributions.
- Misalignment risk if contributors/tools ignore this instruction file.
- No conflict-resolution mechanism beyond “rules win,” which may hide nuance between rule sets.

**Study notes**
- This is policy orchestration, not implementation logic.
- Key audit check: whether `.agent/rules/` exists, is current, and maps to the listed governance domains.


## `sources/multimedia/sof/.github/instructions/topology2-design.instructions.md`

**Purpose**
Provides targeted authoring rules for ALSA topology v2 files under `tools/topology/topology2/**`, focused on consistency, reuse, safe IDs, routing correctness, and correct CMake target registration.

**Important symbols / configuration**
- Frontmatter:
  - `description`: design/update guidance for topology2
  - `applyTo`: `tools/topology/topology2/**`
- Core model primitives to use consistently:
  - `Class.*`, `Object.*`, `Define`, `IncludeByKey`
- Required top-level `.conf` ordering (7-step sequence from search dirs to routes).
- CMake tuple format requirements:
  - logical: `"input-conf;output-name;vars"`
  - CMake escaped semicolons: `\;`
- ID safety conventions:
  - unique PCM IDs and pipeline indexes
  - FE/BE pairing as `N` and `N+1`
  - SoundWire guideline: pipeline index = PCM ID × 10 (unless documented exception)
  - HDMI stride-10 rule (`N0` host, `N1` DAI)
- Platform override mechanism:
  - `IncludeByKey.PLATFORM`
  - keep tuning in `platform/intel/*.conf`
  - listed platform keys: `tgl`, `adl`, `mtl`, `lnl`, `ptl`, `nvl`
- CMake placement map for target families across `production/` and `development/`.

**Dependencies**
- Depends on topology2 README and existing in-tree topology class/object patterns.
- Depends on build tooling behavior (alsatplg preprocessing + `topologies2` build target).
- Depends on platform override files and target list files in `production/` / `development/`.

**Integration role**
Functions as design contract between topology authoring and build-system registration, reducing topology drift and preventing ID/routing errors across board/platform variants.

**Risks**
- High collision risk when combining SDW/DMIC/HDMI/deep-buffer/compress overrides if uniqueness checks are missed.
- Wrong `tplg-targets-*.cmake` placement can break generation/discoverability for specific platform families.
- Route endpoint mismatches against declared widgets can create invalid/unstable compiled topologies.
- Exceptions (e.g., nonstandard SoundWire indexing) require explicit documentation; undocumented deviations become maintenance hazards.

**Study notes**
- Most actionable checks are structural (file order, ID math, route endpoint existence, target-file placement).
- This file is prescriptive and implementation-adjacent; useful as a review checklist for topology PRs.

