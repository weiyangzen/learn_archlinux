# Research: sources/base-system/kmod/testsuite/test-multi-softdep.c

Source group: `group-003488-bae39f59f77d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/testsuite/COPYING`
- Purpose: Repository license text (`LGPL-2.1`) governing redistribution/modification terms for this testsuite and related library code.
- Important symbols/configuration: None (legal document, no runtime symbols).
- Dependencies: Legal compliance in packaging/distribution pipelines.
- Integration role: Defines obligations for source/object redistribution and warranty disclaimer across the testsuite artifacts.
- Risks: Downstream redistribution mistakes (missing license copy, incompatible license mixing) can create compliance issues.
- Study notes: Key practical sections are 2/4/6 (modified library + object distribution/linking obligations) and 15/16 (no warranty/liability).

### `sources/base-system/kmod/testsuite/README.md`
- Purpose: Maintainer guide for how the testsuite works and how to add/execute tests.
- Important symbols/configuration: `TESTSUITE_MAIN`, `DEFINE_TEST`, `struct test` in `testsuite.h`, output expectations (`output.out/err/files`), env-config vector.
- Dependencies: Meson targets, `LD_PRELOAD` trap libs, rootfs setup scripts (`setup-rootfs.sh`, `setup-modules.sh`), sanitizer env script.
- Integration role: Onboarding/documentation glue tying test code, build system, rootfs fixtures, and debugging workflow.
- Risks: Guidance warns against arch-dependent expected output; stale rootfs/module scripts can silently invalidate tests.
- Study notes: For new tests, start from an existing test and explicitly set config + expected outputs + module assertions.

### `sources/base-system/kmod/testsuite/delete_module.c`
- Purpose: `LD_PRELOAD` override for `delete_module(2)` to simulate kernel module removal in userspace tests.
- Important symbols/configuration: `delete_module()`, `remove_directory()`, env `TESTSUITE_DELETE_MODULE_RETCODES` (`name:ret:errno[:...]`), destructor `free_resources()`.
- Dependencies: `testsuite.h` logging/env names, `shared/strbuf`, libc file/dir APIs.
- Integration role: Enables deterministic remove behavior and `/sys/module/<name>` cleanup without root/kernel calls.
- Risks: Parsing is permissive and silently stops on malformed input; directory traversal relies on `d_type` (filesystem-dependent); removal failures propagate as test failures.
- Study notes: Return behavior is “success by default unless configured,” so tests must set retcode maps when expecting failure paths.

### `sources/base-system/kmod/testsuite/init_module.c`
- Purpose: `LD_PRELOAD` overrides for `init_module`, `finit_module`, and selected `syscall()` paths to emulate kernel insert behavior.
- Important symbols/configuration: `TESTSUITE_INIT_MODULE_RETCODES`, `kmod_elf_get_section(.gnu.linkonce.this_module)`, `MODULE_NAME_OFFSET_{32,64}`, `module_is_inkernel()`, `create_sysfs_files()`.
- Dependencies: libkmod internal ELF APIs, `stripped-module.h`, uname/kernel-version checks, mmap/fstat.
- Integration role: Core module-load emulator used by modprobe/libkmod tests to fake insert outcomes and module loaded state in `/sys/module`.
- Risks: `parse_retcodes()` uses `strcspn(s, ":")` instead of `strcspn(p, ":")` (likely parsing bug for multi-entry strings); module-name offset hack is kernel-struct-layout-sensitive; `syscall()` wrapper aborts on unsupported numbers.
- Study notes: Behavior intentionally approximates kernel logic unless explicit retcodes are injected; special handling exists for kernels `< 3.8` (`finit_module` => `ENOSYS`).

