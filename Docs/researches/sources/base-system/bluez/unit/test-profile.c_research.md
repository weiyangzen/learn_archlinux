# Research: sources/base-system/bluez/unit/test-profile.c

## Purpose
Tests sorting behavior for BlueZ profile lists (`btd_profile_sort_list`) under priority ordering, after-service dependencies, cycle handling, and randomized fuzz shuffles.

## Important Symbols / Config
- `struct test_config`/`struct test_data` describe fixture sets.
- Static fixture groups: `sort_priority`, `sort_after_service`, `sort_cycle`, `sort_fuzz`.
- Helpers: `make_profile_list`, `free_profile_list`, `shuffle_list`, `queue_peek_nth`, `btd_profile_sort` wrapper.
- Validation: `check_sort` ensures order constraints and optional cycle-break expectation.
- Tests: `test_sort` and `test_sort_fuzz`; fuzz path seeds RNG deterministically with loop index.

## Dependencies
- BlueZ core profile interfaces: `src/profile.h`, `src/adapter.h`.
- Queue and tester shared utilities.
- GLib random and list utilities.

## Integration Role
- Guards profile dependency resolution and startup ordering logic used by daemon profile management.
- Provides both canonical scenario checks and randomized dependency graph stress.

## Risks
- Fuzz scenario is pseudo-random but bounded and synthetic; may miss pathological graphs.
- Local reimplementation wrapper (`btd_profile_sort`) mirrors production API usage, but mismatch risk exists if internals change.
- Cycle handling expectations encoded by `cycle_break` string can be brittle if tie-breaking changes.

## Study Notes
- Useful to understand `priority` + `after_services` interplay and how BlueZ resolves order deterministically.
- Memory ownership is explicit (heap-copied profiles/UUID strings), good reference for queue lifecycle patterns.
