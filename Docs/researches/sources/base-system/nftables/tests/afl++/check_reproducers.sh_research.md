# Research: sources/base-system/nftables/tests/afl++/check_reproducers.sh

Source group: `group-004186-64e29524ea1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/afl++/README`
- **Purpose**: Operator guide for fuzzing nftables/libnftables with AFL++, including build flags, fuzzing stages, runtime safety controls, and kernel/debug recommendations.
- **Important symbols/configuration**:
  - Build line emphasizes `CC=afl-clang-lto`, `LD=afl-clang-lto`, `-fsanitize=address`, `--disable-shared`, `--enable-fuzzer`.
  - `--enable-fuzzer` provides `tools/nft-afl`.
  - `nft-afl` controls: `--check`, `--random-outflags`, `--json`, `--fuzzer <stage>`.
  - Fuzzer stages: `parser`, `eval`, `netlink-ro` (default), `netlink-rw`.
  - Safety gate: taint check via `/proc/sys/kernel/tainted` stops fuzzing if non-zero.
  - Suggested host tuning via `tests/afl++/afl-sysctl.conf`.
  - Kernel debug config suggestions (KASAN, lockdep, fault injection, kmemleak, optional GCOV).
- **Dependencies**:
  - AFL++, LLVM/Clang toolchain.
  - nftables built with fuzzing/instrumentation options.
  - Linux features/utilities: `unshare -n`, `sysctl`, optional `tmux/screen`.
  - For kernel-path fuzzing: debug kernel configs.
- **Integration role**:
  - Defines canonical fuzz workflow for this repo’s AFL++ test assets and scripts.
  - Connects build-time instrumentation with runtime invocation and kernel safety practices.
- **Risks**:
  - `netlink-rw` can crash kernel even with `--check` (validation/transaction/abort paths).
  - Running without namespace isolation may disrupt networking (committed drop rules).
  - Misconfigured build flags can reduce instrumentation coverage.
- **Study notes**:
  - `netlink-ro` is the default and safest userspace-focused mode.
  - `--disable-shared` is critical so libnftables itself is instrumented.
  - Multi-instance AFL++ (`-M`/`-S`) and per-variant output dirs are expected usage patterns.

### `sources/base-system/nftables/tests/afl++/afl-sysctl.conf`
- **Purpose**: Sysctl preset to make fuzzing/crash capture behavior more AFL-friendly.
- **Important symbols/configuration**:
  - `kernel.core_pattern=core`, `kernel.core_uses_pid=0`: deterministic core naming.
  - `fs.suid_dumpable=1`: allow dumps for setuid contexts.
  - `kernel.randomize_va_space=0`: disable ASLR for reproducibility.
  - `kernel.sched_autogroup_enabled=1`: scheduler grouping setting.
- **Dependencies**:
  - Applied via `sysctl -f`.
  - Requires privileges to set kernel parameters.
- **Integration role**:
  - Companion runtime config referenced by README before/while fuzzing.
- **Risks**:
  - Weakens host hardening (notably ASLR off, broader core dump behavior).
  - Should be treated as test-host/VM-only config.
- **Study notes**:
  - Configuration prioritizes reproducibility and debugging over security defaults.

### `sources/base-system/nftables/tests/afl++/check_reproducers.sh`
- **Purpose**: Triage AFL crash reproducers by running them against nft binaries, normalizing ASAN output, and interactively removing duplicates/non-reproducers.
- **Important symbols/configuration**:
  - Scans `tests/afl++/out/*/crashes/id:0000*`.
  - Uses temp dir lifecycle with `trap cleanup EXIT`.
  - `check_input()` runs `"$NFT" --check [ -j ] -f -` on each reproducer.
  - ASAN normalization in `filter_asan()` keeps backtrace lines (`grep '#'`) to stabilize signatures.
  - Duplicate detection in `check_dup_output()` hashes output (`sha256sum`) and compares prior signatures.
  - Prefers keeping smaller input file when duplicate root cause is detected.
- **Dependencies**:
  - Shell tools: `find`, `grep`, `sha256sum`, `du`, `mktemp`, `readlink`.
  - Expected binaries: `src/nft-asan` and/or `src/nft`.
  - Interactive stdin TTY handling via `/proc/self/fd/0`.
- **Integration role**:
  - Post-fuzz hygiene utility to reduce crash corpus noise and focus debugging.
- **Risks**:
  - Interactive deletion relies on exact `y`/`n` input; automation use is limited.
  - Signature strategy may merge distinct issues with identical trimmed traces.
  - Non-ASAN abnormal exits are bucketed by whole output hash; environmental noise can affect dedup.
- **Study notes**:
  - Exit codes `0` and `1` are treated as non-crash outcomes in this harness logic.
  - Script prioritizes root-cause dedup over preserving all raw reproducer variants.

### `sources/base-system/nftables/tests/afl++/run-afl.sh`
- **Purpose**: Bootstrap AFL++ inputs and dictionary from nftables grammar/test corpus, then print sample fuzz commands.
- **Important symbols/configuration**:
  - Generates `tests/afl++/nft.dict` from `%token` entries in `src/parser_bison.y`, filtered to quoted/non-uppercase token values.
  - Appends fixed useful literals (`{}`, `[]`, `;`, IP example, numeric/string escapes, etc.).
  - Ensures dirs exist: `tests/afl++/in/`, `in-json`, `out/`.
  - Seeds inputs by copying:
    - `*.nft` -> `tests/afl++/in/`
    - `*.json-nft` -> `tests/afl++/in-json/`
    - Destination names flatten `/` to `_`.
  - Prints two sample `afl-fuzz` invocations using `tools/nft-afl`.
- **Dependencies**:
  - Shell tools: `grep`, `sort`, `cut`, `find`, `install`, `tr`.
  - Source tree layout assumptions (`src/parser_bison.y`, `tests/shell/testcases`, `tools/nft-afl`).
- **Integration role**:
  - Primary corpus/dictionary preparation script, used before launching AFL runs described in README.
- **Risks**:
  - Token extraction heuristic (`grep -v "[A-Z]"`, quoted-token filtering) may miss potentially useful dictionary terms.
  - Flattened filenames can collide if different paths map to same underscore form.
  - Assumes presence of shell testcase corpus; sparse corpus reduces fuzz efficacy.
- **Study notes**:
  - Script favors practical seed generation from existing tests, aligning fuzz inputs with known-valid syntax variants.

