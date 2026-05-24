# Research: sources/virtualization-containers/qemu/tests/functional/qemu_test/linuxkernel.py

Source group: `group-036845-7dfbb6ad386c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/__init__.py`
- Purpose: Package façade that re-exports core test classes, helpers, decorators, and utility functions for functional tests.
- Important symbols/config: Centralizes imports like `Asset`, `QemuBaseTest/QemuSystemTest`, console command helpers, archive/uncompress helpers, and skip decorators.
- Dependencies: Pure intra-package imports from sibling modules.
- Integration role: Enables concise usage (`from qemu_test import ...`) in test files such as tuxrun tests.
- Risks: Import-time failures if any dependency module has missing runtime deps (for example `pygdbmi` in `gdb.py` if imported eagerly by consumers).
- Study notes: Good map of package surface area; use this first to identify intended public API.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/archive.py`
- Purpose: Unified archive extraction helpers (`tar`, `zip`, `cpio`, `deb`) with format guessing.
- Important symbols/config: `archive_extract()`, `guess_archive_format()`, format-specific helpers; supports `Asset`, path strings, and some file-like objects.
- Dependencies: `tarfile`, `zipfile`, subprocess tools (`cpio`, `ar`), `Asset`.
- Integration role: Used by test base classes to unpack downloaded test artifacts into scratch dirs.
- Risks: Uses `chdir()` process-wide (thread-safety hazard); external tool dependency (`cpio`, `ar`) not prevalidated here; `.deb` path assumes third member from `ar t`; cpio member filtering unsupported.
- Study notes: `tarfile.data_filter` handling is a security-conscious extraction detail worth preserving.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/asset.py`
- Purpose: Asset download/cache subsystem with hash validation, retry behavior, and suite-level precaching.
- Important symbols/config: `Asset`, `AssetError`; env vars `QEMU_TEST_CACHE_DIR`, `QEMU_TEST_REFRESH_CACHE`, `QEMU_TEST_NO_DOWNLOAD`, `QEMU_TEST_PRECACHE`; cache file naming by hash.
- Dependencies: `urllib.request`, filesystem APIs, `unittest` suite traversal.
- Integration role: Core for reproducible functional tests that need remote kernels/rootfs/images.
- Risks: Concurrency logic relies on temp file conventions and polling; broad exception handlers obscure root causes; URL/hash xattrs are best-effort; only SHA-256 supported.
- Study notes: Read `fetch()` + `_try_to_fetch()` together; transient vs non-transient `AssetError` controls skip/fail behavior.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/cmd.py`
- Purpose: Console interaction primitives for VM-driven functional tests plus binary lookup helpers.
- Important symbols/config: `which()`, `wait_for_console_pattern()`, `interrupt_interactive_console_until_pattern()`, `exec_command*()`, `get_qemu_img()`.
- Dependencies: VM object with `console_socket`; test object providing `fail`, `skipTest`, and logging.
- Integration role: Foundation for interactive boot/login/command assertions across many tests.
- Risks: Byte-at-a-time blocking reads may hang if no timeout upstream; closes console on failure path; simplistic `which()` checks only execute bit and PATH entries directly.
- Study notes: `_console_interaction()` is the central state machine; all higher-level helpers are thin wrappers.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/config.py`
- Purpose: Minimal host/build configuration helpers.
- Important symbols/config: `BUILD_DIR` (computed at import from `MESON_BUILD_ROOT`), `dso_suffix()` by platform.
- Dependencies: `os`, `platform`, `pathlib`.
- Integration role: Shared location for build-tree paths and plugin suffix selection.
- Risks: Import-time hard failure if `MESON_BUILD_ROOT` missing; this affects any module importing `BUILD_DIR`.
- Study notes: `_source_dir()` exists but is unused in this snippet; `BUILD_DIR` is eager, not lazy.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/decorators.py`
- Purpose: Skip decorators for environment, host capabilities, dependency presence, and policy gates.
- Important symbols/config: `skipIfMissingEnv`, `skipIfMissingCommands`, `skipFlakyTest`, `skipUntrustedTest`, `skipBigDataTest`, `skipSlowTest`, `skipLockedMemoryTest`, OS/machine/import guards.
- Dependencies: `unittest.skipIf/skipUnless`, `platform`, `resource`, command lookup from `.cmd.which`.
- Integration role: Encodes test selection policy cleanly at test-definition time.
- Risks: Checks run at decoration/import time (environment changes later won’t apply); command/import probing is coarse (no version checks).
- Study notes: Env-controlled policy flags are a key CI contract; list and document them centrally if extending.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/gdb.py`
- Purpose: Small wrapper over `pygdbmi` for MI-mode GDB command execution and output parsing.
- Important symbols/config: `GDB.cli()`, `get_payload()`, `get_addr()`, `get_log()`, `get_console()`, `exit()`; constructor options `echo/suffix/prompt`.
- Dependencies: `pygdbmi` imported lazily in `__init__`, `re`.
- Integration role: Provides test-friendly GDB automation without exposing full MI details.
- Risks: `get_payload()` unpacks dict values by position (`o.values()`), which is brittle; output parsing assumes predictable payload structure.
- Study notes: `TimeoutError` is rebound onto class from `pygdbmi.constants` for caller convenience.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/linuxkernel.py`
- Purpose: Specialized system test base for Linux kernel boot and guest-network download validation.
- Important symbols/config: `LinuxKernelTest` extends `QemuSystemTest`; `KERNEL_COMMON_COMMAND_LINE`; regex and fixed-string console wait methods; `launch_kernel()`; `check_http_download()`.
- Dependencies: `.cmd` helpers, `.utils.get_usernet_hostfwd_port`, `urllib`, `hashlib`, `re`, `time`, logging.
- Integration role: Reusable flow for kernel boot assertions and data-path checks in guest/host networking scenarios.
- Risks: Regex wait loop relies on `readline()` progress and external timeout parameter; potential busy-wait on empty lines; hardcoded panic failure string in non-regex path.
- Study notes: Compare byte-socket console handling (`cmd.py`) vs file-based regex handling here; they are distinct interaction models.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/ports.py`
- Purpose: Deterministic local TCP port allocation helper with file lock coordination.
- Important symbols/config: `Ports` context manager, PID-derived `[PORTS_START, PORTS_END)` range, `find_free_port(s)`.
- Dependencies: `fcntl`, `socket`, `BUILD_DIR`.
- Integration role: Avoids cross-test port collisions in parallel functional runs.
- Risks: PID-based partition can still collide across namespaces/process reuse; bind-check race remains between probe and later actual bind by consumer.
- Study notes: Lock file is range-scoped (`.port_lock.<start>`), so serialization is per computed range, not global.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/tesseract.py`
- Purpose: OCR utility wrapper for extracting text from screenshots in tests.
- Important symbols/config: `tesseract_ocr(image_path)` returns cleaned non-empty lines or `None` on command failure.
- Dependencies: External `tesseract` binary via `subprocess.run`, `logging`.
- Integration role: Enables text assertions from graphical outputs where serial console may be unavailable.
- Risks: No explicit timeout; return `None` collapses all failure reasons; OCR quality nondeterminism can cause flaky assertions.
- Study notes: Caller should gate with `skipIfMissingCommands("tesseract")` and handle `None` robustly.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/testcase.py`
- Purpose: Main functional test framework: lifecycle, path helpers, logging, VM creation/teardown, asset + archive helpers.
- Important symbols/config: `QemuBaseTest`, `QemuUserTest`, `QemuSystemTest`; env vars `QEMU_TEST_QEMU_BINARY`, `QEMU_TEST_KEEP_SCRATCH`, `QEMU_TEST_PRECACHE`, `QEMU_TEST_QMP_BACKDOOR`; helper methods `build_file`, `scratch_file`, `log_file`, `require_*`.
- Dependencies: `pycotap`, `qemu.machine.QEMUMachine`, `qemu.utils` accelerator probes, local archive/asset/uncompress modules.
- Integration role: Backbone for nearly all functional tests; standardizes setup, logging artifacts, VM orchestration, and TAP execution.
- Risks: Strong env preconditions; import/use of `BUILD_DIR` can fail early; teardown swallows VM shutdown exceptions into logs; shared logger handlers need careful cleanup.
- Study notes: `main()` implements both precache mode and TAP-mode test execution; review this for CI behavior and failure reporting paths.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/tuxruntest.py`
- Purpose: Reusable baseline test flow for booting tuxboot/tuxrun images and executing sanity commands.
- Important symbols/config: `TuxRunBaselineTest`, default command line fields (`console`, `root`, `wait_for_shutdown`), methods `fetch_tuxrun_assets()`, `prepare_run()`, `run_tuxtest_tests()`, `common_tuxrun()`.
- Dependencies: Public `qemu_test` API (`QemuSystemTest`, console helpers, `which`, `get_qemu_img`), filesystem (`os.remove`).
- Integration role: Template superclass for LKFT-style platform tests with minimal per-machine overrides.
- Risks: Assumes guest prompt/messages are stable (`tuxtest login`, PS1, halt message); unconditional `os.remove(disk)` can fail if already removed/locked.
- Study notes: `setUp()` documents the intended override points (`tuxboot`, `console`, `root`, `extradev`).

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/uncompress.py`
- Purpose: Compression-format detection and decompression helpers (`xz`, `gz`, `zstd`).
- Important symbols/config: `uncompress()`, `guess_uncompress_format()`, format-specific functions.
- Dependencies: `gzip`, `lzma`, external `zstd` binary, `Asset`.
- Integration role: Common utility used before booting downloaded disk images/rootfs.
- Risks: `zstd_uncompress()` attempts `os.remove(output_path)` on failure even if file absent; format guess typo in error message (`cformat`); external tool availability not enforced here.
- Study notes: Output existence short-circuit means stale decompressed files can be reused silently.

## `sources/virtualization-containers/qemu/tests/functional/qemu_test/utils.py`
- Purpose: Small misc utilities for networking info parsing and image/file sizing.
- Important symbols/config: `get_usernet_hostfwd_port(vm)`, `pow2ceil()`, `file_truncate()`, `image_pow2ceil_expand()`.
- Dependencies: `qemu.utils.get_info_usernet_hostfwd_port`, filesystem ops.
- Integration role: Shared helpers for tests needing hostfwd lookup and image alignment.
- Risks: Assumes `vm.cmd('human-monitor-command', ...)` response format is parseable by qemu utils helper; file operations mutate in place.
- Study notes: `pow2ceil(0) -> 1` is explicit; check callers for expected zero-size semantics.

