# Research: sources/arch-packaging/mkinitcpio/test/meson.build

## Purpose
Defines Meson test orchestration for mkinitcpio's Bats test suite and optional kcov coverage collection/merge jobs.

## Important Symbols / Config
- Program discovery:
- `bats = find_program('bats', required: false)`
- `kcov = find_program('kcov', required: false)`
- Test list registry:
- `test_files = ['bash-completion', 'extglob', 'functions', 'mkinitcpio', 'parse_cmdline', 'zsh-completion']`
- Environment normalization:
- `test_env.set('LC_ALL', 'C.UTF-8')`
- `test_env.set('MESON_TEST', '1')`
- Guard clause:
- `if not bats.found() subdir_done() endif` skips test registration when Bats is unavailable.
- Per-test Bats execution:
- Uses `protocol: 'tap'`, `verbose: true`, `timeout: 600`, `suite: 'bats'`, and build-root workdir.
- Optional per-test coverage:
- Registers `coverage-<test>` tasks via `kcov --collect-only`, writes into `coverage-<test>` dirs, tracks dirs in `coverage_dirs`.
- Coverage merge stage:
- Registers `merge-coverage` using `kcov --merge ... coverage_dirs`.
- Ordering controls:
- `is_parallel: false`, `priority: -1000` ensure merge runs after collection tests.

## Dependencies
- Meson test framework and predefined variables (`project_source_root`, `project_build_root`, `test_env`).
- External tools: `bats` mandatory for tests; `kcov` optional for coverage suite.
- Test files expected at `test/cases/<name>.bats`.

## Integration Role
This is the test-suite entrypoint for Meson in the `test/` subtree. It bridges shell-based Bats tests into Meson's scheduler and reporting (TAP), while layering optional coverage generation for CI or local instrumentation.

## Risks
- Hidden pass state when `bats` is missing: `subdir_done()` prevents test registration entirely; environments can appear healthy without executing tests.
- Long timeout (`600s`) can slow feedback if hung tests occur.
- Coverage path args rely on expected path layout and `kcov` behavior; tool version differences can break merges.
- Coverage merge depends on `coverage_dirs` population; empty or partial population may produce incomplete aggregate coverage.

## Study Notes
- The build file cleanly separates test registration from optional coverage.
- Use of Meson `suite` labels (`bats`, `coverage`) supports targeted execution in CI.
- README guidance for single-test filtering aligns with this file's full-suite registration approach.
