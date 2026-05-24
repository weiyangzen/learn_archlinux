# Research: sources/virtualization-containers/qemu/scripts/qom-cast-macro-clean-cocci-gen.py

Source group: `group-036618-37ad48470d59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/scripts/mkemmc.sh`
- **Purpose:** Builds a composite raw eMMC image from user/boot/RPMB images and prints matching QEMU `-drive/-device emmc` args.
- **Key symbols/config:** `process_size()` (size parsing/rounding), `check_truncation()`, options `-b/-B/-r`, caps (`32640K` boot, `16384K` RPMB), alignment rules (128K for boot/RPMB; power-of-2 or 512-byte for large user area).
- **Dependencies/integration:** Uses `wc`, `truncate`, `dd`; output consumed by QEMU `emmc` device with partition size properties.
- **Risks:** Silent truncation (warn-only), sparse writes may hide storage assumptions, shell arithmetic edge cases; help text typo (`USER_ING`).
- **Study notes:** Layout is strict: boot1 + boot2 + rpmb + user data, tracked via `pos` and final `truncate`.

## `sources/virtualization-containers/qemu/scripts/modinfo-collect.py`
- **Purpose:** Replays compile commands in preprocess mode to extract `MODINFO` markers from C sources.
- **Key symbols/config:** `process_command()` strips build-output flags (`-MF/-MQ/-o/-c`), appends `-DQEMU_MODINFO -E`.
- **Dependencies/integration:** Reads `compile_commands.json`, runs compiler command from that DB, feeds output to modinfo generation pipeline.
- **Risks:** Assumes `entry['command']` string exists and is shell-splittable; no stderr capture for failed preprocess beyond return code.
- **Study notes:** Supports optional `--target` and emits `MODINFO_START ... MODINFO_END` arch marker.

## `sources/virtualization-containers/qemu/scripts/modinfo-generate.py`
- **Purpose:** Parses modinfo text files and emits C initializer for `qemu_modinfo[]`.
- **Key symbols/config:** `parse_line()`, `parse_modinfo()`, dependency filtering via `kconfig` and `--devices`; `--skip-missing-deps` performs iterative pruning.
- **Dependencies/integration:** Consumes outputs from modinfo collection stage; output C is compiled into QEMU module metadata.
- **Risks:** `config[1]` indexing assumes valid `key=value` lines; malformed modinfo lines fail hard (`unknown` kind -> exit).
- **Study notes:** Tracks dependency names stripped of quotes (`dep_names`) and validates closure before codegen.

## `sources/virtualization-containers/qemu/scripts/mtest2make.py`
- **Purpose:** Converts Meson introspection JSON into Makefile targets for test/benchmark suites.
- **Key symbols/config:** `Suite` (`deps`, `speeds`), speed filters (`quick/slow/thorough`), `emit_prolog()/emit_suite()`.
- **Dependencies/integration:** Input from Meson `--tests`/introspection JSON on stdin; output embedded in QEMU Make-based test entrypoints.
- **Risks:** Relies on expected JSON schema (`cmd`, `depends`, `suite`), limited error handling.
- **Study notes:** Handles suite suffixes (`-slow`, `-thorough`) and maps target dependencies to ninja goals.

## `sources/virtualization-containers/qemu/scripts/nsis.py`
- **Purpose:** Helper to stage Windows install tree and invoke `makensis`.
- **Key symbols/config:** `find_deps()` recursively parses `objdump -p` DLL dependencies; optional signing via `SIGNCODE` env.
- **Dependencies/integration:** Calls `make install DESTDIR=...`, copies dependent DLLs, generates `.nsh` fragments, then runs `makensis`.
- **Risks:** `subprocess.run()` calls mostly unchecked; assumes `objdump`/`makensis` availability and DLL search path correctness.
- **Study notes:** Adds `-DW64` for `aarch64`/`x86_64`; cleans temp tree in `finally`.

