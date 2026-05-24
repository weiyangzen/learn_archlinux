# Research: sources/virtualization-containers/qemu/tests/docker/Makefile.include

Source group: `group-036821-6fcd6e415b6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/docker/Makefile.include`
- **Purpose:** Central Makefile glue for Docker/Podman-based QEMU CI tests: image build/verify, source packaging, and matrixed test execution.
- **Important symbols/config:** `DOCKER_SCRIPT` (`docker.py` wrapper), `RUNC` (auto-probed engine command), `DOCKER_SRC_COPY` (timestamped source tar staging dir), `DOCKER_IMAGES`/`DOCKER_TESTS` discovery, `DOCKER_PARTIAL_IMAGES` exclusions, dynamic `docker-<test>@<image>` targets via `$(eval)`.
- **Dependencies:** `tests/docker/docker.py`, container engine (`docker`/`podman`), `skopeo` for verify, `scripts/archive-source.sh`, discovered scripts `tests/docker/test-*`.
- **Integration role:** Entry point for maintainers/CI to run reproducible containerized test permutations without hand-crafting commands.
- **Risks:** Large dynamic target expansion can hide failures; `--security-opt seccomp=unconfined` weakens confinement; non-`NOUSER` path/user mapping differences between Docker and Podman can cause permission drift; `DOCKER_QEMU_CCACHE_DIR := DOCKER_QEMU_CACHE_DIR/docker-ccache` appears literal (missing `$(...)`) and may misconfigure cache path.
- **Study notes:** Trace `docker-run` end-to-end first (source tar creation, env injection, bind mounts), then inspect how `IMAGES`/`TESTS` filters reduce matrix scope.

### FILE: `sources/virtualization-containers/qemu/tests/docker/common.rc`
- **Purpose:** Shared shell library used by all `test-*` scripts for configure/build/check/install/failure handling.
- **Important symbols/config:** `DEF_TARGET_LIST` defaulting logic (special-cases `"none"`), `enable_rust` derived from `ENABLE_RUST`/`RUST_TARGET`, `configure_qemu` option assembly, `check_qemu` default invocation (`make ... check` unless overridden by `TEST_COMMAND`).
- **Dependencies:** Expects `QEMU_SRC`, `BUILD_DIR`, `INSTALL_DIR`, `MAKEFLAGS` from runner environment; relies on `configure`, `make`, `config.log`, `meson-logs`.
- **Integration role:** Normalizes test behavior so per-test scripts only define deltas (toolchain/options/check target).
- **Risks:** `requires_binary` searches fixed dirs only (not full `PATH`); `check_qemu` executes `$INVOCATION` as a single command string, so quoting/word-splitting can be brittle if env vars contain complex shell syntax.
- **Study notes:** For any test failure, read `configure_qemu` emitted option line first, then inspect logs dumped by failure path.

### FILE: `sources/virtualization-containers/qemu/tests/docker/docker.py`
- **Purpose:** Python CLI wrapper around Docker/Podman for build/fetch/update/run/probe/clean operations used by Makefile targets.
- **Important symbols/config:** `EngineEnum` and `--engine`; `_guess_engine_command()` probing order; image freshness labels (`com.qemu.dockerfile-checksum`, per-extra-file checksums); binfmt helpers (`_check_binfmt_misc`, `_copy_binary_with_libs`); subcommands (`build`, `fetch`, `update`, `run`, `cc`, etc.).
- **Dependencies:** Python stdlib, container runtime CLI, `ldd`, Linux `/proc/sys/fs/binfmt_misc`, temporary filesystem access.
- **Integration role:** Encapsulates runtime differences and adds QEMU-specific behaviors (user injection, checksum labels, executable/lib staging), reducing Makefile shell complexity.
- **Risks:** Explicit FIXME: executable/libs are not checksum-tracked for rebuild invalidation; `_copy_with_mkdir` swallows missing-file copy failures (can mask context issues); signals only handle some termination paths; build context cleanup depends on normal control flow.
- **Study notes:** Focus on `BuildCommand.run()` and `Docker.build_image()` for cache behavior, then `UpdateCommand` for executable-injection path.

