# Research: sources/virtualization-containers/qemu/dump/win_dump-stubs.c

Source group: `group-036189-3f88fa3d042f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/dump/Kconfig`
- **Purpose:** Enables Windows guest dump support toggle (`WINDUMP`) in QEMU build config.
- **Important symbols/config:** `config WINDUMP`, `default y if X86_64`, `depends on X86_64`.
- **Dependencies:** Hard-gated to `X86_64`; non-x86_64 targets cannot enable it.
- **Integration role:** Drives whether real Windows dump implementation (`win_dump-x86.c`) or stubs are compiled.
- **Risks:** Feature visibility is architecture-limited; users may assume Windows dump exists on other targets.
- **Study notes:** Track where `CONFIG_WINDUMP` is consumed (`meson.build`, runtime format capability reporting).

## `sources/virtualization-containers/qemu/dump/dump-hmp-cmds.c`
- **Purpose:** HMP command handlers for guest memory dump operations and dump status reporting.
- **Important symbols/config:** `hmp_dump_guest_memory`, `hmp_info_dump`, `DumpGuestMemoryFormat`, option conflict check (`-z|-l|-s|-w`).
- **Dependencies:** Monitor/HMP (`Monitor`, `QDict`), QMP backend APIs (`qmp_dump_guest_memory`, `qmp_query_dump`), QAPI dump enums/status.
- **Integration role:** CLI-like front-end translating human monitor flags into QMP dump invocation.
- **Risks:** Option semantics rely on mutual exclusion logic; invalid combinations are rejected early but behavior depends on QDict key presence and defaults.
- **Study notes:** Compare flag mapping with QMP constraints in `dump.c` (`paging/filter` vs kdump formats, `detach` behavior).

## `sources/virtualization-containers/qemu/dump/dump.c`
- **Purpose:** Core dump subsystem implementing ELF vmcore dumps, kdump-compressed formats (zlib/lzo/snappy), optional Windows dump dispatch, filtering, async execution, and QMP surface.
- **Important symbols/config:**
- `DumpState` lifecycle: `dump_state_prepare` → `dump_init` → `dump_process`/`dump_thread` → `dump_cleanup`.
- Entry points: `qmp_dump_guest_memory`, `qmp_query_dump`, `qmp_query_dump_guest_memory_capability`.
- Format paths: `create_vmcore` (ELF), `create_kdump_vmcore` (kdump*), `create_win_dump` (WIN_DMP).
- ELF layout builders: `write_elf_header`, `write_elf_phdr_*`, `write_elf_notes`, section header/string table generation.
- Kdump path: `create_header32/64`, `write_dump_bitmap`, `write_dump_pages`, compression fallback to raw per-page.
- Concurrency/state: global `dump_state_global`, `qatomic_*`, memory barriers, detached thread support.
- **Dependencies:** CPU/memory mapping APIs, runstate/vCPU sync, migration blocker APIs, QAPI events (`dump_completed`), optional libs `zlib` always and `lzo`/`snappy` under compile flags, `win_dump.h`.
- **Integration role:** Central orchestrator between monitor/QMP requests, VM stop/resume, memory walking, on-disk format writers, and event/reporting.
- **Risks:**
- Global singleton state limits concurrent dumps and increases coupling with async lifecycle.
- Heavy manual offset/math across ELF/kdump structures; regression risk if header/section counts change.
- Error paths must preserve cleanup + migration blocker removal; subtle leaks/blocked migration are possible if modified incorrectly.
- Windows dump path mutates guest-visible CPU context/CR3 temporarily; restore-path correctness is critical.
- Compression path has multiple feature-gated branches and runtime fallback behavior that can affect output size/perf.
- **Study notes:**
- Follow control flow from `qmp_dump_guest_memory` validation to format-specific writer for behavior understanding.
- Validate how `paging`, `begin/length` filter, and format constraints interact.
- Check architecture hooks (`arch_sections_*`, `arch_cleanup_fn`) for target-specific extensions not shown here.

## `sources/virtualization-containers/qemu/dump/meson.build`
- **Purpose:** Build wiring for dump subsystem sources and feature-conditional Windows dump objects.
- **Important symbols/config:** `system_ss.add([... , snappy, lzo])`, `specific_ss.add(when: 'CONFIG_WINDUMP', if_true: files('win_dump-x86.c'))`, stub fallback on `if_false`.
- **Dependencies:** Meson feature vars for `snappy` and `lzo`; `CONFIG_WINDUMP` from Kconfig/configure pipeline.
- **Integration role:** Ensures exactly one Windows dump implementation is linked (real vs stub), while always building shared dump core.
- **Risks:** Misconfigured feature flags can silently alter runtime capability list and accepted formats.
- **Study notes:** Confirm `snappy`/`lzo` objects and preprocessor flags stay aligned with runtime capability reporting in `dump.c`.

## `sources/virtualization-containers/qemu/dump/win_dump-stubs.c`
- **Purpose:** Non-WINDUMP fallback implementation.
- **Important symbols/config:** `win_dump_available` returns `false` with explicit error; `create_win_dump` hard-aborts via `g_assert_not_reached()`.
- **Dependencies:** `win_dump.h`, QAPI `Error`.
- **Integration role:** Provides link-time completeness when Windows dump support is not built; runtime checks in `dump.c` should prevent calling `create_win_dump`.
- **Risks:** If guard logic regresses, `create_win_dump` call becomes fatal.
- **Study notes:** Keep this file behavior minimal and strict so unsupported-path failures are immediate and clear.

## `sources/virtualization-containers/qemu/dump/win_dump-x86.c`
- **Purpose:** x86/x86_64 Windows crash dump writer using guest-provided vmcoreinfo note + runtime kernel structure patching.
- **Important symbols/config:**
- Availability: `win_dump_available` always true in this build.
- Validation/patch pipeline: `check_header`, `check_kdbg`, `patch_header`, `patch_mm_pfn_database`, `patch_bugcheck_data`.
- CPU context handling: `patch_and_save_context`, `restore_context`.
- Dump data emission: `write_runs`/`write_run` over Windows physical-memory runs.
- Entry point: `create_win_dump`.
- **Dependencies:** x86 CPU internals (`CPUX86State`, registers, CR3), low-level guest memory debug reads/writes, Windows dump structs/constants (`win_dump_defs.h`, KDBG offsets), global `first_cpu`.
- **Integration role:** Specialized backend used by `dump.c` when format is `WIN_DMP`; computes/patches header correctness and serializes RAM runs.
- **Risks:**
- Temporarily switches CR3 and overwrites guest context frames; failure before restore could corrupt guest state perception.
- Strong reliance on Windows kernel structure offsets and KDBG integrity; guest-version variance can break dump quality.
- Partial failures are often warnings (patch helpers) vs hard failures (core reads/writes), producing potentially usable but degraded dumps.
- **Study notes:** Review exact restore guarantees (`out_restore/out_cr3` paths) and which patch failures are tolerated vs fatal.

## `sources/virtualization-containers/qemu/dump/win_dump.h`
- **Purpose:** Interface contract for Windows dump backend.
- **Important symbols/config:** `win_dump_available(Error **errp)`, `create_win_dump(DumpState *s, Error **errp)`.
- **Dependencies:** `system/dump.h` for `DumpState`.
- **Integration role:** Decouples generic dump engine (`dump.c`) from platform-specific implementation/stubs.
- **Risks:** Very thin API; correctness depends on caller-side sequencing and availability checks.
- **Study notes:** Useful pivot for tracing all Windows dump call sites and build-time substitution behavior.

