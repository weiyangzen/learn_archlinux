# Group Research: group-000420-96bbd3bc3301

## Scope Summary
This group covers three legal license text files under `sources/arch-packaging/packages/dbus/LICENSES/`. All are plain text canonical license bodies used for package compliance and redistribution documentation rather than runtime behavior.

## Group-Level Observations
- The set mixes permissive (`0BSD`), reciprocal copyleft (`GPL-2.0-or-later`), and condition-heavy permissive/patent-aware (`AFL-2.1`) licenses.
- These files integrate with packaging and audit pipelines, not build/runtime execution.
- Primary risk area is metadata/license-expression mismatch or omission in redistribution artifacts, not code defects.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/dbus/LICENSES/0BSD.txt_research.md`
- `Docs/researches/sources/arch-packaging/packages/dbus/LICENSES/AFL-2.1.txt_research.md`
- `Docs/researches/sources/arch-packaging/packages/dbus/LICENSES/GPL-2.0-or-later.txt_research.md`
