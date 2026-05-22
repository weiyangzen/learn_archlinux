# Group Research Trace: `group-000008-8ac4ed591d95`

## Scope Summary
This group covers four Bash test files in `arch-install-scripts/test` that validate helper behavior from `fstab-helpers` and rely on a shared local test harness (`test/common`).

## Group-Level Findings
- Test architecture is lightweight: each test script sources helper library + common harness and performs direct command/assertion checks.
- Coverage areas in this group:
- Escaping/unescaping (`mangle` / `unmangle`).
- Comma-separated mount option mutation/query/normalization (`optstring_*`).
- Base-constrained numeric validation (`valid_number_of_base`).
- Cross-cutting risk: `ASSERT_streq` currently prints diagnostics but does not increment global failure state, which can hide assertion failures from exit status.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/arch-install-scripts/test/common_research.md`
- `Docs/researches/sources/arch-packaging/arch-install-scripts/test/test_mangle_research.md`
- `Docs/researches/sources/arch-packaging/arch-install-scripts/test/test_option_twiddling_research.md`
- `Docs/researches/sources/arch-packaging/arch-install-scripts/test/test_valid_number_of_base_research.md`

## Manifest Mapping
- `sources/arch-packaging/arch-install-scripts/test/common`
- `sources/arch-packaging/arch-install-scripts/test/test_mangle`
- `sources/arch-packaging/arch-install-scripts/test/test_option_twiddling`
- `sources/arch-packaging/arch-install-scripts/test/test_valid_number_of_base`