## `sources/virtualization-containers/qemu/scripts/probe-gdb-support.py`
- **Purpose:** Detects GDB-supported architectures and maps them to QEMU target names.
- **Key symbols/config:** `MAP` dict (`gdb arch` -> `qemu targets`), probes via `gdb -ex "set architecture"`.
- **Dependencies/integration:** Used by gdbstub tests to skip unsupported targets cleanly.
- **Risks:** Parsing depends on exact GDB output text (`Valid arguments are ...`); unmapped arches are silently ignored.
- **Study notes:** Outputs space-separated target list.

## `sources/virtualization-containers/qemu/scripts/python_qmp_updater.py`
- **Purpose:** Source-to-source updater for Python tests: rewrites simple `.qmp()` + empty-return assertions to `.cmd(...)`.
- **Key symbols/config:** Regex-driven engine (`start_reg`, `success_reg_templ`), `find_closing_brace()`, `update()`.
- **Dependencies/integration:** Bulk migration tool used on test files (`git grep ... | xargs ...`).
- **Risks:** Regex/parser can mis-handle complex syntax/comments; writes files in place.
- **Study notes:** Intentionally leaves non-matching patterns unchanged and prints suspicious snippets for manual review.

## `sources/virtualization-containers/qemu/scripts/qapi-gen.py`
- **Purpose:** Thin execution shim for QAPI generator.
- **Key symbols/config:** `from qapi import main`; `sys.exit(main.main())`.
- **Dependencies/integration:** Lets build scripts run QAPI generator without package install complexity.
- **Risks:** None beyond Python import path/environment issues.
- **Study notes:** Pure wrapper, no business logic.

## `sources/virtualization-containers/qemu/scripts/qcow2-to-stdout.py`
- **Purpose:** Converts input disk image to qcow2 and streams to stdout with deterministic layout.
- **Key symbols/config:** qcow2 constants; sparse cluster scan (`clusters_with_data()`), optional FUSE export via `qemu-storage-daemon`, metadata builders (`write_features`, header/refcount/L1/L2 writers).
- **Dependencies/integration:** Uses `qemu-storage-daemon` for non-raw input, emits directly for pipelines/artifacts.
- **Risks:** Complex manual qcow2 serialization (offset/refcount math), cleanup in context manager references vars created in `try` path, assumes SEEK_DATA/SEEK_HOLE support.
- **Study notes:** Supports external data file mode (`-d`) and `data_file_raw` (`-R`), with strict CLI validation.

## `sources/virtualization-containers/qemu/scripts/qemu-binfmt-conf.sh`
- **Purpose:** Registers QEMU user emulators with Linux `binfmt_misc` (directly, Debian templates, or systemd units).
- **Key symbols/config:** Large per-arch ELF magic/mask tables, `qemu_normalize()`, flags (`credential`, `persistent`, `preserve-argv0`, `ignore-family`).
- **Dependencies/integration:** Touches `/proc/sys/fs/binfmt_misc`, `update-binfmts`, or `/etc/binfmt.d`; key for transparent foreign-binary execution.
- **Risks:** Privileged operations; broad architecture table maintenance burden; correctness of family filtering affects host-native bypass logic.
- **Study notes:** Supports host override via `HOST_ARCH`, and target narrowing with `--systemd CPU|ALL`.

## `sources/virtualization-containers/qemu/scripts/qemu-gdb.py`
- **Purpose:** Entry loader for QEMU-specific GDB Python commands/functions.
- **Key symbols/config:** Registers `qemu` command prefix and modules (`coroutine`, `mtree`, `aio`, `tcg`, `timers`).
- **Dependencies/integration:** Run from GDB (`source scripts/qemu-gdb.py`) during QEMU debugging.
- **Risks:** Depends on GDB Python API and local module path manipulation.
- **Study notes:** Sets default SIGUSR1 handling to pass/noprint/nostop and full Python stack traces.