### FILE: `sources/virtualization-containers/qemu/tests/docker/run`
- **Purpose:** In-container test runner: unpacks source tarball, sets build/install dirs, and executes selected `test-*` script.
- **Important symbols/config:** `TEST_DIR=/tmp/qemu-test`, optional `MAKEFLAGS -j$J`, `SHOW_ENV` dump mode, `DEBUG` interactive shell workflow.
- **Dependencies:** `tar`, `bash`, source archive `qemu.tar`, test scripts under `$QEMU_SRC/tests/docker`.
- **Integration role:** Stable runtime contract between host-side `docker-run` and per-test scripts.
- **Risks:** Assumes trusted tarball contents; debug shell is powerful and can mutate state mid-run; failures during untar/prep return `2` (prep-failure semantics).
- **Study notes:** Distinguish prep failures (`exit 2`) from test failures (`common.rc` usually exits `1`) when triaging CI outcomes.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-block`
- **Purpose:** Build softmmu target and run selected `qemu-iotests` quick groups (`raw`, `qcow2`, `nbd`, `luks`).
- **Important symbols/config:** Hardcoded `--target-list=x86_64-softmmu`; loop over storage-format groups with `./check -g quick -<fmt>`.
- **Dependencies:** `tests/qemu-iotests/check` and related test assets.
- **Integration role:** Focused regression coverage for block layer formats/protocols.
- **Risks:** Narrow target list may miss non-x86 regressions; group-based quick mode may skip deeper failure classes.
- **Study notes:** If one format fails, inspect per-group logs in `tests/qemu-iotests` before rerunning full suite.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-build`
- **Purpose:** Fast compile+install smoke test without `make check`.
- **Important symbols/config:** Uses `TARGET_LIST=${TARGET_LIST:-$DEF_TARGET_LIST}` fallback.
- **Dependencies:** Shared helpers in `common.rc`.
- **Integration role:** Low-latency validation stage to catch obvious build/install breakage early.
- **Risks:** No runtime/tests means functional regressions can pass.
- **Study notes:** Good candidate for pre-merge quick gating, not sufficient for release confidence.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-clang`
- **Purpose:** Build/check/install with Clang plus selected UBSan flags.
- **Important symbols/config:** `--cc/--cxx/--host-cc=clang`, UBSan flags and explicit `-fno-sanitize=float-divide-by-zero`.
- **Dependencies:** `clang`, `clang++`.
- **Integration role:** Alternative compiler path to catch GCC-specific assumptions and UB issues.
- **Risks:** Sanitizer flag set is partial; behavior may differ across Clang versions.
- **Study notes:** Compare failures against `test-debug` to separate compile-toolchain issues from sanitizer-runtime issues.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-debug`
- **Purpose:** Debug + ASan + UBSan build with verbose check run.
- **Important symbols/config:** `--enable-debug --enable-asan --enable-ubsan`, `ASAN_OPTIONS=detect_leaks=0`, `check_qemu check V=1`.
- **Dependencies:** Clang toolchain, sanitizer runtime support.
- **Integration role:** High-signal memory/UB regression detector.
- **Risks:** Leak detection disabled can hide leak regressions; sanitizer runs are slower/flakier.
- **Study notes:** Use this when debugging hard failures from quick/full tests.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-full`
- **Purpose:** Full default build, check, and install path.
- **Important symbols/config:** Straight `build_qemu && check_qemu && install_qemu`.
- **Dependencies:** All defaults from `configure_qemu` and environment.
- **Integration role:** Broad baseline scenario; reference outcome for “standard” container build.
- **Risks:** Coverage depends heavily on defaults and selected target list from environment.
- **Study notes:** Treat as canonical baseline when comparing specialized test scripts.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-fuzz`
- **Purpose:** Build oss-fuzz artifacts and smoke-run each discovered fuzzer once.
- **Important symbols/config:** Runs `scripts/oss-fuzz/build.sh` with clang/ASan; sets `LSAN_OPTIONS`; executes binaries containing `LLVMFuzzerTestOneInput`.
- **Dependencies:** Clang toolchain, oss-fuzz build script and deps.
- **Integration role:** Validates fuzz build pipeline and basic executable viability.
- **Risks:** `-runs=1` is minimal smoke only; grep-based fuzzer detection is heuristic; excludes `slirp` by pattern.
- **Study notes:** Useful as build-integrity gate, not as fuzzing-depth assurance.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-mingw`
- **Purpose:** Cross-compile QEMU for Windows (mingw), then build installer.
- **Important symbols/config:** Requires both `x86_64-w64-mingw32-gcc` and `i686-w64-mingw32-gcc`; enables several features (`gnutls`, `nettle`, `curl`, `vnc`, docs, guest-agent).
- **Dependencies:** mingw cross toolchains and installer build prerequisites.
- **Integration role:** Ensures Windows cross-build path remains healthy from Linux builders.
- **Risks:** Feature-heavy config increases dependency brittleness; `make clean` at end may erase artifacts useful for post-failure inspection.
- **Study notes:** Failures often split into toolchain availability vs. feature dependency resolution.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-misc`
- **Purpose:** Build non-emulator components (docs/tools) only.
- **Important symbols/config:** `configure_qemu --disable-user --disable-system --enable-docs --enable-tools`.
- **Dependencies:** `sphinx-build-3` or `sphinx-build`.
- **Integration role:** Catches regressions in docs/tooling pipelines independently of emulator binaries.
- **Risks:** Docs tool version drift can cause false failures unrelated to core QEMU logic.
- **Study notes:** This is a targeted lane for documentation/toolchain maintenance stability.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-quick`
- **Purpose:** Default quick compile + check + install flow.
- **Important symbols/config:** Uses default/fallback target list via `DEF_TARGET_LIST`.
- **Dependencies:** Shared common build/test infrastructure.
- **Integration role:** Core CI smoke target, balancing speed and coverage.
- **Risks:** “Quick” scope may miss slow/deep tests; target-list defaults can hide architecture-specific issues.
- **Study notes:** Baseline entry for local repro before moving to specialized suites.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-rust`
- **Purpose:** Rust quality gates: formatting, clippy, rustdoc in configured QEMU build context.
- **Important symbols/config:** `configure_qemu --disable-user --disable-docs --enable-rust`; `pyvenv/bin/meson devenv ... cargo fmt --check`; `make clippy`; `make rustdoc`.
- **Dependencies:** Rust toolchain (`cargo`), Meson venv at `pyvenv/bin/meson`, QEMU Rust workspace.
- **Integration role:** Dedicated lane for Rust subsystem hygiene.
- **Risks:** Assumes venv/meson tooling already provisioned; hardcoded path can break if layout changes.
- **Study notes:** Separate failures into formatting/lint/docs categories for faster triage.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-static`
- **Purpose:** Build/install static Linux user-mode emulators.
- **Important symbols/config:** `--disable-system --disable-tools --disable-guest-agent --disable-docs --static`.
- **Dependencies:** Static-link-capable toolchain and static libs.
- **Integration role:** Verifies static-user build profile often used for constrained/runtime-light deployments.
- **Risks:** Static linking failures are frequently dependency/package specific; does not test system emulation.
- **Study notes:** Good signal for packaging and minimal-runtime scenarios.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-tcg`
- **Purpose:** Build prerequisites then run TCG-specific test target.
- **Important symbols/config:** Calls `build_qemu` with default target list, then `check_qemu check-tcg`.
- **Dependencies:** TCG test targets in build system.
- **Integration role:** Focused regression lane for translation/JIT engine behavior.
- **Risks:** Depends on base configure/build health even though primary intent is TCG tests.
- **Study notes:** If `check-tcg` fails, verify whether failure is in test logic or prerequisite build config.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-tsan`
- **Purpose:** Build and run checks under ThreadSanitizer instrumentation.
- **Important symbols/config:** `setup_tsan()` sets `EXTRA_CONFIGURE_OPTS` (`--enable-tsan`, clang, `-O0`, `--disable-werror`) and verbose `TSAN_OPTIONS` with suppressions file and `halt_on_error=0`.
- **Dependencies:** Clang/TSan runtime; suppressions file at `tests/tsan/suppressions.tsan`.
- **Integration role:** Concurrency/race detection lane with non-fatal reporting behavior.
- **Risks:** `halt_on_error=0 exitcode=0` means warnings may not fail CI by default; deadlock detection disabled intentionally, reducing coverage.
- **Study notes:** Must inspect generated TSan logs (`/tmp/qemu-test/build/tsan`) rather than relying only on process exit status.

### FILE: `sources/virtualization-containers/qemu/tests/docker/test-unit`
- **Purpose:** Configure build and run unit-test target specifically.
- **Important symbols/config:** `configure_qemu` then `check_qemu check-unit`.
- **Dependencies:** Unit-test targets in QEMU build system.
- **Integration role:** Isolates unit-level regressions from full integration suites.
- **Risks:** No install step; may miss packaging/install-related failures.
- **Study notes:** Pair with `test-quick` when validating both unit correctness and normal install path.

