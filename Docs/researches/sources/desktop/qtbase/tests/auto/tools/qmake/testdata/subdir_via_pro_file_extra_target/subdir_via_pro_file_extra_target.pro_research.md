# Research: sources/desktop/qtbase/tests/auto/tools/qmake/testdata/subdir_via_pro_file_extra_target/subdir_via_pro_file_extra_target.pro

Source group: `group-016611-0dba4e271151`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/subdir_via_pro_file_extra_target/subdir.pro`

- **Purpose:** Defines a `subdirs` project that includes one child (`simple`) and adds a custom recursive target (`extratarget`) to validate target propagation in subdir-style qmake projects.
- **Important symbols/config:**
  - `TEMPLATE = subdirs`: enables subproject orchestration behavior.
  - `SUBDIRS = simple`: child project list.
  - `extratarget.CONFIG = recursive`: marks custom target as recursive across subdirs.
  - `extratarget.recurse = $$SUBDIRS`: recurse exactly through configured children.
  - `extratarget.recurse_target = extratarget`: invokes same target name in each child.
  - `QMAKE_EXTRA_TARGETS += extratarget`: registers the custom target into generated build rules.
- **Dependencies:** Relies on qmake’s `subdirs` template semantics and on a valid `simple` subproject being present and target-compatible.
- **Integration role:** Serves as test fixture input for qmake auto-tests, specifically behavior of recursive extra targets in a standard subdirs tree.
- **Risks/edge cases:** If child projects do not define/handle `extratarget`, recursive invocation may no-op or fail depending on generator/toolchain behavior; target-name collisions are also possible.
- **Study notes:** Verify generated Makefile/Ninja rules include `extratarget` and that calling it traverses `simple` in order expected by qmake.

## FILE: `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/subdir_via_pro_file_extra_target/subdir_via_pro_file_extra_target.pro`

- **Purpose:** Top-level `subdirs` project for the test case where `SUBDIRS` points to a `.pro` file (`subdir.pro`) rather than a plain directory token, while still using the same recursive extra target pattern.
- **Important symbols/config:**
  - `TEMPLATE = subdirs`
  - `SUBDIRS = subdir.pro`: explicit `.pro` entry (key variation under test).
  - `extratarget.*` and `QMAKE_EXTRA_TARGETS += extratarget`: identical recursive custom-target wiring as sibling fixture.
- **Dependencies:** Depends on qmake correctly resolving `.pro` entries in `SUBDIRS` and loading `subdir.pro`, which itself references further subprojects.
- **Integration role:** Validates “subdir via pro file” recursion path in qmake testdata; likely paired with the previous file to compare behavior when recursion begins from a `.pro`-listed child.
- **Risks/edge cases:** Path resolution and recursion graph differences across generators/platforms; mis-resolution of `subdir.pro` would break the recursive extra target chain.
- **Study notes:** Compare generated rules and runtime behavior against directory-based `SUBDIRS` setups; confirm `extratarget` propagates through `subdir.pro` into its children.

