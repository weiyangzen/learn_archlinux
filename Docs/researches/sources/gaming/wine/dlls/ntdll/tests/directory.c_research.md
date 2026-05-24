# Research: sources/gaming/wine/dlls/ntdll/tests/directory.c

Source group: `group-019246-de5b72c6226b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/ntdll/tests/Makefile.in`
- **Purpose:** Build manifest for the `ntdll` Wine test DLL (`ntdll.dll`) and its per-API test sources.
- **Important symbols/configuration:**  
  - `TESTDLL = ntdll.dll` defines target test module.  
  - `IMPORTS = user32 advapi32` links additional Win32 deps needed by some tests.  
  - `SOURCES` enumerates all test translation units and `testdll.spec`.
- **Dependencies:** Wine test build system + listed imports + `ntdll` runtime exports under test.
- **Integration role:** Central registration point deciding which test files are compiled/run for `dlls/ntdll/tests`.
- **Risks:** Missing/extra source entries silently skew coverage; wrong import list can cause runtime loader failures.
- **Study notes:** Use this file first to map full ntdll test surface and locate neighboring files for cross-reference.

---

### FILE: `sources/gaming/wine/dlls/ntdll/tests/alpc.c`
- **Purpose:** Validates ALPC message attribute helper APIs (`AlpcGetHeaderSize`, `AlpcGetMessageAttribute`, `AlpcInitializeMessageAttribute`) in `ntdll`.
- **Important symbols/configuration:**  
  - Dynamic binding via `GetProcAddress` (`init_functions`) to allow skip on unsupported systems.  
  - `test_AlpcGetHeaderSize()` checks bitmask-to-size mapping and additive behavior for multiple attributes.  
  - `test_AlpcGetMessageAttribute()` checks pointer layout logic, invalid flag handling, and multi-flag rejection.  
  - `test_AlpcInitializeMessageAttribute()` checks status codes, required-size reporting, initialization side effects, and buffer overwrite guards.
- **Dependencies:** `winternl.h` ALPC structs/constants, `ntstatus.h`, Wine test macros (`ok`, `win_skip`, `winetest_push_context`).
- **Integration role:** Constrains Wine’s ALPC attribute metadata layout/validation to Windows behavior; protects ABI-sensitive message header logic.
- **Risks:**  
  - Strong assumptions on attribute ordering/offset math.  
  - Behavior for invalid or mixed flags can vary by Windows version; tests may need version guards if upstream diverges.
- **Study notes:** Focus on `pAlpcGetHeaderSize(attr_mask_without_lower_bits)` expression; it encodes expected attribute packing order.

---

### FILE: `sources/gaming/wine/dlls/ntdll/tests/atom.c`
- **Purpose:** Comprehensive tests for RTL atom-table APIs and global atom syscalls.
- **Important symbols/configuration:**  
  - Core suites: `test_NtAtom`, `test_NtIntAtom`, `test_NtRefPinAtom`, `test_Global`.  
  - Threaded probe `RtlAtomTestThread` validates cross-thread table visibility and pin/query behavior.  
  - Large `integral_atom_tests[]` matrix covers parsing/validation of string and integer atom forms (`"#123"`, edge ranges, malformed inputs).
- **Dependencies:** `winternl.h` RTL atom funcs, `NtAddAtom/NtDeleteAtom/NtQueryInformationAtom`, Win32 threading and string helpers.
- **Integration role:** Defines expected semantics for case-insensitive lookup, emptying tables with/without pinned atoms, pin/refcount behavior, and integer atom range handling.
- **Risks:**  
  - Contains historical compatibility branches (`broken`, `todo_wine`), indicating platform variance.  
  - Very broad integer loops (`1..0xbfff`) are heavy and can hide intermittent failures if run conditions are constrained.
- **Study notes:** Key behavior invariant: pin count is effectively boolean-like in many paths (repeated pinning doesn’t increase visible count).

---

### FILE: `sources/gaming/wine/dlls/ntdll/tests/change.c`
- **Purpose:** Tests `NtNotifyChangeDirectoryFile` and `NtCancelIoFile` for directory change notifications, sync/async completion, and cancellation.
- **Important symbols/configuration:**  
  - Dynamic function pointers `pNtNotifyChangeDirectoryFile`, `pNtCancelIoFile`.  
  - `test_ntncdf()` validates parameter errors, event signaling, and `FILE_NOTIFY_INFORMATION` payload on create/remove events.  
  - `test_ntncdf_async()` validates pending I/O behavior, handle/event completion paths, enum-dir status when no output buffer, multiple outstanding requests, and cancel semantics.
