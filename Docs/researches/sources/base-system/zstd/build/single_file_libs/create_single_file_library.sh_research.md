# Research: sources/base-system/zstd/build/single_file_libs/create_single_file_library.sh

Source group: `group-009550-7b8fd7949315`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/build/single_file_libs/.gitignore`
- Purpose: ignores generated amalgamated outputs (`zstddeclib.c`, `zstdenclib.c`, `zstd.c`, `zstd.h`, `zstd_errors.h`) and temp test artifacts (`temp*`).
- Important config: broad `temp*` pattern catches test binaries/wasm files from build scripts.
- Dependencies: coupled to file names produced by `create_single_file_*` and `build_*_test.sh`.
- Integration role: keeps this helper directory clean during repeated generation/testing cycles.
- Risks: if tooling output names change, ignore coverage may become stale; `temp*` could hide unintended files if similarly prefixed.
- Study notes: this indicates expected generated deliverables and validates intended script outputs.

## `sources/base-system/zstd/build/single_file_libs/README.md`
- Purpose: usage guide for generating and integrating single-file Zstd decoder/full library.
- Important symbols/configuration: canonical `combine.py` invocations with `-r`, `-x legacy/zstd_legacy.h`, optional `-k zstd.h` for full library flow.
- Dependencies: assumes `combine.py`, source tree under `../../lib`, and example programs in `examples/`.
- Integration role: documents supported workflows (`create_single_file_decoder.sh`, `create_single_file_library.sh`, and test scripts).
- Risks: documentation can drift from scripts (notably README full-library command uses `-k zstd.h`, script currently does not).
- Study notes: useful baseline for expected artifact size/intent and for checking whether script behavior matches documented API-header handling.

## `sources/base-system/zstd/build/single_file_libs/build_decoder_test.sh`
- Purpose: end-to-end validation for decoder amalgamation (`zstddeclib.c`), native compile/run, and optional wasm compile.
- Important symbols/configuration: `OUT_FILE=tempbin`, `OUT_WASM=temp.wasm`, `IN_FILES=examples/emscripten.c`, strict flags `-Wall -Wextra -Wshadow -Werror -Os -g0`.
- Dependencies: `create_single_file_decoder.sh`, `cc`, optional `emcc` or `docker` (`emscripten/emsdk:latest`).
- Integration role: CI-style smoke test for generated decoder usability on native and Emscripten toolchains.
- Risks: `CC_FLAGS` is defined inside `emscripten_emcc_build` but reused in `emscripten_docker_build`; docker-only path may run without intended flags. Also uses `which` and no cleanup trap for early failures.
- Study notes: test success criteria are clear and sequential; good file to inspect when validating portability regressions.

## `sources/base-system/zstd/build/single_file_libs/build_library_test.sh`
- Purpose: validates full-library amalgamation (`zstd.c`) with roundtrip compile/run and optional wasm compile.
- Important symbols/configuration: `ZSTD_SRC_ROOT=../../lib`; `IN_FILES="zstd.c examples/roundtrip.c"`; native compile uses `-pthread`.
- Dependencies: `create_single_file_library.sh`, `cc`, optional `emcc`/`docker`, source headers `zstd.h` and `zstd_errors.h`.
- Integration role: verifies generated full library can link and execute with sample program using public headers.
- Risks: same `CC_FLAGS` scope issue in docker-only path; test copies headers into `examples/` and does not remove them; depends on relative layout.
- Study notes: confirms expected consumer model (generated `.c` + external header) even if amalgamation command details vary.

## `sources/base-system/zstd/build/single_file_libs/combine.py`
- Purpose: primary amalgamation engine; recursively inlines quoted local includes into one output file.
- Important symbols/configuration: `roots`, `excludes` (`-x` => emit `#error`), `keeps` (`-k` => preserve include), `keep_pragma` (`-p`), dedupe set `found`.
- Dependencies: Python 3.8+ style usage, `argparse`, `pathlib`, regex-based include/pragma parsing; input files must exist in configured roots or parent dirs.
- Integration role: foundation tool used by create scripts and documented commands to produce distributable single-file sources.
- Risks: `roots` is a `set` (iteration order not guaranteed) so ambiguous include resolution across multiple roots can be non-deterministic; warnings for unresolved exclude/keep may hide config mistakes; closes `destn` in `finally` (includes `stdout` case).
- Study notes: behavior around `-x` vs `-k` is central; this script encodes policy decisions for how unsupported/optional components are surfaced.

