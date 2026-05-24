# Research: sources/gaming/wine/dlls/user32/tests/generated.c

Source group: `group-019556-fc4bc016495c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/user32/tests/generated.c`

**Purpose**
- Auto-generated ABI conformance test for `user32`-related Win32 types.
- Verifies struct size, field offset, field alignment, and pointer/typedef layout expectations against Windows-compatible packing rules.
- Generated from `tools/winapi/tests.dat`; marked “do not edit”.

**Important symbols/configuration**
- `WINE_NOWINSOCK`: narrows Windows header surface to avoid winsock-related conflicts.
- Compatibility typedefs: `DWORD_PTR`, `LONG_PTR`, `ULONG_PTR`.
- Alignment plumbing:
  - `_TYPE_ALIGNMENT` from compiler intrinsics (`__alignof` / `__alignof__`).
  - `TYPE_ALIGNMENT` fallback wiring and MSVC warning suppression.
- Core assertion macros:
  - `TEST_TYPE_SIZE`, `TEST_TYPE_ALIGN`, `TEST_FIELD_SIZE`, `TEST_FIELD_ALIGN`, `TEST_FIELD_OFFSET`.
  - `TEST_TARGET_SIZE` / `TEST_TARGET_ALIGN` for pointer target checks.
- Architecture split:
  - `#ifdef _WIN64` and `#else` maintain distinct expected layouts for 64-bit vs 32-bit ABI.
- Entry point:
  - `START_TEST(generated)` -> `test_pack()` -> calls hundreds of `test_pack_*()` routines.

**Dependencies**
- `windows.h` for all Win32 type declarations.
- `wine/test.h` for Wine test harness and `C_ASSERT`.
- Compiler-specific alignment intrinsics; some alignment checks compile out if unavailable.

**Integration role**
- Part of Wine’s `user32` test suite; acts as a generated ABI guardrail.
- Detects header/packing regressions that would break binary compatibility with Windows APIs (especially pointer-heavy, callback, and A/W variant structs).
- Complements behavioral tests by focusing strictly on memory layout correctness.

**Risks / limitations**
- Generated file: manual edits are overwritten; fixes must be made in generator input (`tests.dat`) or generation tooling.
- If `_TYPE_ALIGNMENT` is unavailable, alignment assertions become no-ops, reducing coverage.
- Very broad but shallow: validates layout only, not runtime behavior/semantics.
- Highly compiler/ABI sensitive; false failures can appear if toolchain packing behavior differs from expected Windows ABI assumptions.

**Study notes**
- Useful pattern map:
  - Plain structs (`MSG`, `WINDOWPOS`, `CREATESTRUCT*`, etc.) validate full field layout.
  - Function-pointer typedef tests (`WNDPROC`, `HOOKPROC`, etc.) validate pointer-size ABI.
  - `LP*`/`P*` tests validate both pointer size and pointee layout via `TEST_TARGET_*`.
- Watch special packing cases (`DLGTEMPLATE`, `DLGITEMTEMPLATE`, `MENUITEMTEMPLATE*`) with `pack 2`.
- `A` vs `W` variants clearly show character-width impact (e.g., `ICONMETRICSA` vs `ICONMETRICSW`).
- `INPUT` only checks leading discriminator field layout (`type`), not full union internals in this generated set.

