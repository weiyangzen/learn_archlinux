# Research: sources/gaming/wine/dlls/kernel32/tests/format_msg.c

Source group: `group-018951-376c078965a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernel32/tests/format_msg.c`

- **Purpose**: Comprehensive behavioral test suite for `FormatMessageA/W` in Wine `kernel32`, focused on Windows-compatible formatting semantics, error codes, buffer handling, and corner cases.
- **Important symbols/configuration**:
  - `doit()` / `doitW()`: varargs helpers around `FormatMessageA/W` to simplify insert-argument test cases.
  - Test groups: `test_message_from_string(_wide)`, `test_message_ignore_inserts(_wide)`, `test_message_wrap`, `test_message_insufficient_buffer(_wide)`, `test_message_null_buffer(_wide)`, `test_message_allocate_buffer(_wide)`, `test_message_from_hmodule`, `test_message_invalid_flags(_wide)`, `test_message_from_64bit_number`, `test_message_system_errors`.
  - Heavy use of flags: `FORMAT_MESSAGE_FROM_STRING`, `FORMAT_MESSAGE_IGNORE_INSERTS`, `FORMAT_MESSAGE_ARGUMENT_ARRAY`, `FORMAT_MESSAGE_ALLOCATE_BUFFER`, `FORMAT_MESSAGE_FROM_SYSTEM`, `FORMAT_MESSAGE_FROM_HMODULE`, `FORMAT_MESSAGE_MAX_WIDTH_MASK`.
  - Compatibility markers: `broken(...)`, `win_skip(...)`, and guarded crash cases (`if (0)`).
- **Dependencies**:
  - Wine test framework (`wine/test.h`) for `ok`, `broken`, `win_skip`.
  - Win32 APIs/constants from `windef.h`, `winbase.h`, `winnls.h`.
  - Runtime APIs: `FormatMessageA/W`, `SetLastError`, `GetLastError`, `HeapAlloc/Free`, `LocalFree`, `GetModuleHandleA`, charset conversion helpers.
- **Integration role**:
  - Acts as an API-contract guardrail for Wine’s `FormatMessage` implementation, especially around cross-version quirks and A/W parity.
  - Captures non-obvious Windows behavior relied on by higher-level code (e.g., `%` escapes, `%0`, width/precision parsing, 64-bit formatting, module/system message lookup).
- **Risks / fragility**:
  - Behavior differs across Windows versions/locales; many assertions allow multiple error outcomes, which can hide regressions if too permissive.
  - Some tests intentionally skip crash-inducing paths; crash behavior remains undocumented by executable checks.
  - Buffer-length boundary tests around 32K limits are sensitive to implementation details and platform differences.
- **Study notes**:
  - Read this as a de facto spec for `FormatMessage` semantics, not just a unit test file.
  - Pay attention to differences between ANSI and Unicode paths under invalid inputs and null buffers.
  - `%n/%r/%t`, line wrapping width, and argument-array indexing rules are key “gotcha” areas.

---

## `sources/gaming/wine/dlls/kernel32/tests/generated.c`

- **Purpose**: Auto-generated ABI packing/alignment verification for many Win32 kernel32-related structs, pointer typedefs, and callback typedefs across 32-bit and 64-bit builds.
- **Important symbols/configuration**:
  - Generated source banner indicates origin: `tools/winapi/tests.dat`.
  - Core assertion macros: `TEST_TYPE_SIZE`, `TEST_TYPE_ALIGN`, `TEST_FIELD_SIZE`, `TEST_FIELD_ALIGN`, `TEST_FIELD_OFFSET`, `TEST_TARGET_SIZE`, `TEST_TARGET_ALIGN`.
  - Compile-time alignment compatibility via `TYPE_ALIGNMENT` / `_TYPE_ALIGNMENT` fallbacks.
  - Architecture split under `#ifdef _WIN64` with separate expected sizes/offsets for pointer-width-sensitive layouts.
  - `test_pack()` is the central runner calling all `test_pack_*` checks; `START_TEST(generated)` invokes it.
- **Dependencies**:
  - `windows.h` for all type definitions.
  - `wine/test.h` and `C_ASSERT`-based compile-time validation style.
  - Generator pipeline dependency on `tools/winapi/tests.dat` (manual edits discouraged).
- **Integration role**:
  - Prevents ABI drift in Wine headers/runtime-facing structures that would break binary compatibility with Windows applications.
  - Especially important for debugger/event structs, startup/process structs, activation context structs, file info structs, and timezone structs.
- **Risks / fragility**:
  - Being generated means local manual fixes may be overwritten; source-of-truth changes must happen in generator inputs.
  - Empty tests for some opaque/implementation-defined types (`CRITICAL_SECTION_DEBUG`, `SYSTEM_INFO`) leave intentional coverage gaps.
  - Compiler-specific alignment macro behavior can differ on unusual toolchains, potentially causing false positives/negatives.
- **Study notes**:
  - Treat this file as ABI checksum data, not hand-authored logic.
  - For debugging failures, first identify architecture branch (`_WIN64` vs 32-bit), then inspect failing size/offset macro and corresponding header definition.
  - If updating WinAPI declarations, regenerate this file rather than patching constants directly.

