# Research: sources/virtualization-containers/qemu/scripts/analyse-locks-simpletrace.py

Source group: `group-036616-c89c03ce8b44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/scripts/analyse-9p-simpletrace.py`
- **Purpose:** Pretty-printer for QEMU 9p `simpletrace` logs; maps low-level trace callbacks into readable request/response lines.
- **Important symbols/config:** `symbol_9p` numeric ID map; `VirtFSRequestTracker(simpletrace.Analyzer)` methods (`v9fs_*`) must match trace event names; entrypoint is `simpletrace.run(...)`.
- **Dependencies:** `simpletrace` module and QEMU trace event files; `os.strerror()` for errno rendering.
- **Integration role:** Developer diagnostics for virtio-9p protocol flow and request lifecycle.
- **Risks:** Partial event coverage (unknown events are ignored); `symbol_9p[id]` can raise `KeyError`; output formatting is ad-hoc (no timestamps/correlation beyond tags).
- **Study notes:** Compare method names against `trace-events` definitions to verify callback binding; add fallback for unknown IDs to make tool robust.

### `sources/virtualization-containers/qemu/scripts/analyse-locks-simpletrace.py`
- **Purpose:** Post-processes mutex trace events to compute acquisition/hold-time statistics.
- **Important symbols/config:** `MutexAnalyser` counters and per-mutex `mutex_records`; event handlers `qemu_mutex_lock/locked/unlock`; CLI args `events` + `tracefile`, optional `-o` (currently unused).
- **Dependencies:** `simpletrace`, `numpy`, `argparse`.
- **Integration role:** Performance/debug aid for lock contention hotspots.
- **Risks:** Assumes event ordering is valid (`unlock` before `locked` can break); no unit normalization/documentation for timestamps; `--output` option is dead code.
- **Study notes:** Good candidate to add sanity checks for missing transitions and explicit units (ns/us).

### `sources/virtualization-containers/qemu/scripts/analyze-inclusions`
- **Purpose:** Measures header inclusion footprint in a QEMU build and reports line/byte/file contribution by source category.
- **Important symbols/config:** Two execution modes (existing build dir vs auto-configure in `+build`); reads `QEMU_CFLAGS`, `QEMU_INCLUDES`, `CFLAGS` from `config-host.mak`; `grep_include()` and `analyze()` pipelines with `awk1/awk2`.
- **Dependencies:** POSIX shell tools, built `.d` dependency files, C preprocessor (`cc`), `configure`, `make`.
- **Integration role:** Build hygiene tool to spot costly include dependencies and redundant headers.
- **Risks:** Relies on specific build artifacts and variable formats; quoting is minimal; classification (`/usr`, `/usr...glib`, QEMU) is heuristic.
- **Study notes:** Useful baseline for include-cleanup campaigns; rerun after major header/refactor changes.

### `sources/virtualization-containers/qemu/scripts/analyze-migration.py`
- **Purpose:** Deep parser for QEMU migration stream dumps, including VMState JSON description extraction, section decoding, and optional RAM extraction/dump.
- **Important symbols/config:** `MigrationFile` binary readers; section decoders (`RamSection`, `HTABSection`, `S390StorageAttributes`, `ConfigurationSection`, `VMSDSection`); `MigrationDump` stream type constants; CLI `-f`, `-m`, `-d {state,desc}`, `-x`.
- **Dependencies:** Python stdlib (`json`, `collections`, `argparse`, etc.); format knowledge of QEMU migration protocol v3 and embedded VMSD JSON.
- **Integration role:** Core forensic/debug utility for migration compatibility and state inspection.
- **Risks:** Large, exception-heavy parser with many version assumptions; some code paths are fragile across Python versions/stream variants; final `except` re-raise obscures original exception typing.
- **Study notes:** Read `MigrationDump.read()` control flow first, then `RamSection.read()` and `VMSDField*` hierarchy; this is the main extensibility surface when stream formats evolve.

### `sources/virtualization-containers/qemu/scripts/archive-source.sh`
- **Purpose:** Creates a source tarball including selected Meson subprojects/submodules for reproducible out-of-tree builds/tests.
- **Important symbols/config:** Fixed `subprojects` allowlist; `tree_ish()` chooses `HEAD` or `git stash create` snapshot; `subproject_dir()` parses `.wrap` `directory` key; trap-based `cleanup()`.
- **Dependencies:** `git`, `meson`, `tar`, `realpath`, `mktemp`, existing `subprojects/*.wrap`.
- **Integration role:** Test/CI packaging helper for isolated build environments (VM/container).
- **Risks:** Depends on hardcoded subproject list staying current; deinit behavior can affect local submodule state; assumes tar output naming pattern.
- **Study notes:** If a new wrap subproject is required by build/test, list must be updated here.

