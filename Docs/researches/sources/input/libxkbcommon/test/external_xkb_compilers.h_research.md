# Research: sources/input/libxkbcommon/test/external_xkb_compilers.h

Source group: `group-022748-c4cad2eff753`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/test/atom.c`
- **Purpose**: Stress/regression tests for atom table intern/lookup behavior (`atom_intern`, `atom_text`), including substring atoms, empty strings, and randomized collision-heavy inputs.
- **Important symbols/config**: `INTERN_LITERAL`, `LOOKUP_LITERAL`, `random_string()`, `test_random_strings()`, `XKB_ATOM_NONE`, CLI seed arg (`argv[1]` or `time(NULL)`).
- **Dependencies**: Internal atom API (`atom.h`), shared test harness (`test_init`, `streq`, asserts), libc RNG/time.
- **Integration role**: Validates low-level atom storage correctness used by parser/context intern tables across the library.
- **Risks**: Randomized test can be flaky without seed capture; collision path correctness depends on strict length-aware comparison (`strncmp` + explicit length).
- **Study notes**: Good repro pattern: logs PRNG seed and dumps failing randomized corpus for post-mortem.

## `sources/input/libxkbcommon/test/buffercomp.c`
- **Purpose**: Large conformance/regression suite for keymap compilation from in-memory buffers, serialization, format conversion (V1/V2), and golden output matching.
- **Important symbols/config**: `compile_buffer()` wrapper with optional custom `xkb_keymap_compile_flags`; `test_compile_output*`; `GOLDEN_TESTS_OUTPUTS`; CLI `update` and `--seed`.
- **Coverage areas**: Encoding/BOM handling, float/int grammar and overflow, include recursion/path expansion/default maps, keycode bounds/aliases, masks, interpret syntax, group/level indices, multi-keysym/action syntax, Unicode/string keysyms, modifier maps, escapes, overlays, extended layout indices, legacy action compatibility, roundtrip checks.
- **Dependencies**: Core `xkbcommon` API (`xkb_keymap_new_from_buffer`, serialization), many test helpers from `test/common.c`, test data under `test/data/keymaps/`.
- **Integration role**: Primary parser/serializer safety net; guards behavior for strict vs lenient compile modes and cross-format degradation rules.
- **Risks**: Heavy reliance on golden files can hide semantic regressions if outputs are mass-updated blindly; randomized keycode fuzz section depends on seed for reproducibility.
- **Study notes**: This file encodes many historical bug regressions (leaks, OOB/overflow, null-termination edge cases); treat it as executable spec for parser semantics.

## `sources/input/libxkbcommon/test/common.c`
- **Purpose**: Shared test utilities for context setup, keymap compilation paths, file IO, RMLVO building, output comparison, and key sequence validation.
- **Important symbols/config**: `test_init`, `test_get_context`, `test_compile_*`, `test_compile_output2`, `test_key_seq_va`, `xkb_rules_names_to_rmlvo_builder`, `TEST_KEYMAP_COMPILE_FLAGS`, `TEST_KEYMAP_SERIALIZE_FLAGS`.
- **Dependencies**: Public `xkbcommon` API + internal helpers (`darray`, `rules.h`, utils); optional tools printing (`HAVE_TOOLS`).
- **Integration role**: Core plumbing for nearly all test binaries; centralizes golden-file logic and roundtrip checks.
- **Risks**: Environment-sensitive behavior (`top_srcdir`, include paths) can affect reproducibility; capped file-read size (1 MiB) is intentional but constraining.
- **Study notes**: `test_compile_output2` is the key harness function to understand expected success/failure semantics and update-vs-verify flow.

## `sources/input/libxkbcommon/test/compose-iter.c`
- **Purpose**: Reference implementation for traversing compose table entries in lexicographic sequence order.
- **Important symbols/config**: `for_each_helper` recursive traversal over compose trie-like node layout (`lokid`, `eqkid`, `hikid`), `COMPOSE_MAX_LHS_LEN`, `xkb_compose_table_for_each`.
- **Dependencies**: Internal compose table/node representation (`src/compose/table.h` via header), `darray`.
- **Integration role**: Used in tests (not production API) to cross-check iterator correctness and deterministic ordering.
- **Risks**: Recursion depth tied to compose sequence depth; correctness depends on internal node ordering invariants.
- **Study notes**: Builds temporary `xkb_compose_table_entry` views using internal utf8 storage offsets.

## `sources/input/libxkbcommon/test/compose-iter.h`
- **Purpose**: Test-only iterator interface for compose table traversal.
- **Important symbols/config**: `xkb_compose_table_iter_t`, `xkb_compose_table_for_each`.
- **Dependencies**: Internal compose table type (`src/compose/table.h`).
- **Integration role**: Small adapter API consumed by `compose.c` roundtrip/traversal tests.
- **Risks**: Exposes internal structures; unsuitable as stable external API.
- **Study notes**: Contract promises lexicographic LHS order, not file-order preservation.

## `sources/input/libxkbcommon/test/compose.c`
- **Purpose**: Comprehensive compose-table/state test suite: parser encoding rules, sequence semantics, conflicts/overrides, locale loading, traversal, escaping, random roundtrips.
- **Important symbols/config**: `test_compose_seq_va`, `test_compose_seq_buffer`, `test_traverse`, `test_roundtrip`, seed + quickcheck loop CLI args, environment sanitization (`clearenv`/`unsetenv`), `RUNNING_VALGRIND` loop reduction.
- **Dependencies**: `xkbcommon-compose` public API + internal compose parser/dump/escape utilities; test helpers and text shuffle utilities.
- **Integration role**: Validates compose engine behavior end-to-end from table compilation to runtime state machine transitions.
- **Risks**: Randomized/traversal quickcheck depends on seed and loop count; locale-dependent tests can vary by system locale installation.
- **Study notes**: Strong regression focus on malformed encodings, escaping edge cases, and deterministic traversal equivalence between reference and iterator APIs.

## `sources/input/libxkbcommon/test/context.c`
- **Purpose**: Tests context initialization and include-path resolution under varied environment configurations.
- **Important symbols/config**: Env snapshot/restore (`buffer_env`, `restore_env`), temp dir tracking (`maketmpdir`, `unmakedirs`), tests for `XKB_CONFIG_ROOT`, XDG/HOME fallback ordering, delayed include initialization.
- **Dependencies**: `xkb_context_*` API, shared test directory helpers, filesystem/env syscalls.
- **Integration role**: Verifies discovery precedence and fallback behavior that determines where keymap data is sourced.
- **Risks**: Environment-heavy; failures can be host/config dependent. Fixed-size caches (`dirnames[64]`, `environment[64]`) assume bounded usage.
- **Study notes**: `test_delayed_includes` documents lazy include-path initialization semantics and “too late to change env” behavior after first include-path API usage.

## `sources/input/libxkbcommon/test/evdev-scancodes.h`
- **Purpose**: Vendored snapshot of Linux input key/button scancode defines for test portability.
- **Important symbols/config**: Large `KEY_*`/`BTN_*` macro set; `KEY_MIN_INTERESTING`, `KEY_MAX`, `KEY_CNT`.
- **Dependencies**: None at runtime; compile-time macro definitions.
- **Integration role**: Stabilizes test references to evdev key constants without depending on host kernel header version.
- **Risks**: Snapshot drift vs modern kernel headers may miss new codes or semantic updates.
- **Study notes**: Explicitly narrowed/modified from Linux headers for libxkbcommon test use.

## `sources/input/libxkbcommon/test/extensions-directories.c`
- **Purpose**: Tests extension directory layering (versioned/unversioned) for layouts/options and optional xkbregistry metadata visibility.
- **Important symbols/config**: Env vars `XKB_CONFIG_UNVERSIONED_EXTENSIONS_PATH`, `XKB_CONFIG_VERSIONED_EXTENSIONS_PATH`, `XKB_CONFIG_ROOT`, `XKB_CONFIG_EXTRA_PATH`; include-path order assertions; optional `HAS_XKBREGISTRY` checks.
- **Dependencies**: `xkbcommon` keymap/rules APIs, evdev scancode constants, optional `xkbregistry` + libxml.
- **Integration role**: Validates packaging model where extension bundles augment/override root config and registry exposure.
- **Risks**: Requires specific test data directory shape (`p1/p2/p3`); registry checks compile-conditionally and may differ across builds.
- **Study notes**: Confirms precedence chain: versioned extension dirs first, then unversioned, then base root.

## `sources/input/libxkbcommon/test/external_xkb_compilers.h`
- **Purpose**: Helper implementations to invoke external compilers (`xkbcomp`, `kbvm`) via subprocess pipes for interoperability tests.
- **Important symbols/config**: `compile_with`, `compile_with_xkbcomp`, `compile_with_kbvm`; POSIX spawn/pipe wiring; `SETUP_FAILURE`; include-path argument construction.
- **Dependencies**: POSIX APIs (`pipe`, `posix_spawnp`, `dup2`, `waitpid`, signals), `darray` for stdout capture.
- **Integration role**: Provides bridge for third-party compiler roundtrip/compat tests in the same harness style as internal compiler checks.
- **Risks**: Process I/O deadlock risk mitigated by explicit close/EOF handling; assumes external binaries exist in `PATH`.
- **Study notes**: Environment passed as minimal (`envp = { NULL }`), which is deliberate isolation but may affect compiler behavior needing env context.

