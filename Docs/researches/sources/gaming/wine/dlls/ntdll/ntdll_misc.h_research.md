# Research: sources/gaming/wine/dlls/ntdll/ntdll_misc.h

Source group: `group-019240-7a4799280f98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ntdll/misc.c`
- **Purpose:** Misc NTDLL helpers plus CRT-like algorithms (`qsort`, `bsearch`, `_lfind`) and placeholder telemetry/tracing APIs (WinSQM/ETW).
- **Important symbols/config:** `debugstr_us`; `qsort_s` + `qsort` via `compare_wrapper`; custom `quick_sort`/`small_sort`; `bsearch_s`/`bsearch`; many `WinSqm*`/`Etw*` exports return stub values.
- **Dependencies:** `wine/debug.h`, `ntdll_misc.h`, ETW/WMI headers (`wmistr.h`, `evntrace.h`, `evntprov.h`), NT status/error constants.
- **Integration role:** Supplies exported utility APIs listed in `ntdll.spec`; provides enough ETW/SQM surface for app compatibility even when behavior is mostly non-functional.
- **Risks:** ETW/SQM stubs often return success/false without real behavior (can mask missing instrumentation); some APIs don’t defensively validate all output pointers (caller misuse can fault); sort/search behavior must stay ABI-compatible with Windows CRT expectations.
- **Study notes:** Good place to audit “compatibility stubs vs real implementation” debt; cross-check each exported ETW function with `ntdll.spec` and app expectations.

### `sources/gaming/wine/dlls/ntdll/ntdll.spec`
- **Purpose:** Master export/ABI contract for `ntdll` (calling convention, syscall bindings, aliases, stubs, arch gating).
- **Important symbols/config:** `@ stdcall/@ cdecl/@ varargs`; flags like `-syscall=`, `-private`, `-arch=`, `-norelay`, `-ret64`; `Zw*` aliases mapped to `Nt*`; explicit stubs.
- **Dependencies:** Consumed by Wine build tooling (`make_specfiles`) to generate glue (including syscall tables/stubs).
- **Integration role:** Central compatibility surface; drives what Windows binaries can import and how calls are marshaled.
- **Risks:** Any signature drift breaks ABI; `Nt`/`Zw` mismatch is high-risk; wrong syscall IDs or arch annotations can cause subtle runtime failures.
- **Study notes:** Treat as source-of-truth for export coverage; verify implementation parity file-by-file against this spec.

### `sources/gaming/wine/dlls/ntdll/ntdll_misc.h`
- **Purpose:** Internal shared header for NTDLL implementation (constants, prototypes, arch helpers, tracing macros).
- **Important symbols/config:** `MAX_NT_PATH_LENGTH`, `NTDLL_TLS_ERRNO`, `current_machine`, `page_size`, `is_valid_frame`, `NtCurrentTeb64`, `TRACE_CONTEXT` per-arch, arm64ec hook declarations.
- **Dependencies:** Core Windows/Wine headers (`winternl.h`, `rtlsupportapi.h`, `unixlib.h`, `wine/asm.h`).
- **Integration role:** Connects many compilation units to common low-level runtime contracts (exceptions, loader init, module hooks, thread init).
- **Risks:** Arch-specific assumptions are concentrated here; incorrect inline helpers/macros can corrupt cross-arch behavior globally.
- **Study notes:** Start here when tracing NTDLL internals; it reveals subsystem boundaries (exceptions, loader, WOW64/arm64ec, debug).

### `sources/gaming/wine/dlls/ntdll/ntsyscalls.h`
- **Purpose:** Auto-generated syscall dispatch metadata (ID + argument byte size), split for 32-bit and 64-bit builds.
- **Important symbols/config:** `ALL_SYSCALLS32`, `ALL_SYSCALLS`, `ALL_SYSCALL_STUBS`, special wrapper macros (`SYSCALL_ENTRY_NtQueryInformationProcess`, etc.).
- **Dependencies:** Generated from spec tooling, used by syscall dispatcher/stub generation paths.
- **Integration role:** Binds exported `Nt*` routines to syscall numbers/ABI frame sizes.
- **Risks:** Generation drift from `ntdll.spec` breaks kernel-call compatibility; arg-size mismatches are catastrophic on boundary calls.
- **Study notes:** Do not hand-edit; validate by regenerating when spec changes.