### `sources/virtualization-containers/qemu/scripts/arm_processor_error.py`
- **Purpose:** Builds and injects ARM Processor Error CPER payloads via QMP/GHES tooling.
- **Important symbols/config:** `ArmProcessorEinj` class; bitfield dictionaries (`arm_valid_bits`, `pei_flags`, `pei_error_types`, `pei_valid_bits`); argument groups for ARM/PEI/context/vendor; `send_cper()` encoding flow.
- **Dependencies:** Local `qmp_helper` modules (`qmp`, `util`, `cper_guid`), QMP server, Python `argparse` and `re`.
- **Integration role:** Fault-injection/test infrastructure for APEI/GHES behavior in guest kernels.
- **Risks:** Several TODO/default placeholders; many implicit defaults (e.g., fallback addresses); key naming mismatches are easy to introduce (`mpidr-el1` vs argparse `mpidr`, etc.); complex multi-value parsing.
- **Study notes:** Validate produced byte layout against UEFI tables N.16-N.21; tests should cover mixed PEI/context/vendor permutations.

### `sources/virtualization-containers/qemu/scripts/block-coroutine-wrapper.py`
- **Purpose:** Code generator that emits coroutine/non-coroutine wrappers for block subsystem APIs from annotated declarations.
- **Important symbols/config:** Regex parser `func_decl_re`; model classes `ParamDecl`, `FuncDecl`; wrapper generators `gen_co_wrapper()` / `gen_no_co_wrapper()` and lock-variant handling (`bdrv_rdlock`/`wrlock`).
- **Dependencies:** Python stdlib (`re`, `sys`, typing); QEMU block coroutine conventions and expected naming patterns.
- **Integration role:** Reduces handwritten wrapper boilerplate and enforces consistent coroutine bridging patterns.
- **Risks:** Regex-based parsing can break on unusual declarations/macros; naming convention assumptions are strict; generation errors surface late at compile time.
- **Study notes:** Start from accepted declaration grammar (`*_wrapper` signatures) and inspect generated struct/entry functions for ABI expectations.

### `sources/virtualization-containers/qemu/scripts/check_sparse.py`
- **Purpose:** Replays `compile_commands.json` entries through `sparse` with argument normalization/workarounds for `cgcc` parsing quirks.
- **Important symbols/config:** `cmdline_for_sparse()` strips compiler executable and incompatible flags (`-M*`, `-MF`, `-MQ`, `-o`), rewrites `-iquote/-isystem` to `-I`; `MESON_BUILD_ROOT` handling.
- **Dependencies:** `json`, `subprocess`, `shlex`; valid compile database; installed sparse/cgcc frontend.
- **Integration role:** Static analysis runner compatible with Meson-generated compile commands.
- **Risks:** Assumes `command` field exists (not `arguments` form); simplistic flag handling may miss edge cases; exits on first failing command.
- **Study notes:** Useful place to extend for parallel runs or richer diagnostics per TU.

### `sources/virtualization-containers/qemu/scripts/checkpatch.pl`
- **Purpose:** QEMU style/lint checker for patches, branches, and files; adapted from Linux `checkpatch` with substantial QEMU-specific policy.
- **Important symbols/config:** Extensive CLI mode resolution (`--patch/--branch/--file`), tree detection, SPDX/license checks, whitespace/style/semantic heuristics, per-file hooks (`process_start_of_file`, etc.), and reporting controls (`--strict`, `--terse`, `--color`, `--codespell`).
- **Dependencies:** Perl core + `Term::ANSIColor`, `Getopt::Long`; optional `python3` + `codespell`; git/diff tooling when analyzing commits/branches.
- **Integration role:** Pre-submit quality gate and contributor guidance tool.
- **Risks:** Very large regex/heuristic engine with potential false positives/negatives; performance/maintainability burden; behavior varies by invocation mode and environment.
- **Study notes:** For modifications, isolate changes to specific rule blocks and add regression tests to avoid unintended lint churn.

### `sources/virtualization-containers/qemu/scripts/clean-header-guards.pl`
- **Purpose:** Normalizes header include guards, detects duplicates, and validates that guarded headers preprocess to blank when guard is defined.
- **Important symbols/config:** Exclusion regexes (`$exclude`, `$exclude_cpp`), guard derivation `fname2guard()`, parsing of first guard lines and trailing `#endif`, optional dry-run `-n`, compiler selection `-c`.
- **Dependencies:** Perl + `Getopt::Std`; compiler preprocessor (`cc` by default).
- **Integration role:** Mechanical cleanup/refactor safety tool for header hygiene.
- **Risks:** Conservative parser skips non-standard guard layouts; renaming guards can require external symbol updates; preprocessing assumptions may fail on special headers.
- **Study notes:** Run across full tree for best duplicate detection; heed emitted rename grep hint.