### `sources/base-system/kmod/testsuite/meson.build`
- Purpose: Builds testsuite runtime, preload override modules, rootfs/module playground prep targets, and registers test executables.
- Important symbols/configuration: custom targets `build-module-playground`, `create-rootfs`; override modules (`delete_module`, `init_module`, `path`, `uname`); shared `testsuite_c_args`.
- Dependencies: `setup_modules`, `setup_rootfs`, `libshared`, `libkmod_internal`, `libdl`, optional sanitizer env script.
- Integration role: Build orchestration linking all test binaries with harness and ensuring fixture rootfs/module artifacts exist before tests run.
- Risks: `build_always_stale` on setup targets can hide inefficiencies/rebuild churn; tests require `tools` option enabled.
- Study notes: Each test is run via `bash -c` (optionally sourcing sanitizer env), and depends on override modules + rootfs stamp.

### `sources/base-system/kmod/testsuite/path.c`
- Purpose: `LD_PRELOAD` path-rewriting shim that redirects absolute filesystem calls into test rootfs.
- Important symbols/configuration: `trap_path()`, env `TESTSUITE_ROOTFS`, `need_trap()` exclusion for `ABS_TOP_BUILDDIR`, wrapper macros (`WRAP_1ARG/2ARGS/OPEN/VERSTAT`).
- Dependencies: `dlsym(RTLD_NEXT)`, libc file/path functions, compile-time feature checks (`HAVE_STAT64`, etc.).
- Integration role: Sandboxes test file IO against fixture rootfs while preserving build-dir artifacts (e.g., coverage files).
- Risks: Buffer length checks are manual; missed wrapper coverage for unwrapped APIs can leak host FS access; symbol-resolution failure aborts process.
- Study notes: `_FILE_OFFSET_BITS`/`_TIME_BITS` are unset deliberately to support both 32-bit stat variants.

### `sources/base-system/kmod/testsuite/stripped-module.h`
- Purpose: Minimal copied module struct layout constants used to extract module name from ELF section payload.
- Important symbols/configuration: `MODULE_NAME_OFFSET_64`, `MODULE_NAME_OFFSET_32`, `MODULE_NAME_LEN`, `struct module`.
- Dependencies: Assumed kernel struct packing/ABI.
- Integration role: Supports `init_module.c` “name extraction hack” for fake insertion logic.
- Risks: Layout drift across kernel/compiler ABIs can break name extraction silently.
- Study notes: This is intentionally a stripped, offset-focused representation, not a full kernel header substitute.

### `sources/base-system/kmod/testsuite/test-array.c`
- Purpose: Unit coverage for `shared/array` behavior.
- Important symbols/configuration: `array_init/append/append_unique/sort/remove_at/pop/free_array`.
- Dependencies: `shared/array.h`, testsuite macros.
- Integration role: Verifies dynamic array semantics used by broader kmod internals.
- Risks: Mostly happy-path; no explicit OOM/error-path assertions.
- Study notes: Includes capacity-growth and shrink checks (`total` changes on remove-at).

### `sources/base-system/kmod/testsuite/test-blacklist.c`
- Purpose: Validates blacklist filtering via libkmod module filter APIs.
- Important symbols/configuration: `kmod_module_apply_filter(..., KMOD_FILTER_BLACKLIST, ...)`, rootfs fixture `test-blacklist/`.
- Dependencies: libkmod public+internal list APIs.
- Integration role: Ensures blacklisted modules are excluded from candidate lists.
- Risks: Assumes fixture blacklist content; filtered-list ownership/unref discipline is subtle.
- Study notes: Checks both membership and resulting count (expects exactly 2 survivors from 4 inputs).

### `sources/base-system/kmod/testsuite/test-dependencies.c`
- Purpose: Tests `kmod_module_get_dependencies()` returns expected dependency set.
- Important symbols/configuration: target module `mod-foo`; expects `mod_foo_{a,b,c}`; `TC_UNAME_R="4.0.20-kmod"`.
- Dependencies: libkmod dependency parsing against fixture indexes/rootfs.
- Integration role: Regression guard for dependency graph resolution.
- Risks: No cleanup on early mismatch path in loop; fixture-specific names tightly coupled.
- Study notes: Confirms presence, not strict order.

