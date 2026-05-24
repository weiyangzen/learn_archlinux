# Research: sources/graphics/wayland-protocols/tests/build-pedantic.c.in

Source group: `group-022221-a0d043c8ab1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/tests/build-cxx.cc.in`
- **Purpose**: Template source for C++ compile-time smoke tests of generated protocol headers.
- **Important symbols/config**:
  - `#include "@PROTOCOL_CLIENT_INCLUDE_FILE@"` and `#include "@PROTOCOL_SERVER_INCLUDE_FILE@"` are placeholder tokens replaced at build time.
  - Minimal `main()` only suppresses unused-arg warnings.
  - `using namespace std;` ensures basic C++ context; no runtime protocol behavior is exercised.
- **Dependencies**: Resolved generated headers from scanner output; C++ compiler flags are supplied by Meson.
- **Integration role**: Used by `meson.build` via `custom_target(... input: 'build-cxx.cc.in' ...)` to instantiate per-protocol C++ test sources.
- **Risks/limits**:
  - Verifies include/compile compatibility only, not semantic correctness.
  - If replacement paths are wrong, failures look like include errors rather than scanner logic issues.
- **Study notes**: This is intentionally minimal; value comes from being instantiated many times against all protocol variants.

## `sources/graphics/wayland-protocols/tests/build-pedantic.c.in`
- **Purpose**: Template source for strict C99 pedantic compile tests of generated headers.
- **Important symbols/config**:
  - Same include placeholders as C++ template.
  - Designed to compile under `-std=c99 -pedantic -Wall -Werror`.
- **Dependencies**: Generated client/server headers and generated `private-code` C source for symbol completeness during link.
- **Integration role**: Materialized per protocol in `meson.build` and built as executable test target.
- **Risks/limits**:
  - Compile/link smoke test only; no runtime protocol API exercise.
  - Pedantic mode can surface compiler-version-specific warnings that break CI.
- **Study notes**: This is the stricter ABI/header hygiene gate compared to the C++ include test.

## `sources/graphics/wayland-protocols/tests/meson.build`
- **Purpose**: Defines the protocol scanner test matrix and buildability checks across all listed protocol XML files.
- **Important symbols/config**:
  - `prog_scan_sh = find_program('scan.sh')`
  - `libwayland = [dependency('wayland-client'), dependency('wayland-server')]`
  - Two-pass architecture:
    1. Generate per-protocol artifacts (`client-header`, `server-header`, `private-code`) via `custom_target` and `prog_scanner --strict`.
    2. Build per-protocol test executables from templates (`build-pedantic.c.in`, `build-cxx.cc.in`) using `replace.py`.
  - Maps/dicts (`protocol_code`, `protocol_client_header`, `protocol_server_header`, `protocol_replace_command`) cache generated targets/commands.
  - Dependency stitching: `protocol_deps` adds required dependency protocol code objects when present.
  - Special case: skips C++ test for files containing `xdg-foreign-unstable-v1`.
- **Dependencies**:
  - Meson features: `custom_target`, `executable`, `test`, `add_languages`, `fs.name`, `join_paths`.
  - External tools: scanner executable (`prog_scanner`), Python replacer script, shell scanner wrapper.
  - System libs: Wayland client/server development deps.
- **Integration role**: Central orchestrator for protocol validation in CI/build; enforces scanner strictness and compiler compatibility of generated outputs.
- **Risks/limits**:
  - Relies on naming convention (`split('.')` first token) for base filename; unusual filenames could collide.
  - `replace.py` does raw string substitution; no validation that tokens were actually replaced.
  - C++ coverage intentionally incomplete due to explicit skip condition.
- **Study notes**: Key to understand why failures may appear in generation, replacement, compile flags, or protocol dependency ordering; triage starts by identifying pass 1 vs pass 2 failure.

## `sources/graphics/wayland-protocols/tests/replace.py`
- **Purpose**: Small template expander used by Meson custom targets to replace `@TOKEN@` placeholders.
- **Important symbols/config**:
  - CLI contract: `execpath, inpath, outpath, *dict_list = sys.argv`
  - Builds `dictionary` from alternating key/value args.
  - Replaces all `@{key}@` occurrences in input buffer and writes output file.
- **Dependencies**: Python 3 stdlib only (`sys`).
- **Integration role**: Injects generated absolute header paths into `.in` test templates before compilation.
- **Risks/limits**:
  - No argument-count validation (odd key/value list can crash unpacking).
  - No context manager usage; file handles are manually closed.
  - Global string replace may replace unintended matches if token names overlap content.
- **Study notes**: Extremely lightweight by design; adequate for controlled templates in this test directory.

## `sources/graphics/wayland-protocols/tests/scan.sh`
- **Purpose**: Smoke-check scanner subcommands against a protocol XML input.
- **Important symbols/config**:
  - `#!/bin/sh -e`: fail fast on command errors.
  - Requires `SCANNER` env var; exits `77` (skip) when absent.
  - Executes:
    - `client-header --strict`
    - `server-header --strict`
    - `private-code --strict`
    - `public-code --strict`
    with output to `/dev/null`.
- **Dependencies**: POSIX shell; scanner binary path supplied by Meson via environment.
- **Integration role**: Invoked as Meson `test()` per protocol before/alongside compile tests, validating scanner mode support under strict parsing.
- **Risks/limits**:
  - Only checks command success, not generated artifact content.
  - Positional `$1` assumes caller always provides protocol path.
- **Study notes**: Exit code `77` is intentional test-skip signaling, useful when diagnosing missing scanner setups.