### `sources/virtualization-containers/qemu/scripts/clean-includes`
- **Purpose:** Bulk include cleanup: ensure `.c` files include `qemu/osdep.h` first and remove redundant includes in `.c`/`.h`.
- **Important symbols/config:** Options `--git`, `--check-dup-head`, `--all`; ignore-pattern regex file; generated Coccinelle script; Perl one-liners for duplicate/redundant include removal.
- **Dependencies:** `git ls-files`, `spatch` (Coccinelle), `perl`, `grep/sort/uniq`, shell.
- **Integration role:** Repository-wide mechanical include normalization with optional auto-commit.
- **Risks:** Regex-driven removal may over/under-match; assumes no spaces in filenames; hardcoded exclusion and removable-header lists can drift.
- **Study notes:** Best run in dedicated cleanup commits; review diffs carefully for false removals around platform-specific headers.

### `sources/virtualization-containers/qemu/scripts/clean_functional_cache.py`
- **Purpose:** Evicts stale downloaded assets from functional-test cache.
- **Important symbols/config:** Cache root from `QEMU_TEST_CACHE_DIR` or `~/.cache/qemu/download`; only files with 64-char names (sha256); age threshold `15811200` seconds (~183 days); fallback timestamp set to QEMU v10.1 release date.
- **Dependencies:** Python stdlib (`pathlib`, `time`, `stat`, `os`).
- **Integration role:** Maintains cache size/freshness for test environments.
- **Risks:** Timestamp semantics depend on `.stamp` correctness; fallback may purge old untracked assets aggressively; no dry-run mode.
- **Study notes:** Add logging/summary and optional threshold override if used in CI automation.

### `sources/virtualization-containers/qemu/scripts/cleanup-trace-events.pl`
- **Purpose:** Reorders/annotates `trace-events` by discovering source files referencing each trace event via `git grep`.
- **Important symbols/config:** Event-line regex detecting `disable/tcg/vcpu` prefixes; lookup pattern `trace_<name>` (+ `_tcg` suffix for tcg events); `out()` flushes grouped file comments and event blocks.
- **Dependencies:** Perl, `git grep`, repository context.
- **Integration role:** Helps keep trace-events organization aligned with actual usage sites.
- **Risks:** Heuristic matching may miss/generated/indirect uses; behavior depends on git grep exit status and current tree state.
- **Study notes:** Useful as a formatting aid, but output should be reviewed before committing.

### `sources/virtualization-containers/qemu/scripts/cocci-macro-file.h`
- **Purpose:** Minimal macro/type shim for Coccinelle parsing so semantic patches can process QEMU sources despite complex real headers.
- **Important symbols/config:** Re-defines key compiler attributes/macros (`G_*`, `QEMU_PACKED`, `QEMU_BUILD_BUG_ON`) and queue/glib assertion macros.
- **Dependencies:** Consumed by `spatch --macro-file ...`; no runtime behavior.
- **Integration role:** Parsing compatibility layer for scripted refactors.
- **Risks:** Drift from real macro semantics can produce false semantic-match results.
- **Study notes:** Keep synchronized with parser-relevant macro surfaces, not full behavioral fidelity.

### `sources/virtualization-containers/qemu/scripts/compare-machine-types.py`
- **Purpose:** Compares machine-type compat properties (and defaults when missing) across machine versions and/or binaries, output as markdown/JSON/CSV.
- **Important symbols/config:** Driver abstraction hierarchy (`Driver`, `QEMUObject`, `QEMUDevice`, `QEMUx86CPU`, `QEMUMemoryBackend`); `VMPropertyGetter`; `Machine` compat-prop expansion by implementations; CLI `--mt/--all`, `--qemu-binary`, `--qemu-args`, `--raw`.
- **Dependencies:** `qemu.machine.QEMUMachine`, pandas, QMP commands (`qom-list-types`, `query-machines`, `device-list-properties`, etc.).
- **Integration role:** Compatibility auditing and regression detection between machine types/releases/builds.
- **Risks:** Requires runnable binaries/QMP launchability; default-value retrieval is method-whitelisted and incomplete for many driver classes; small typo/logic issues can hide data (`args` global used inside class).
- **Study notes:** Extend `new_driver()` specializations carefully; unknown/unavailable labels are expected and informative.

### `sources/virtualization-containers/qemu/scripts/cpu-x86-uarch-abi.py`
- **Purpose:** Queries x86 CPU models via QMP and emits CSV indicating whether each model satisfies ABI levels baseline/v2/v3/v4.
- **Important symbols/config:** `levels` mandatory-feature lists; skip-list of non-CPUID props; computes per-model level satisfaction plus feature-distance/delta metadata; prints `Model,baseline,v2,v3,v4`.
- **Dependencies:** `qemu.qmp.legacy.QEMUMonitorProtocol`; external running QEMU with QMP socket.
- **Integration role:** CPU model compatibility introspection for ABI targeting and documentation.
- **Risks:** Typos/comments indicate lightweight maintenance (`fatures`, `gettig`); relies on exact feature naming and QMP output schema; output currently only exposes pass/fail, not computed distance details.
- **Study notes:** Distance/delta structures are already computed and could be surfaced in richer reports if needed.