### `sources/base-system/kmod/testsuite/test-depmod.c`
- Purpose: Integration suite for `depmod` tool behavior across many config/layout cases.
- Important symbols/configuration: `EXEC_TOOL(depmod)` variants (`--outdir`, `-m`), many fixture roots, file-output comparisons, one expected-fail loop case.
- Dependencies: built `depmod` binary, generated module playground/rootfs fixtures.
- Integration role: High-value coverage for index generation correctness (`modules.dep/alias/weakdep`) and search-order semantics.
- Risks: Heavy dependence on exact fixture files and path macros; failures often indicate subtle ordering/config regressions.
- Study notes: Uses `.output.files` to byte-compare generated vs “correct-*” outputs.

### `sources/base-system/kmod/testsuite/test-hash.c`
- Purpose: Unit tests for `shared/hash` map operations and iterator semantics.
- Important symbols/configuration: `hash_new/add/add_unique/find/del/iter/free/get_count`, free-callback counter.
- Dependencies: `shared/hash.h`, utility macros.
- Integration role: Protects foundational hash behavior used across parsing/index logic.
- Risks: Global `freecount` shared across tests (depends on process isolation per test harness).
- Study notes: Includes collision/order robustness (`test_hash_add_unique`) and stress add/delete cycle (`N=1024`).

### `sources/base-system/kmod/testsuite/test-init.c`
- Purpose: Covers libkmod initialization/resource loading and basic insert/remove flows.
- Important symbols/configuration: `kmod_load_resources`, `kmod_module_insert_module`, `kmod_module_remove_module`; injected retcodes via `TC_INIT_MODULE_RETCODES`/`TC_DELETE_MODULE_RETCODES`.
- Dependencies: libkmod APIs, rootfs fixtures simulating kernel/module trees.
- Integration role: Broad sanity checks for early library lifecycle and syscall trap integration.
- Risks: Depends on correctness of preload shims; malformed retcode strings can invalidate intent.
- Study notes: Includes two resource-loading variants around missing/empty builtin metadata files.

### `sources/base-system/kmod/testsuite/test-initstate.c`
- Purpose: Ensures builtin module initstate is reported correctly from lookup and name paths.
- Important symbols/configuration: `kmod_module_get_initstate()` expected `KMOD_MODULE_BUILTIN`; fixture `test-initstate`.
- Dependencies: libkmod module lookup/name resolution.
- Integration role: Regression test for builtin state propagation through different object construction APIs.
- Risks: Fixture accuracy critical; failures may stem from index data, not API logic.
- Study notes: Duplicates assertion through two entrypoints intentionally.

### `sources/base-system/kmod/testsuite/test-list.c`
- Purpose: Unit tests for internal `kmod_list` operations.
- Important symbols/configuration: append, last, prev/next, remove_data, append_list, insert_before/after.
- Dependencies: `libkmod-internal.h` list primitives.
- Integration role: Verifies linked-list helpers widely used in internal module collections.
- Risks: Internal API coupling; if list contract changes, many internal consumers may break.
- Study notes: `kmod_list_remove_all()` helper ensures deterministic cleanup.

### `sources/base-system/kmod/testsuite/test-loaded.c`
- Purpose: Tests enumeration/formatting path for loaded modules (`kmod_module_new_from_loaded`).
- Important symbols/configuration: prints module table + holders; compares stdout against fixture.
- Dependencies: libkmod loaded-module reading from fake `/sys/module` via rootfs trap.
- Integration role: Guards lsmod-like behavior in controlled environment.
- Risks: Output-format sensitive; tiny formatting changes break expected text.
- Study notes: Also validates holder traversal and refcount/size retrieval calls.