### `sources/gaming/wine/dlls/ntdll/path.c`
- **Purpose:** DOS/NT path parsing, normalization, conversion, search, and current-directory management.
- **Important symbols/config:** `RtlDetermineDosPathNameType_U`, `RtlIsDosDeviceName_U`, `RtlDosPathNameToNtPathName_U_WithStatus`, `RtlGetFullPathName_UEx`, `collapse_path`, `RtlSetCurrentDirectory_U`.
- **Dependencies:** Nt file/object syscalls (`NtOpenFile`, `NtQueryObject`, `NtQueryAttributesFile`, `NtQueryVolumeInformationFile`), PEB lock/current directory state, heap APIs.
- **Integration role:** Core path canonicalization used by file existence checks and many higher-level NT/RTL filesystem flows.
- **Risks:** Multiple `FIXME` paths (`cd`, `relative`) mean partial Windows parity; complex normalization rules (spaces/dots/UNC/device) can diverge subtly; mixed DOS/Unix path bridge is fragile.
- **Study notes:** Most compatibility bugs here are edge-case path semantics; test matrix should include UNC, device names (`CON`, `LPT1`), trailing dots/spaces, and `\\?\` forms.

### `sources/gaming/wine/dlls/ntdll/printf.c`
- **Purpose:** Exported ntdll printf-family wrappers for narrow/wide and secure variants.
- **Important symbols/config:** `_vsnprintf`, `_vsnwprintf`, `_snprintf_s`, `_snwprintf_s`, `NTDLL_sprintf`, `NTDLL_swprintf`; shared `size_max` behavior.
- **Dependencies:** Formatting core in `printf.h` (`pf_vsnprintf_a/w`), varargs handling.
- **Integration role:** ABI surface for CRT-style formatting functions imported from `ntdll`.
- **Risks:** Return-value and truncation/null-termination semantics must match Windows expectations exactly; secure variants intentionally differ from classic ones.
- **Study notes:** Any behavior bug is likely in `printf.h` parser/output engine, not these wrappers.

### `sources/gaming/wine/dlls/ntdll/printf.h`
- **Purpose:** Core formatter implementation, macro-templated for ANSI and wide builds by dual inclusion.
- **Important symbols/config:** `pf_output_*`, `pf_flags`, flag parser, width/precision handling, integer conversion (`pf_integer_conv`), string-format routing, `%n`, `%p`, length modifiers (`h/l/ll/I/z/t/j/w`).
- **Dependencies:** Unicode conversion helpers (`RtlUnicodeToMultiByteN`, `RtlMultiByteToUnicodeN`), heap allocation for large numeric field buffers.
- **Integration role:** Shared engine behind all ntdll printf exports.
- **Risks:** Format parser complexity and nontrivial compatibility corners (precision, alternate/pad interactions, inverted `S/C` semantics, unsupported positional params); `%n` write behavior may be security-sensitive for consumers.
- **Study notes:** Good target for differential tests against Windows for obscure format/length-flag combinations.

### `sources/gaming/wine/dlls/ntdll/process.c`
- **Purpose:** Process/debug/WOW64 helper layer above NT syscalls, including user-process creation and debugger event translation.
- **Important symbols/config:** `RtlGetCurrentPeb`, `RtlCreateUserProcess`, `DbgUi*` family, WOW64 helpers (`RtlWow64GetProcessMachines`, context APIs), cross-process work-list CAS utilities.
- **Dependencies:** Many `Nt*` info/control syscalls, TEB/PEB internals, exception macros, architecture-specific blocks under `_WIN64`.
- **Integration role:** Bridges raw kernel-style interfaces to Win32 debugger/process semantics and WOW64 runtime plumbing.
- **Risks:** Architecture hacks/hardcoded fallbacks (e.g., WOW64 remote break-in address) are brittle; lock-free list operations assume strict shared-memory layout validity.
- **Study notes:** Separate review by concern: process creation attributes, debugger state translation correctness, WOW64 cross-arch behavior.

### `sources/gaming/wine/dlls/ntdll/reg.c`
- **Purpose:** RTL registry utility layer (`Rtl*Registry*`, `RtlpNt*`) wrapping NT key/value APIs and query-table driven retrieval.
- **Important symbols/config:** `RtlQueryRegistryValues`, `RTL_ReportRegistryValue`, path base mapping in `RTL_KeyHandleCreateObject`, `RtlOpenCurrentUser`, create/delete/write/check helpers.
- **Dependencies:** `NtCreateKey/NtOpenKey/NtQueryValueKey/NtSetValueKey/NtDeleteValueKey`, SID/token query + SID-to-string conversion, heap management.
- **Integration role:** High-level registry query/write interface used by components expecting classic RTL behavior and default handling.
- **Risks:** Complex flag-dependent behavior (`DIRECT`, `NOEXPAND`, `REQUIRED`, `DELETE`, `SUBKEY/TOPKEY`) can easily diverge; broad `KEY_ALL_ACCESS` usage may differ from least-privilege expectations.
- **Study notes:** Verify multi-string and environment expansion paths carefully; table-driven query flow is powerful but hard to reason about without targeted tests.