## `sources/virtualization-containers/qemu/scripts/qemu-plugin-symbols.py`
- **Purpose:** Extracts API function symbols marked `QEMU_PLUGIN_API` from plugin header.
- **Key symbols/config:** Regex over header content; asserts count of matches equals marker count.
- **Dependencies/integration:** Likely feeds linker/export control generation for plugin ABI.
- **Risks:** Regex may break on unusual attributes/signatures; `assert` aborts on mismatch.
- **Study notes:** Outputs sorted symbol block as `{ name; ... };`.

## `sources/virtualization-containers/qemu/scripts/qemu-stamp.py`
- **Purpose:** Produces deterministic stamp/hash string from args and/or file contents.
- **Key symbols/config:** SHA-1 accumulator; `--` separator switches to file hashing mode.
- **Dependencies/integration:** Build-system stamp keys for regeneration triggers.
- **Risks:** SHA-1 is fine for stamping but not cryptographic integrity.
- **Study notes:** Prefixes `_` so resulting symbol-safe identifier does not start with digit.

## `sources/virtualization-containers/qemu/scripts/qemu-trace-stap`
- **Purpose:** CLI for SystemTap-based QEMU trace probe listing and live tracing.
- **Key symbols/config:** Subcommands `run`/`list`; probe prefix derived from binary name; tapset dir discovery relative to binary.
- **Dependencies/integration:** Requires `stap` plus installed/generated QEMU tapsets.
- **Risks:** PATH-based binary lookup; uses `subprocess.call/Popen` with minimal error detail.
- **Study notes:** Uses 8MB stap buffer (`-s 8`) to reduce dropped events for high-frequency probes.

## `sources/virtualization-containers/qemu/scripts/qemu-version.sh`
- **Purpose:** Emits C macros for package/version strings.
- **Key symbols/config:** Uses `git describe --match 'v*' --dirty` when `pkgversion` missing.
- **Dependencies/integration:** Build step generating compile-time version metadata.
- **Risks:** In non-git or shallow contexts, pkgversion may be empty; script handles fallback.
- **Study notes:** Outputs `QEMU_PKGVERSION` and `QEMU_FULL_VERSION`.

## `sources/virtualization-containers/qemu/scripts/qmp_helper.py`
- **Purpose:** Shared Python helpers for GHES/CPER injection tools over QMP.
- **Key symbols/config:** `util` parsers/encoders, `guid` class, `qmp` connection/send layer, CPER constants (`BLOCK_STATUS_BITS`, `ERROR_SEVERITY`, etc.), `cper_guid` catalog.
- **Dependencies/integration:** Depends on `qemu.qmp.legacy.QEMUMonitorProtocol`; central utility for error-injection command classes.
- **Risks:** Broad `except Exception` in QMP send path; several validation messages appear typoed (“too little” when checking max); partial static typing.
- **Study notes:** Supports argument-to-bitmap expansion, BCD timestamp encoding, base64 payload send via `inject-ghes-v2-error`.

## `sources/virtualization-containers/qemu/scripts/qom-cast-macro-clean-cocci-gen.py`
- **Purpose:** Generates Coccinelle rules to remove redundant QOM cast macros.
- **Key symbols/config:** `patterns` for macro declarations; `print_cocci_rule()` emits match/replace snippet.
- **Dependencies/integration:** Used with `spatch` and `scripts/cocci-macro-file.h` for tree-wide cleanup.
- **Risks:** Regex-only parsing can emit duplicate or overbroad rules depending on headers.
- **Study notes:** Reads many files from argv; silently skips unreadable files.

## `sources/virtualization-containers/qemu/scripts/rdma-migration-helper.sh`
- **Purpose:** Detects/creates/cleans RDMA RXE links for migration tests.
- **Key symbols/config:** `rdma_rxe_detect/setup/clean`, `IP_FAMILY` env (`ipv4|ipv6`), interface filters excluding `lo/tun/tap`.
- **Dependencies/integration:** Uses `rdma`, `ip`, `modprobe`; assists test setup scripts.
- **Risks:** `setup/clean` require root; cleanup unloads module globally (`modprobe -r rdma_rxe`).
- **Study notes:** `setup` currently configures both IPv4 and IPv6 regardless of `IP_FAMILY`.

