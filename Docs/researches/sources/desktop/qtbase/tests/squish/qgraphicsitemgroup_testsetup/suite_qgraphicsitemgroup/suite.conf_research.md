# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/suite.conf

Source group: `group-017419-6bc120d7be06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/suite.conf`

### Purpose
Defines the Squish test-suite configuration for the `qgraphicsitemgroup` AUT (application under test). It tells Squish how to run and structure this suite.

### Important Symbols / Configuration
- `AUT=qgraphicsitemgroup`  
  Targets the `qgraphicsitemgroup` test application/binary.
- `LANGUAGE=JavaScript`  
  Test scripts in this suite are written in Squish JavaScript.
- `OBJECTMAPSTYLE=script`  
  Uses script-based object map handling rather than an external/shared map style.
- `TEST_CASES=...`  
  Ordered list of cases:
  - `tst_startingState`
  - `tst_creatingGroups`
  - `tst_mergeGroups`
  - `tst_dismantleGroup`
  - `tst_ungroup`
  - `tst_scaleAndRotation`
  - `tst_monkeyTesting`
- `VERSION=3`  
  Suite config format/version marker for Squish.
- `WRAPPERS=Qt`  
  Enables Qt wrapper support for UI object interaction.

### Dependencies
- Squish runner/tooling with Qt wrapper support.
- The `qgraphicsitemgroup` AUT must be buildable/runnable in the test environment.
- Corresponding test-case scripts/directories named in `TEST_CASES`.

### Integration Role
This file is the suite entrypoint metadata consumed by Squish. It binds AUT + wrapper + script language + test case list, so CI/local test orchestration can discover and execute the graphics-item-group behavioral tests consistently.

### Risks / Fragility
- Hard-coded `TEST_CASES` list can drift from filesystem (missing/renamed tests break runs).
- `AUT` name coupling to build artifacts can fail across platform/build-config naming differences.
- `OBJECTMAPSTYLE=script` may increase maintenance burden if UI object identifiers change frequently.
- `tst_monkeyTesting` may introduce nondeterminism/flakiness depending on implementation and environment.

### Study Notes
- Use this file first to map the test surface area and expected execution order.
- Next step for deeper research: inspect each listed `tst_*` script to extract exact graphics-group invariants (group creation/merge/ungroup/transform semantics).
- Check how AUT is launched in surrounding Squish setup to understand environment assumptions (display backend, timing, object names).