### `sources/base-system/kmod/testsuite/test-modinfo.c`
- Purpose: Validates `modinfo` field extraction across core fields, signatures, external, and builtin modules.
- Important symbols/configuration: macro-generated tests `DEFINE_MODINFO_TEST`; fields `filename/author/license/.../sig_*`; optional OpenSSL flavor outputs.
- Dependencies: `modinfo` tool binary, fixture modules (including signed variants), build-time `ENABLE_OPENSSL`.
- Integration role: Regression net for metadata parsing and output normalization.
- Risks: Signature output differs by crypto support; fixture updates must track tool formatting.
- Study notes: Separate tests for builtin lookup (`intel_uncore`) and external module resolution.

### `sources/base-system/kmod/testsuite/test-modprobe.c`
- Purpose: Large integration matrix for `modprobe` behaviors (depends/exports/builtin/loops/force/old-kernel/path-loading/kcmdline parsing).
- Important symbols/configuration: many `EXEC_TOOL(modprobe, ...)` variants; module load assertions; env injection (e.g., `MODPROBE` for recursive install-cmd scenarios).
- Dependencies: modprobe binary, init/delete traps, uname trap, diverse rootfs fixtures.
- Integration role: Primary behavioral guardrail for modprobe CLI semantics and dependency resolution edge cases.
- Risks: Very fixture-coupled; loop/expected-load assertions can be brittle if resolver heuristics change.
- Study notes: Includes both output checks and post-run loaded/not-loaded module set checks for stronger assertions.

### `sources/base-system/kmod/testsuite/test-multi-softdep.c`
- Purpose: Checks handling of multiple `softdep` pre/post dependencies for modules.
- Important symbols/configuration: `test_modules[]` with expected pre/post lists; `kmod_module_get_softdeps`; marked `.expected_fail = true`.
- Dependencies: libkmod softdep parsing and fixture configs.
- Integration role: Tracks known bug behavior (linked issue in comment) while preventing silent regressions.
- Risks: Expected-fail tests can mask progress if not revisited after bug fix.
- Study notes: Validates membership (visited flags), not ordering.

### `sources/base-system/kmod/testsuite/test-new-module.c`
- Purpose: Verifies module object creation from names and alias lookups.
- Important symbols/configuration: `kmod_module_new_from_name`, `kmod_module_new_from_lookup`; output compared to fixture text.
- Dependencies: libkmod module normalization/alias database.
- Integration role: Protects parsing/normalization of varied module naming inputs.
- Risks: Includes intentionally invalid/odd names; behavior may vary with lookup rules.
- Study notes: Alias path iterates returned list and prints canonical names.

### `sources/base-system/kmod/testsuite/test-remove.c`
- Purpose: Ensures module removal also removes `/sys/module/<name>` directory in fake sysfs.
- Important symbols/configuration: insert then remove via libkmod; `stat("/sys/module/mod_simple")` must fail/not-dir.
- Dependencies: init/delete preload shims, rootfs fixture.
- Integration role: End-to-end check of delete trap side effects on filesystem state.
- Risks: `TC_DELETE_MODULE_RETCODES` literal appears suspicious (`"mod_simple:0:0" STRINGIFY(ENOENT)` may be malformed for parser expecting colons).
- Study notes: Complements older remove tests by asserting filesystem cleanup, not just return codes.

### `sources/base-system/kmod/testsuite/test-strbuf.c`
- Purpose: Unit coverage for `shared/strbuf` stack/heap behavior and mutation APIs.
- Important symbols/configuration: push/pop chars/mem, `strbuf_used`, `strbuf_shrink_to`, stack-backed macros.
- Dependencies: `shared/strbuf.h`, cleanup attributes/macros.
- Integration role: Guards a core utility used by path and string-building code.
- Risks: One intentional crash-path test (`xfail_strbuf_shrink_to`) depends on assertions enabled.
- Study notes: Explicitly tests transition from stack buffer to heap on overflow.