## `sources/virtualization-containers/qemu/scripts/refresh-pxe-roms.sh`
- **Purpose:** Rebuilds PXE ROM artifacts from `roms/`.
- **Key symbols/config:** Targets include `pxerom` and optional `efirom` if `EfiRom` tool exists.
- **Dependencies/integration:** Make-based ROM refresh utility used by maintainers.
- **Risks:** Uses `which`; fixed `-j4`; assumes run from QEMU tree root.
- **Study notes:** Runs `make clean` after build.

## `sources/virtualization-containers/qemu/scripts/render_block_graph.py`
- **Purpose:** Renders QEMU block graph (via QMP) to Graphviz output.
- **Key symbols/config:** `perm()` encoder, `render_block_graph()`, `LibvirtGuest` adapter for `virsh qemu-monitor-command`.
- **Dependencies/integration:** Needs `graphviz` Python package and QMP access (socket or libvirt guest name).
- **Risks:** Assumes debug command `x-debug-query-block-graph` exists; limited error handling around external commands.
- **Study notes:** Node shapes reflect type (`block-driver` ellipse, job/backend box); edge labels include perm/shared-perm.

## `sources/virtualization-containers/qemu/scripts/replay-dump.py`
- **Purpose:** Decodes and prints QEMU record/replay stream events.
- **Key symbols/config:** `ReplayState`, version-specific decode tables (`v5/v6/v7/v12/v13`), per-event decoder functions.
- **Dependencies/integration:** Diagnostic/offline tooling for replay stream inspection.
- **Risks:** Many events remain unimplemented and abort decode; strict version handling.
- **Study notes:** Handles checkpoint semantics and async-event formats that changed across replay versions.

## `sources/virtualization-containers/qemu/scripts/rust-to-clang-target-test.sh`
- **Purpose:** Self-test for Rust target triple conversion helper.
- **Key symbols/config:** `test_case()` compares expected conversion output and exits on first failure.
- **Dependencies/integration:** Sources `rust-to-clang-target.sh`; intended for quick regression checks.
- **Risks:** Covers only listed cases; not exhaustive.
- **Study notes:** Focuses on Apple sim suffixes, RISC-V ISA suffix stripping, ESP-IDF mapping.

## `sources/virtualization-containers/qemu/scripts/rust-to-clang-target.sh`
- **Purpose:** Converts Rust target triples into Clang-compatible target triples.
- **Key symbols/config:** Normalizes `riscv32*`/`riscv64*`, `aarch64`->`arm64` for Apple, `sim`->`simulator`, `espidf` -> `elf`.
- **Dependencies/integration:** Shell helper used where Rust/Clang triple interoperability is needed.
- **Risks:** Position-based parsing assumes up to 4 triple components; unusual triples may map incorrectly.
- **Study notes:** Reassembles only non-empty components.

## `sources/virtualization-containers/qemu/scripts/shaderinclude.py`
- **Purpose:** Converts shader source file into C string literal declaration.
- **Key symbols/config:** Output variable name derived from basename (`-`/`.` -> `_`), emits `static GLchar <var>_src[]`.
- **Dependencies/integration:** Build-time embed of GLSL source into C.
- **Risks:** No escaping of embedded quotes/backslashes in shader lines.
- **Study notes:** Forces `\n` newlines and final extra blank line literal.

## `sources/virtualization-containers/qemu/scripts/signrom.py`
- **Purpose:** Validates and writes option ROM with corrected checksum byte.
- **Key symbols/config:** Verifies `0x55aa` magic; uses third byte * 512 as ROM size; computes additive checksum complement.
- **Dependencies/integration:** ROM post-processing in firmware/option ROM workflows.
- **Risks:** Uses `ord()` on bytes slices (works but old-style); warns if preexisting checksum nonzero.
- **Study notes:** Pads/truncates to declared size minus checksum byte, then appends computed checksum.

