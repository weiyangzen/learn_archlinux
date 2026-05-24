# Research: sources/input/libxkbcommon/fuzz/meson.build

Source group: `group-022731-a2a9cdeb7268`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/fuzz/fuzz.sh`

- **Purpose**
  - Wrapper script to build fuzz targets and launch AFL fuzzing for one selected target: `keymap` or `compose`.

- **Important symbols/configuration**
  - Argument gate: `case "$1" in keymap|compose)` restricts target set.
  - Usage contract: prints `usage: $0 keymap|compose` and exits nonzero on invalid input.
  - `set -e`: fail fast on any command error.
  - Env config:
    - `CC=afl-clang-fast` (AFL compiler wrapper for instrumentation).
    - `AFL_HARDEN=1` (enables additional hardening checks in instrumented binaries).
  - Build config:
    - `meson setup -Db_lto=true fuzz/build` if build dir missing.
    - `meson compile -C fuzz/build`.
  - Fuzz invocation:
    - `afl-fuzz -i fuzz/$1/testcases -x fuzz/$1/dict -o fuzz/$1/findings -t 200 -m 10 -- ./fuzz/build/fuzz/$1 @@`
    - Uses per-target corpus/dictionary/findings directories.
    - Timeout `-t 200`, memory limit `-m 10`.

- **Dependencies**
  - External tools: `afl-fuzz`, `afl-clang-fast`, `meson`.
  - Build artifacts from Meson target binaries under `fuzz/build/fuzz/`.

- **Integration role**
  - Operational entrypoint for fuzzing in repo workflow; ties together Meson build and AFL runtime inputs (`testcases`, `dict`) for each fuzz target.

- **Risks**
  - Very low memory limit (`-m 10`) may cause frequent OOM skips or false negatives depending on target behavior.
  - Requires AFL toolchain present; otherwise hard fail.
  - `-Db_lto=true` can affect instrumentation/perf characteristics depending on toolchain behavior.
  - Reuses fixed output dirs (`findings`), so repeated runs may mix artifacts unless cleaned/managed.

- **Study notes**
  - Check target directory layout expectations (`fuzz/keymap/*`, `fuzz/compose/*`).
  - Validate whether `-t`/`-m` are tuned for current targets and CI/runtime environment.

---

### `sources/input/libxkbcommon/fuzz/meson.build`

- **Purpose**
  - Declares two fuzz executables for Meson: `keymap` and `compose`.

- **Important symbols/configuration**
  - `executable('keymap', 'keymap/target.c', dependencies: test_dep)`
  - `executable('compose', 'compose/target.c', dependencies: test_dep)`
  - Shared dependency handle: `test_dep` (defined elsewhere).

- **Dependencies**
  - Source files: `keymap/target.c`, `compose/target.c`.
  - Build-time dependency object: `test_dep` from broader Meson context.

- **Integration role**
  - Provides the build graph nodes consumed by `fuzz.sh` (`./fuzz/build/fuzz/keymap` and `.../compose`), enabling AFL execution against concrete targets.

- **Risks**
  - Implicit reliance on external definition of `test_dep`; misconfiguration upstream breaks target build.
  - No target-specific compile/link flags here; all hardening/instrumentation behavior depends on global env/toolchain setup.

- **Study notes**
  - Locate `test_dep` definition in parent Meson files to understand linked libraries and parser surface.
  - Inspect each `target.c` for input model and expected AFL dictionary/corpus effectiveness.