- **Dependencies:** Temp directory/file APIs, overlapped directory handles (`FILE_FLAG_BACKUP_SEMANTICS | FILE_FLAG_OVERLAPPED`), NTSTATUS values.
- **Integration role:** Guards Wine’s asynchronous directory notification behavior and I/O cancellation correctness.
- **Risks:** Timing-sensitive waits (`100ms`) may be flaky on loaded systems; relies on deterministic temp-dir event ordering.
- **Study notes:** Distinguish expected completion object: event vs directory handle depends on request shape; cancellation path checks both per-request and cancel call `iosb`.

---

### FILE: `sources/gaming/wine/dlls/ntdll/tests/directory.c`
- **Purpose:** Large conformance suite for `NtQueryDirectoryFile` and related directory/file-information behavior, including masks, sorting, classes, redirection, and reparse/EA metadata.
- **Important symbols/configuration:**  
  - Dynamic binding of many ntdll exports (`NtOpenFile`, `NtQueryDirectoryFile`, `RtlDosPathNameToNtPathName_U`, `RtlWow64EnableFsRedirectionEx`, etc.).  
  - Test dataset `testfiles[]` with varied names/attributes (dot entries, accented names, tricky dot patterns).  
  - Major suites:  
    - `test_flags_NtQueryDirectoryFile()` and `mask_tests[]` wildcard matrix (`*`, `?`, `<`, `>`, quotes, dot edge cases).  
    - `test_directory_sort()` checks ordering (`.`, `..`, then case-insensitive lexical).  
    - `test_NtQueryDirectoryFile_classes()` probes status/size behavior across `FILE_INFORMATION_CLASS` values.  
    - `test_NtQueryDirectoryFile_change_mask()` models Windows 8+ mask reset/cache semantics per handle.  
    - `test_redirection()` validates WOW64 filesystem redirection toggles and path-shape sensitivity.  
    - `test_info_classes()` validates richer info classes (ID, EA size, reparse tags, timestamps, offsets).
- **Dependencies:** NT native file APIs, Unicode conversion helpers, WOW64 internals/TEB access, reparse control (`NtFsControlFile`), EA APIs.
- **Integration role:** One of the strongest behavioral specifications for Wine directory enumeration and metadata reporting; covers correctness plus many compatibility corner cases.
- **Risks:**  
  - Extremely platform-sensitive (Windows-version differences, filesystem differences, WOW64-only branches).  
  - Uses many `broken()/todo_wine` expectations; regressions can be subtle and class-specific.  
  - Heavy setup/teardown and wildcard matrix make failures costly to triage.
- **Study notes:** Start with `test_flags_NtQueryDirectoryFile` and `test_NtQueryDirectoryFile_change_mask`; they explain scan state/mask caching model that many later checks assume.

---

### FILE: `sources/gaming/wine/dlls/ntdll/tests/env.c`
- **Purpose:** Tests environment-variable querying/expansion, process parameter block layout, and environment switching/mutation APIs.
- **Important symbols/configuration:**  
  - Dynamic pointers: `RtlQueryEnvironmentVariable_U`, `RtlExpandEnvironmentStrings(_U)`, `RtlCreateProcessParameters`, etc.  
  - `small_env` custom environment block drives deterministic lookup/expansion edge cases.  
  - Main suites: `testQuery`, `testExpand`, `test_RtlExpandEnvironmentStrings`, `test_process_params`, `test_RtlSetCurrentEnvironment`, `test_RtlSetEnvironmentVariable`.
  - Helper invariants: `get_env_length`, `check_string_`, and alignment checks validate in-memory `RTL_USER_PROCESS_PARAMETERS` structure layout.
- **Dependencies:** PEB/TEB access via `NtCurrentTeb()`, heap APIs, Win32 environment APIs for cross-checking.
- **Integration role:** Ensures Wine’s low-level RTL environment semantics match Windows, including case-insensitive lookup, truncation/size reporting, and process environment pointer/size coherence.
- **Risks:**  
  - Structure-layout tests are ABI-fragile and version-sensitive (has `broken()` allowances).  
  - Buffer length semantics differ between ANSI-like and `_U` variants; easy place for off-by-one regressions.
- **Study notes:** Pay attention to returned length contracts (`STATUS_BUFFER_TOO_SMALL`) and the distinction between logical env length and heap block size during `RtlSetCurrentEnvironment` flows.

