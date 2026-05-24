# Research: sources/base-system/systemd/src/coredump/coredump-kernel-helper.c

Source group: `group-008624-a424fa2977b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `coredump-backtrace.c`
- Purpose: handles `--backtrace` mode by parsing crash metadata from argv, importing one journal entry from stdin, and emitting a backtrace-tagged journal message.
- Important symbols/configuration: `coredump_backtrace()`, `JournalImporter`, `coredump_context_parse_from_argv()`, `coredump_context_build_iovw()`, `MESSAGE_ID=SD_MESSAGE_BACKTRACE_STR`.
- Dependencies: journal importer (`journal_importer_process_data`/`journal_importer_eof`), iovec wrapper helpers, `sd_journal_sendv`.
- Integration role: alternate entry path from `coredump.c` used when caller already provides formatted backtrace payload.
- Risks: partial stdin entry falls back to synthetic `MESSAGE=`; malformed imported entry fails entire flow; relies on argv layout (`--backtrace` skip logic).
- Study notes: contrast with kernel/socket paths; this path does not move stdio or process raw core bytes.

## `coredump-backtrace.h`
- Purpose: public declaration for backtrace-mode entrypoint.
- Important symbols/configuration: `int coredump_backtrace(int argc, char *argv[]);`
- Dependencies: none beyond consumers.
- Integration role: included by main dispatcher (`coredump.c`).
- Risks: minimal; interface stability matters for call-site argument contract.
- Study notes: thin header, no shared structs.

## `coredump-config.c`
- Purpose: parses `coredump.conf` + drop-ins and normalizes runtime config values.
- Important symbols/configuration: enum string table for `CoredumpStorage`; `coredump_parse_config()`; `coredump_storage_size_max()`.
- Dependencies: `config_parse_standard_file_with_dropins`, generated `coredump_gperf_lookup`, `dlopen_dw_has_dwfl_set_sysroot()`.
- Integration role: consumed by kernel-helper and receiver before submit path.
- Risks: oversized `JournalSizeMax` is silently clamped; `EnterNamespace` auto-disabled when elfutils lacks needed API.
- Study notes: compile-time assert ties journal max to importer data-size ceiling.

## `coredump-config.h`
- Purpose: config model and compile-time limits for processing/storage.
- Important symbols/configuration: `PROCESS_SIZE_MAX` (arch-dependent), `JOURNAL_SIZE_MAX` (fuzzing override), `CoredumpStorage`, `CoredumpConfig`, `COREDUMP_CONFIG_NULL`.
- Dependencies: forward parser types, `CONFIG_PARSER_PROTOTYPE`.
- Integration role: shared contract across helper/receive/submit/config parser.
- Risks: limit macros are policy-critical; wrong defaults can cause data loss or resource pressure.
- Study notes: `external_size_max`/`journal_size_max` separated from `process_size_max` to decouple storage vs analysis.

## `coredump-context.c`
- Purpose: central metadata lifecycle: parse argv/iovec metadata, enrich from `/proc`, and build journald iovec fields.
- Important symbols/configuration: `MetadataField` mapping, `coredump_context_build_iovw()`, `coredump_context_parse_from_argv()`, `coredump_context_parse_iovw()`, pidfd/namespace checks.
- Dependencies: heavy use of pidref/cgroup/procfs/signal/time utilities; iovec wrapper; namespace and pidfd APIs.
- Integration role: used by all ingestion paths (kernel, socket, backtrace) and before send/submit.
- Risks: strict duplicate/NUL checks can reject malformed forwarded metadata; procfs reads are best-effort and may race with process exit; pidfd validation is late but essential.
- Study notes: backward-compatibility logic only requires a minimal mandatory field set for socket protocol; supports newer fields (`%F`, `COREDUMP_CODE`) opportunistically.

## `coredump-context.h`
- Purpose: defines metadata schema and `CoredumpContext` state container.
- Important symbols/configuration: `MetadataField` enum ordering, `_META_ARGV_REQUIRED/_MAX`, `CoredumpContext` fields, `COREDUMP_CONTEXT_NULL`.
- Dependencies: `PidRef`, `iovec_wrapper`, forward types.
- Integration role: ABI-like internal contract across all coredump modules.
- Risks: enum order is protocol-significant for argv parsing compatibility.
- Study notes: comments explicitly tie enum positions to `core_pattern` specifiers and compatibility expectations.

## `coredump-forward.h`
- Purpose: lightweight forward declarations to reduce include coupling.
- Important symbols/configuration: forward typedefs for `CoredumpConfig`, `CoredumpContext`.
- Dependencies: `basic-forward.h`.
- Integration role: used in small headers (`send.h`, `submit.h`) to avoid full struct includes.
- Risks: none substantial.
- Study notes: standard systemd forward-header pattern.

## `coredump-gperf.gperf`
- Purpose: generates fast key→parser mapping for `[Coredump]` config directives.
- Important symbols/configuration: entries for `Storage`, `Compress`, `ProcessSizeMax`, `ExternalSizeMax`, `JournalSizeMax`, `KeepFree`, `MaxUse`, `EnterNamespace`.
- Dependencies: gperf toolchain, `conf-parser.h`, `coredump-config.h`.
- Integration role: compiled to `coredump-gperf.c`, called by `coredump_parse_config()`.
- Risks: generated mapping must stay aligned with `CoredumpConfig` offsets.
- Study notes: includes compiler warning pragmas for newer GCC quirks.

## `coredump-kernel-helper.c`
- Purpose: kernel-invoked crash handler path (no socket activation fd).
- Important symbols/configuration: `coredump_kernel_helper()`, stdio hardening (`fd_move_above_stdio`, `make_null_stdio`), forwarding decision tree.
- Dependencies: config/context/send/submit modules plus signal/log helpers.
- Integration role: primary ingest path from kernel `core_pattern` execution.
- Risks: must handle journald/PID1 crashes specially to avoid loops/deadlocks; parse/config failures are intentionally tolerated in parts.
- Study notes: prefers socket handoff (`coredump_send`) except for journald/PID1 where local submit is safer.

## `coredump-kernel-helper.h`
- Purpose: declaration for kernel-helper entrypoint.
- Important symbols/configuration: `coredump_kernel_helper(...)`.
- Dependencies: none.
- Integration role: imported by dispatcher in `coredump.c`.
- Risks: minimal.
- Study notes: interface mirrors backtrace helper style.

## `coredump-receive.c`
- Purpose: receives metadata datagrams + fd sentinels over `/run/systemd/coredump` socket and submits.
- Important symbols/configuration: `coredump_receive(int fd)`, sentinel state machine (`STATE_PAYLOAD`, `STATE_INPUT_FD_DONE`, `STATE_PID_FD_DONE`).
- Dependencies: socket/iovec/cmsg helpers; context parsing; submit path.
- Integration role: server-side counterpart to `coredump_send()`.
- Risks: protocol violations return `EBADMSG`; EOF vs zero-length datagram ambiguity handled carefully; asserts input fd presence.
- Study notes: compatible with older senders by allowing missing pidfd/mount-tree sentinels.

## `coredump-receive.h`
- Purpose: declaration for socket receive entrypoint.
- Important symbols/configuration: `int coredump_receive(int fd);`
- Dependencies: none.
- Integration role: used by main dispatch.
- Risks: none.
- Study notes: intentionally minimal API.

## `coredump-send.c`
- Purpose: sends metadata and fds to coredump service; optionally forwards into container namespace first.
- Important symbols/configuration: `coredump_send()`, truncating retry on `EMSGSIZE/ENOBUFS`, fd sentinels ordering; `coredump_send_to_container()` security gating.
- Dependencies: Unix seqpacket/socketpair + SCM creds/rights, pidref/pidfd/namespace/cgroup helpers.
- Integration role: handoff layer between kernel-helper and receiver; also performs cross-namespace relay logic.
- Risks: forwarding security depends on pidfd/dumpable checks and delegated cgroup policy; child namespace relay failures yield protocol errors.
- Study notes: credential translation uses SCM_CREDENTIALS to map PID/UID/GID into container namespaces.

## `coredump-send.h`
- Purpose: declares send and container-forward APIs.
- Important symbols/configuration: `coredump_send`, `coredump_send_to_container`.
- Dependencies: forward types header.
- Integration role: consumed by kernel-helper and namespace relay code.
- Risks: none in header itself.
- Study notes: captures split between plain send and policy-heavy forwarding.

## `coredump-submit.c`
- Purpose: core processing pipeline: save core file, optional compression, metadata extraction/stacktrace, journal submission.
- Important symbols/configuration: `coredump_submit()`, `save_external_coredump()`, `maybe_remove_external_coredump()`, namespace mount-tree attach, privilege drop, optional inline `COREDUMP=`.
- Dependencies: very broad (ACL/xattr/compression/bus/json/elf/journal/namespace/vacuum utilities).
- Integration role: terminal stage for both kernel and socket ingestion; produces persistent file + journal record.
- Risks: resource pressure handling is complex (tmpfs/cgroup memory heuristics); journald self-coredump path needs nonblocking journal fd; permission decisions rely on auxv parsing.
- Study notes: does pre/post vacuuming, supports package metadata JSON extraction, and only adds package name/version for main executable module.

## `coredump-submit.h`
- Purpose: declaration for submit pipeline function.
- Important symbols/configuration: `int coredump_submit(const CoredumpConfig*, CoredumpContext*);`
- Dependencies: forward declarations.
- Integration role: called by kernel-helper and receiver.
- Risks: none in header.
- Study notes: single high-level API hides substantial internal complexity.

## `coredump-vacuum.c`
- Purpose: disk usage GC for `/var/lib/systemd/coredump`.
- Important symbols/configuration: `coredump_vacuum()`, defaults (`DEFAULT_MAX_USE_*`, `DEFAULT_KEEP_FREE*`), per-UID oldest-file eviction heuristic.
- Dependencies: dir/stat/vfs/hashmap utilities.
- Integration role: called in submit path before and after writing new dumps.
- Risks: filename parsing assumes `core.<comm>.<uid>...` format; policy may disproportionately delete from UID with largest file count.
- Study notes: skips `exclude_fd` inode to avoid deleting just-created dump during post-write vacuum.

## `coredump-vacuum.h`
- Purpose: expose vacuum API.
- Important symbols/configuration: `coredump_vacuum(int exclude_fd, uint64_t keep_free, uint64_t max_use)`.
- Dependencies: shared forward defs.
- Integration role: used by submit and test.
- Risks: none.
- Study notes: simple boundary between policy engine and callers.

## `coredump.c`
- Purpose: top-level `systemd-coredump` dispatcher across three modes.
- Important symbols/configuration: `run()`, mode switch by `argv[1]=="--backtrace"` and `sd_listen_fds()` result (`0` kernel-helper, `1` receiver).
- Dependencies: helper/backtrace/receive modules, logging, daemon fd activation.
- Integration role: single executable entrypoint wiring process mode.
- Risks: unexpected fd count is fatal; assumes argv[1] access pattern is valid in caller context.
- Study notes: sets safe log target and disables dumpability early to avoid recursion.

## `coredump.conf`
- Purpose: sample/default configuration template for `systemd-coredump`.
- Important symbols/configuration: `[Coredump]` keys `Storage`, `Compress`, `ProcessSizeMax`, `ExternalSizeMax`, `JournalSizeMax`, `MaxUse`, `KeepFree`, `EnterNamespace`.
- Dependencies: parsed via generated gperf map.
- Integration role: admin-facing policy surface, with drop-in support.
- Risks: uncommented large limits can increase disk/memory pressure; `EnterNamespace` changes backtrace source-root behavior.
- Study notes: comments emphasize using drop-ins and `systemd-analyze cat-config` to inspect merged config.

## `coredumpctl.c`
- Purpose: CLI for querying/listing/exporting/debugging coredumps from journal + external files.
- Important symbols/configuration: verbs (`list`, `info`, `dump`, `debug`, `gdb`), field retrieval helpers, JSON output path, debugger launch flow.
- Dependencies: sd-journal, sd-bus, JSON/table/pager utilities, compression/decompression, image/root mounting helpers.
- Integration role: operator tool consuming metadata produced by `systemd-coredump`.
- Risks: mixed storage handling (journal vs external compressed files) has many edge paths; debugger execution trusts resolved executable path and user-selected debugger args.
- Study notes: matches both `SD_MESSAGE_COREDUMP` and `SD_MESSAGE_BACKTRACE`; warns if active `systemd-coredump@.service` units may make output incomplete.

## `meson.build`
- Purpose: build wiring for coredump components.
- Important symbols/configuration: `ENABLE_COREDUMP` gate, `systemd-coredump` sources, gperf custom target, `coredumpctl` executable, manual vacuum test target.
- Dependencies: compression libs (`lz4`, `xz`, `zstd`), `libshared`, `gperf`.
- Integration role: defines compile/link/install behavior for this subdir.
- Risks: generated source dependency must stay correct; feature gate can fully exclude subdir.
- Study notes: installs `coredump.conf` sample when `install_sysconfdir_samples` is enabled.

## `test-coredump-vacuum.c`
- Purpose: minimal manual test invoking vacuum logic.
- Important symbols/configuration: calls `coredump_vacuum(-1, UINT64_MAX, 70 * 1024)`.
- Dependencies: `tests.h`, `coredump-vacuum.h`.
- Integration role: smoke-style test object linked against `systemd-coredump` objects.
- Risks: low coverage; environment-dependent behavior (real coredump directory state).
- Study notes: primarily validates non-crashing execution path with debug logging enabled.

