# Group Research Trace: group-000622-3576293d7c1a

## Scope Summary
Group `group-000622-3576293d7c1a` covers the `sources/base-system/attr/test` test infrastructure: ignore policy, Automake wiring, user documentation, main xattr test specification, custom Perl runner, and output-normalization helper.

## Group-Level Observations
- The test stack is intentionally text-driven (`*.test` + Perl harness), with deterministic output controls (`LC_MESSAGES=C`, sort helper).
- Integration is anchored by Automake `TEST_LOG_COMPILER=test/run`, so harness behavior directly defines test semantics.
- Main fragility points are environment-dependent diagnostics, filesystem capability differences, and privilege-handling branches.

## Per-File Research Docs Written
- `sources/base-system/attr/test/.gitignore` -> `Docs/researches/sources/base-system/attr/test/.gitignore_research.md`
- `sources/base-system/attr/test/Makemodule.am` -> `Docs/researches/sources/base-system/attr/test/Makemodule.am_research.md`
- `sources/base-system/attr/test/README` -> `Docs/researches/sources/base-system/attr/test/README_research.md`
- `sources/base-system/attr/test/attr.test` -> `Docs/researches/sources/base-system/attr/test/attr.test_research.md`
- `sources/base-system/attr/test/run` -> `Docs/researches/sources/base-system/attr/test/run_research.md`
- `sources/base-system/attr/test/sort-getfattr-output` -> `Docs/researches/sources/base-system/attr/test/sort-getfattr-output_research.md`