## `sources/virtualization-containers/qemu/scripts/simpletrace.py`
- **Purpose:** Parses binary logs from QEMU “simple” trace backend and dispatches to analyzer callbacks.
- **Key symbols/config:** Header constants (`header_magic`, format v4), record readers, `Analyzer` (deprecated) and `Analyzer2`, `process/run`.
- **Dependencies/integration:** Depends on `tracetool.read_events` metadata to decode payloads correctly.
- **Risks:** Format compatibility strict; wrong events file causes decode exceptions; deprecated API still present.
- **Study notes:** Supports dynamic event-ID mapping records and built-in dropped-event handling.

## `sources/virtualization-containers/qemu/scripts/symlink-install-tree.py`
- **Purpose:** Builds `qemu-bundle` tree of symlinks based on Meson `--installed` introspection.
- **Key symbols/config:** `destdir_join()` handles Windows drive/path joining edge case.
- **Dependencies/integration:** Requires `MESONINTROSPECT` env command and installed-map JSON output.
- **Risks:** Symlink creation on Windows may fail without Developer Mode; existing links ignored only for `EEXIST`.
- **Study notes:** Keeps directory creation and symlink emission minimal and deterministic.

## `sources/virtualization-containers/qemu/scripts/tracetool.py`
- **Purpose:** CLI front-end for trace code generation (`tracetool.generate`).
- **Key symbols/config:** Options `--backends`, `--format`, `--group`, `--binary`, `--probe-prefix`, backend validation/listing.
- **Dependencies/integration:** Entry point used by build system to generate tracing artifacts for chosen backends/formats.
- **Risks:** Uses `getopt` (less ergonomic validation); hard requirements for stap format args.
- **Study notes:** Reads/merges multiple trace-events files then writes one output.

## `sources/virtualization-containers/qemu/scripts/u2f-setup-gen.py`
- **Purpose:** Generates libu2f-emu setup directory (EC key, self-signed cert, entropy, counter).
- **Key symbols/config:** `generate_ec_key_pair()`, `generate_certificate()`, `write_setup_dir()`.
- **Dependencies/integration:** Requires `cryptography` and `OpenSSL` Python libs; used for USB U2F emulation setup.
- **Risks:** Self-signed cert and local secret material written unencrypted; directory must not preexist.
- **Study notes:** Uses P-256 (`SECP256R1`), 48-byte entropy, counter initialized to 0.

## `sources/virtualization-containers/qemu/scripts/undefsym.py`
- **Purpose:** Emits linker `-Wl,-u,<sym>` flags for symbols needed by shared modules from static library.
- **Key symbols/config:** `filter_lines_set()` filters `nm -P -g` output by undefined/defined class.
- **Dependencies/integration:** Helps module DSOs pull in required utility symbols not referenced by main executable.
- **Risks:** Assumes `nm -P` output token format; weak diagnostics on malformed lines.
- **Study notes:** Intersects “defined in staticlib” with “undefined in modules” and prints sorted unique flags.

## `sources/virtualization-containers/qemu/scripts/update-linux-headers.sh`
- **Purpose:** Imports/sanitizes Linux kernel headers into QEMU `linux-headers/` and `include/standard-headers/`.
- **Key symbols/config:** `cp_portable()` performs include/type rewrites and safety checks; per-arch loop via `headers_install`; architecture-specific extras.
- **Dependencies/integration:** Heavy maintenance script tying QEMU ABI headers to upstream kernel headers.
- **Risks:** Sed-based transformations are fragile; unexpected includes cause hard failure; needs kernel build tools.
- **Study notes:** Also copies licensing files (`COPYING`, `LICENSES/...`) and creates bridge headers to standard-headers.

## `sources/virtualization-containers/qemu/scripts/update-mips-syscall-args.sh`
- **Purpose:** Regenerates MIPS O32 syscall argument-count table from current strace sources.
- **Key symbols/config:** Downloads strace tables via `curl`, compiles temporary generator C program, writes `linux-user/mips/syscall-args-o32.c.inc`.
- **Dependencies/integration:** Requires network, C compiler, and strace upstream layout stability.
- **Risks:** Pulls from moving `master`; reproducibility and breakage risk if strace file paths change.
- **Study notes:** Creates placeholder `subcallent.h` files to satisfy includes.

