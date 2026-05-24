# Research: sources/gaming/wine/dlls/kernel32/tests/codepage.c

Source group: `group-018948-3301bcb135e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernel32/tests/change.c`

- Purpose: Validates `kernel32` file/directory change notification behavior across `FindFirstChangeNotification*`, `FindNext/CloseChangeNotification`, and `ReadDirectoryChangesW` (including overlapped and completion-routine paths).
- Important symbols/configuration: `NotificationThread`, `StartNotificationThread`, `FinishNotificationThread`; test entrypoints `test_FindFirstChangeNotification`, `test_ffcn`, `test_ffcnMultipleThreads`, `test_readdirectorychanges*`, `test_ffcn_directory_overlap`; uses many `FILE_NOTIFY_CHANGE_*` flags and asserts `FILE_ACTION_*` payloads.
- Dependencies: Win32 file APIs (`CreateFile*`, `MoveFile*`, `CreateDirectory*`, etc.), wait/sync APIs (`WaitForSingleObject`, `CreateEvent`, `OVERLAPPED`), Wine test macros (`ok`, `todo_wine`, `broken`), NT status constants from `ntstatus.h`.
- Integration role: Acts as a compatibility contract for Wine server + kernel32 notification plumbing, including edge cases (invalid params, handle lifecycle, multiple waiters, recursive overlap watchers, APC callback completion semantics).
- Risks: Timing-sensitive waits (100ms/1000ms/5000ms) can be flaky under load; several assertions explicitly allow OS-version divergence (`broken`, `todo_wine`); relies on temp-directory side effects and careful cleanup; one test depends on APC-queue state and must run first.
- Study notes: Pay attention to expected `OVERLAPPED.Internal/InternalHigh` values (`STATUS_PENDING`, `STATUS_SUCCESS`, `STATUS_NOTIFY_ENUM_DIR`) and to when subtree notifications are expected vs intentionally absent. The top TODO block documents still-uncovered scenarios (security changes, compound filters, subtree nuances, undocumented flags behavior).

## `sources/gaming/wine/dlls/kernel32/tests/codepage.c`

- Purpose: Exhaustive validation of `WideCharToMultiByte`/`MultiByteToWideChar` semantics for buffer sizing, invalid parameters, code-page behavior, UTF-7 encoding/decoding, ACP/thread ACP behavior, and DBCS error handling.
- Important symbols/configuration: Core tests `test_destination_buffer`, `test_other_invalid_parameters`, `test_string_conversion`, `test_utf7_encoding`, `test_utf7_decoding`, `test_threadcp`, `test_dbcs_to_widechar`; sentinel `0xdeadbeef` last-error checks; large `tests[]` tables encode expected outputs and lengths.
- Dependencies: NLS APIs from `winnls.h` (`IsValidCodePage`, `GetCPInfoExA`, `IsDBCSLeadByteEx`, locale/codepage APIs), locale/thread APIs (`SetThreadLocale`, `GetLocaleInfoA`), Wine macros (`ok`, `skip`, `broken`).
- Integration role: Defines precise Windows-compatible conversion behavior used broadly across user-mode text handling in Wine; especially important for edge/error compatibility and legacy app expectations.
- Risks: Heavy reliance on environment code-page availability (`skip` paths); expected behavior varies by Windows release (`CP_UTF8` parameter acceptance, `CP_THREAD_ACP` potentially UTF-8 on newer Windows); large UTF-7 character-space loops are comprehensive but expensive and sensitive to implementation details.
- Study notes: The UTF-7 sections are the densest compatibility spec here: they document direct-encodable sets, base64 block boundaries, partial-sequence truncation, stray `+` handling, and insufficient-buffer behavior without implicit nulling. Thread locale vs ACP vs thread ACP precedence is another key compatibility axis.

## `sources/gaming/wine/dlls/kernel32/tests/comm.c`

- Purpose: Tests serial communication APIs (`BuildCommDCB*`, port open/state/masks, modem status lines, timeouts, overlapped waits, flush/error behavior, and some `NtReadFile`/`NtWriteFile` semantics on COM handles).
- Important symbols/configuration: Large `test[]` matrix of control-string parsing expectations (`DCB` + `COMMTIMEOUTS` for both clean/dirty initial memory); loopback capability flags (`LOOPBACK_*`) gate hardware-dependent tests; timing constants `TIMEOUT`, `TIMEDELTA`, baud presets.
- Dependencies: Win32 comm APIs (`CreateFile("COMx")`, `Get/SetCommState`, `WaitCommEvent`, `SetCommMask`, `ClearCommError`, `EscapeCommFunction`, etc.), synchronization/overlapped I/O primitives, optional `ntdll` exports (`NtReadFile`, `NtWriteFile`), Wine test macros and interactive-mode guard (`winetest_interactive`).
- Integration role: Serves as behavioral regression suite for Wine serial backend and its overlap with server I/O/wait handling; also codifies parser compatibility for `BuildCommDCB*` (including old-style strings and legacy 9x/NT differences).
- Risks: High flake potential from real hardware/VM behavior, modem presence, and loopback wiring assumptions; several tests are conditionally skipped or tolerant of VM quirks (`broken`); strict timing windows can fail under scheduling jitter.
- Study notes: Start order matters (`test_ClearCommError` first). Many tests are intentionally dual-path (sync vs overlapped). For parser tests, compare results under initial memory filled with `0x00` and `0xff` to detect incomplete field initialization. Interactive `WaitCommEvent` is intentionally manual and should not be treated as stable CI signal.