### `sources/base-system/kmod/testsuite/test-testsuite.c`
- Purpose: Self-tests the harness traps (`uname`, rootfs path trapping for fopen/open/stat/opendir`).
- Important symbols/configuration: `TC_UNAME_R`, `TC_ROOTFS`; checks content from fixture files.
- Dependencies: preload modules (`uname.so`, `path.so`) and harness execution model.
- Integration role: Confidence that test infrastructure itself is working before tool/library tests.
- Risks: If these fail, many downstream tests may fail for environmental reasons rather than product logic.
- Study notes: Useful first target when debugging widespread testsuite failures.

### `sources/base-system/kmod/testsuite/test-util.c`
- Purpose: Unit/integration tests for assorted utility helpers (`alias_normalize`, overflow helpers, file writes, parsing helpers, backoff logic).
- Important symbols/configuration: multiple `DEFINE_TEST`s, optional compression-extension checks gated by `ENABLE_*`.
- Dependencies: `shared/util.h`, fixture files for output comparisons.
- Integration role: Broad safety net for low-level helpers reused throughout kmod.
- Risks: Mixed deterministic/IO-based tests; output-format tests can be sensitive.
- Study notes: `test_backoff_time` checks both exponential growth and tail decay behavior of retry delta function.

### `sources/base-system/kmod/testsuite/test-weakdep.c`
- Purpose: Validates weak dependency retrieval and modprobe config output involving weakdeps.
- Important symbols/configuration: `kmod_module_get_weakdeps`, fixture `test-weakdep`, output checks for both API and `modprobe -c`.
- Dependencies: libkmod weakdep parser, modprobe tool.
- Integration role: Ensures weak dependency metadata is exposed consistently via API and CLI config rendering.
- Risks: Fails hard on missing lookup entries; strongly fixture-dependent.
- Study notes: Prints per-module weakdep list; also tests loop-related module names.

### `sources/base-system/kmod/testsuite/testsuite.c`
- Purpose: Main test harness implementation (argument parsing, forking, env export, output comparison, module-state assertions, timeout handling).
- Important symbols/configuration: `struct test` execution path, `env_config` mapping to preload libs, `TEST_TIMEOUT_USEC`, expected-output comparators (exact/regex), loaded-module checks.
- Dependencies: POSIX process APIs (`fork/exec/wait/pipe/epoll`), filesystem, regex, shared util helpers.
- Integration role: Central orchestrator enabling isolated child-process tests with deterministic fake-kernel environment.
- Risks: Complex IO/epoll comparison logic; potential false negatives on buffering/timing; module-name normalization (`-` vs `_`) handled but subtle.
- Study notes: Rootfs dirtiness guard checks timestamp against `stamp-rootfs`; expected-fail semantics require both nonzero exit and matching expected outputs.

### `sources/base-system/kmod/testsuite/testsuite.h`
- Purpose: Public harness contract for defining/running tests and describing per-test config/output expectations.
- Important symbols/configuration: `enum test_config`, env var names (`S_TC_*`), `struct test`, `DEFINE_TEST*`, `TESTSUITE_MAIN`, `EXEC_TOOL`.
- Dependencies: shared macro helpers and linker section support (`kmod_tests` section).
- Integration role: Declarative test registration API consumed by all test files.
- Risks: Contract changes ripple across all tests; comments for `TC_DELETE_MODULE_RETCODES` mention `init_module()` (copy/paste doc bug).
- Study notes: Module assertions (`modules_loaded`, `modules_not_loaded`) are comma-separated and checked after test execution.

### `sources/base-system/kmod/testsuite/uname.c`
- Purpose: `LD_PRELOAD` override for `uname()` to inject test kernel release string.
- Important symbols/configuration: env `TESTSUITE_UNAME_R`, `dlsym(RTLD_NEXT, "uname")`, `TS_EXPORT`.
- Dependencies: libc `uname`, process environment availability.
- Integration role: Enables kernel-version-dependent behavior tests without changing host kernel.
- Risks: Early glibc calls before `main` skip override intentionally; too-long release string triggers failure path.
- Study notes: Safe-guards against calling `getenv()` when `environ` is not initialized.