## `sources/virtualization-containers/qemu/scripts/update-syscalltbl.sh`
- **Purpose:** Copies syscall table files from Linux tree into QEMU `linux-user/*` targets.
- **Key symbols/config:** `TBL_LIST` source/destination mapping pairs across many architectures.
- **Dependencies/integration:** Sync tool for syscall emulation data refresh.
- **Risks:** Blind copy; depends on Linux tree path conventions remaining stable.
- **Study notes:** Simple loop with fail-fast copy errors.

## `sources/virtualization-containers/qemu/scripts/userfaultfd-wrlat.py`
- **Purpose:** BCC/eBPF tool to histogram userfaultfd write-protect fault latency.
- **Key symbols/config:** Embedded BPF program with kprobe/kretprobe on `handle_userfault`, histogram `ev_delta_hist`.
- **Dependencies/integration:** Requires Python BCC stack and kernel symbols; runtime observability helper.
- **Risks:** Kernel-version dependency on probed function/signature; script typo/comment (`KRPOBEs`) only cosmetic.
- **Study notes:** Periodically prints log2 histogram in ms (`interval`, optional `count`).

## `sources/virtualization-containers/qemu/scripts/vmstate-static-checker.py`
- **Purpose:** Compares two `-dump-vmstate` JSON files for migration compatibility regressions.
- **Key symbols/config:** Recursive checks over sections/descriptions/fields, rename exceptions (`changed_names`, `get_changed_sec_name`), `taint` exit code.
- **Dependencies/integration:** QA/static validation for migration stream stability across QEMU versions.
- **Risks:** Heuristic allowances can miss/overaccept changes; complexity in substruct/unused-size handling.
- **Study notes:** Supports `--reverse` to invert migration direction analysis.

## `sources/virtualization-containers/qemu/scripts/xen-detect.c`
- **Purpose:** Compile-time probe program validating Xen API availability per `CONFIG_XEN_CTRL_INTERFACE_VERSION`.
- **Key symbols/config:** Version-specific `#elif` blocks (41100, 41000, 40900, 40800, 40701) with representative API calls.
- **Dependencies/integration:** Used by build/configure checks to ensure required Xen headers/libs and symbol versions.
- **Risks:** Tight coupling to Xen API signatures; needs maintenance for newer interface versions.
- **Study notes:** Intentionally undefines compat macros in newer stable-lib cases to enforce target API.

## `sources/virtualization-containers/qemu/scripts/xml-preprocess-test.py`
- **Purpose:** Unit tests for `xml-preprocess.py`.
- **Key symbols/config:** Tests include handling of include/env/sys/custom vars, conditionals, foreach, warnings/errors, command execution.
- **Dependencies/integration:** Standard `unittest`; imports module via `importlib.import_module("xml-preprocess")`.
- **Risks:** Executes shell command in tests (`echo`); platform/path nuances could affect include behavior.
- **Study notes:** Confirms both functional behavior and error raising paths.

## `sources/virtualization-containers/qemu/scripts/xml-preprocess.py`
- **Purpose:** Generic XML preprocessor supporting include/vars/conditionals/loops/warnings/commands before pretty-print.
- **Key symbols/config:** `Preprocessor` with staged `_pp_*` transforms, iterative fixed-point pass in `preprocess()`, CLI `input.xml [output.xml]`.
- **Dependencies/integration:** Uses regex-heavy text transforms and `minidom` for output formatting.
- **Risks:** Uses `eval` for condition expressions and `subprocess.check_output(..., shell=True)` for `<?cmd?>` (security-sensitive); regex parsing may break on complex XML.
- **Study notes:** `sys_vars` include `ARCH/SOURCE/CURRENT`; custom vars via `<?define ...?>`; whitespace compaction occurs early (`_pp_blanks`).