## `sources/base-system/zstd/build/single_file_libs/combine.sh`
- Purpose: shell fallback amalgamation tool when modern Python is unavailable.
- Important symbols/configuration: mutable lists `ROOTS`, `XINCS`, `KINCS`, `FOUND`; `PONCE` controls `#pragma once` retention; `getopts` mirrors Python tool flags.
- Dependencies: `grep`, `sed`, `realpath` (with Python fallback), POSIX shell behavior; uses pattern matching helpers for portability.
- Integration role: compatibility path used by create scripts on older systems.
- Risks: string-list approach is fragile for spaces/special chars (explicit TODO); complex `list_has_item`/globbing escape logic is subtle and shell-dependent; slower and harder to reason about than Python version.
- Study notes: useful for portability archaeology; functionally parallels `combine.py` but with more edge-case risk.

## `sources/base-system/zstd/build/single_file_libs/create_single_file_decoder.sh`
- Purpose: generates `zstddeclib.c` by selecting Python amalgamator when available, else shell fallback.
- Important symbols/configuration: `ZSTD_SRC_ROOT=../../lib`; generation command excludes `legacy/zstd_legacy.h`.
- Dependencies: `python3` version probe (`>=3.8`), executable `combine.py`/`combine.sh`, input `zstddeclib-in.c`.
- Integration role: canonical entrypoint for decoder artifact generation (also called by decoder test script).
- Risks: relative paths assume invocation from this directory; no explicit `set -e`, so correctness depends on manual `$?` checks.
- Study notes: quickest reproduction command for decoder output in local research/experiments.

## `sources/base-system/zstd/build/single_file_libs/create_single_file_library.sh`
- Purpose: generates full amalgamated `zstd.c` with Python-first, shell-fallback strategy.
- Important symbols/configuration: same flow as decoder script; excludes `legacy/zstd_legacy.h`.
- Dependencies: `python3`/shell tool, `zstd-in.c`, source tree under `../../lib`.
- Integration role: primary generation entrypoint used by full-library tests.
- Risks: command does not pass README-documented `-k zstd.h`; behavior may diverge from documented “keep public header external” pattern.
- Study notes: compare output/use with README and test script to verify intended header management policy.

## `sources/base-system/zstd/build/single_file_libs/zstd-in.c`
- Purpose: template translation unit listing compile-time defines and component `.c` includes for full Zstd amalgamation.
- Important symbols/configuration: disables legacy (`ZSTD_LEGACY_SUPPORT 0`) and asm (`ZSTD_DISABLE_ASM 1`), controls tracing/debug, sets xxHash namespace, enables multithread except Emscripten.
- Dependencies: relies on many internal implementation files under `common/`, `compress/`, `decompress/`, `dictBuilder/`; requires `zstd_deps.h` with `ZSTD_DEPS_NEED_MALLOC` and `ZSTD_DEPS_NEED_MATH64`.
- Integration role: source manifest for `combine.py`; defines what features end up baked into `zstd.c`.
- Risks: compile-feature toggles are centralized here, so mismatches with consumer expectations (threading/legacy/asm) surface only after regeneration; conditional include of `zstdmt_compress.c` ties behavior to preprocessor environment.
- Study notes: this file is the most important place to audit feature footprint and portability of generated full library.

## `sources/base-system/zstd/build/single_file_libs/zstddeclib-in.c`
- Purpose: template translation unit for decoder-only amalgamation (`zstddeclib.c`).
- Important symbols/configuration: similar macro setup to full version, plus `ZSTD_STRIP_ERROR_STRINGS`; no multithread/compress/dictBuilder sources included.
- Dependencies: includes selected `common/` and `decompress/` implementation files; `zstd_deps.h` with `ZSTD_DEPS_NEED_MALLOC`.
- Integration role: minimal-footprint manifest used by decoder generation/test scripts and README’s lightweight embedding workflow.
- Risks: stripped error strings reduce diagnostics quality; same regeneration requirement if toggling legacy support or other defines.
- Study notes: good reference for smallest practical integration set and for understanding decoder-only dependency boundaries.

