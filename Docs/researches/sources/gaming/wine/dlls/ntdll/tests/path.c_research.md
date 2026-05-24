# Research: sources/gaming/wine/dlls/ntdll/tests/path.c

Source group: `group-019249-adacca5179ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntdll/tests/om.c`

- **Purpose:** Large conformance suite for NT object manager behavior in `ntdll` (creation/open/query/lifetime/security semantics across many object types).
- **Important symbols/configuration:**  
  - Dynamic imports via function pointers (`pNtCreate*`, `pNtOpen*`, `pNtQueryObject`, `pNtGetNextProcess`, `pNtCompareObjects`, etc.) loaded in `START_TEST(om)`.  
  - Helper assertions: `check_unicode_string`, `test_object_type`, `test_object_name`, `test_file_info`, `test_no_file_info`.  
  - Cross-type metadata collector: `all_types[256]` + `add_object_type()` + `test_object_types()` verifies `GENERIC_MAPPING` and `ValidAccessMask`.  
  - Many explicit expected `NTSTATUS` branches with `broken(...)` / `todo_wine` for Windows-version divergence.
- **Dependencies:** `winternl.h`, `ddk/wdm.h`, Win32 object APIs (`CreateEvent`, `CreateFile`, window station/desktop APIs), registry APIs, `wine/test.h` harness macros, runtime `ntdll` exports.
- **Integration role:** Guards Wine’s low-level NT namespace/object semantics (name parsing, collision/type mismatch, root directory usage, symbolic links, object info querying, permanence, zero-access handling, process/thread enumeration).
- **Risks / fragile areas:**  
  - Highly OS-version-sensitive expectations (Vista/Win7/Win10/Win11, WoW64 differences).  
  - Privilege-dependent flows (`SE_CREATE_PERMANENT_PRIVILEGE`) can reduce coverage.  
  - Session/desktop/path assumptions (`BaseNamedObjects`, `\??`, `GlobalRoot`) may differ in constrained environments.  
  - Tests intentionally probe invalid pointers/alignment; easy source of false failures if ABI/emulation differs.
- **Study notes:**  
  - Use `test_all_kernel_objects()` and `test_name_limits()` as the core matrix for parameter validation patterns.  
  - `test_query_object()` + `test_object_types()` encode many canonical object-type names and access-map invariants.  
  - `test_object_permanence()` is the key reference for `OBJ_PERMANENT`/`NtMakeTemporaryObject` semantics.

## `sources/gaming/wine/dlls/ntdll/tests/path.c`

- **Purpose:** Conformance tests for `ntdll` path parsing/normalization and DOS↔NT path translation routines.
- **Important symbols/configuration:**  
  - Dynamic imports: `pRtlDetermineDosPathNameType_U`, `pRtlIsDosDeviceName_U`, `pRtlGetFullPathName_U`, `pRtlDosPathNameToNtPathName_U`, `_WithStatus`, `pNtOpenFile`.  
  - Table-driven test sets for path categories, DOS device names, DOS 8.3 legality, full-path normalization, DOS-to-NT conversion, and raw NT name opening.  
  - Explicit alternate/broken expectations for OS-specific behavior (`alt_*`, `broken`, `may_fail`).
- **Dependencies:** `winternl.h`, `ddk/ntddk.h`, string conversion helpers (`RtlMultiByteToUnicodeN`, `RtlUnicodeToMultiByteN`), file open via `NtOpenFile`, `wine/test.h`.
- **Integration role:** Validates Wine path logic against Windows quirks: separators, dot/dotdot handling, UNC/device/global prefixes, reserved names (`NUL`, `CONIN$`, `CONOUT$`), wildcard/invalid-character behavior.
- **Risks / fragile areas:**  
  - Test flow mutates current directory to `C:\windows`; environment assumptions can affect outcomes.  
  - Reserved-device behavior varies by Windows release (notably Win7/Win11 deltas).  
  - Some checks depend on exact canonicalization strings and file-part offsets, so small parser changes can cause broad regressions.
- **Study notes:**  
  - `test_RtlDosPathNameToNtPathName_U()` is the most comprehensive normalization oracle.  
  - `test_nt_names()` is valuable for understanding strict NT object-path syntax when calling `NtOpenFile` directly (with/without `RootDirectory`).

