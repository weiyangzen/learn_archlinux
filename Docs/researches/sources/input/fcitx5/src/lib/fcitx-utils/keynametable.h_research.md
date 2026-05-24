# Research: sources/input/fcitx5/src/lib/fcitx-utils/keynametable.h

Source group: `group-022572-f8a53cd94f9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/lib/fcitx-utils/keynametable.h`

**Purpose**
- Provides static lookup tables for key symbol name/value conversion in `fcitx-utils`.
- Encodes a large, generated mapping between textual key names (e.g. `"Shift_L"`, `"Arabic_*"`, `"XF86*"`-style entries) and numeric keysyms.

**Important symbols / configuration**
- `keyNameList[]`: ordered string table of key names.
- `keyValueByNameOffset[]`: `uint32_t` values aligned by index with `keyNameList` (name -> value).
- `struct KeyNameOffsetByValue { uint32_t sym; uint16_t offset; }`.
- `keyNameOffsetByValue[]`: reverse map entries `(keysym -> offset into keyNameList)`, appears sorted by `sym` for efficient reverse lookup.
- Uses `_FCITX_UNUSED_` to avoid unused warnings and `FCITX_C_DECL_BEGIN/END` for C linkage compatibility wrappers.

**Dependencies**
- `<cstdint>` for fixed-width integer types.
- `<fcitx-utils/macros.h>` for `_FCITX_UNUSED_` and C declaration macros.
- No functions here; data-only header intended to be consumed by lookup logic elsewhere.

**Integration role**
- Core data backend for APIs that parse key names and print key names from keysyms.
- Likely paired with generated/utility code that performs index lookup and reverse lookup (binary search over `keyNameOffsetByValue`).

**Risks / maintenance concerns**
- Header defines large `static const` arrays, so each translation unit including it gets its own copy (binary size/compile-time overhead tradeoff).
- Correctness depends on strict generator consistency across three structures; any manual edit can desynchronize mappings.
- `offset` is `uint16_t`; future growth beyond 65535 entries would overflow.
- Duplicate/legacy spellings and aliases (e.g. typo-like historical names) may be intentional compatibility entries; cleanup could break users.

**Study notes**
- Treat as generated artifact, not hand-maintained source.
- If debugging conversion bugs, verify index alignment between `keyNameList` and `keyValueByNameOffset` first, then reverse-table ordering.
- Follow upstream key symbol standards (XKB/X11 + vendor/media extensions) when validating entries.

---

## `sources/input/fcitx5/src/lib/fcitx-utils/keysym.h`

**Purpose**
- Declares `fcitx::KeyState`, the canonical modifier/state bitmask enum for key events in Fcitx.

**Important symbols / configuration**
- `enum class KeyState : uint32_t` with bit flags:
- Base modifiers: `Shift`, `CapsLock`, `Ctrl`, `Alt`, `NumLock`, `Hyper`, `Super`, `Mod5`.
- Aliases: `Mod1=Alt`, `Mod2=NumLock`, `Mod3=Hyper`, `Mod4=Super`.
- Combined convenience masks: `Alt_Shift`, `Ctrl_Shift`, `Ctrl_Alt`, `Ctrl_Alt_Shift`.
- Event/meta flags: `MousePressed`, `HandledMask`, `IgnoredMask`, GTK virtual `Super2/Hyper2`, `Meta`, `Virtual`, `Repeat`.
- Aggregate masks: `UsedMask` and `SimpleMask`.

**Dependencies**
- `<cstdint>` for `uint32_t`.
- `<fcitx-utils/keysymgen.h>` (exported include for keysym definitions).
- `<fcitx-utils/macros.h>` included globally in this utility layer.

**Integration role**
- Shared bit contract across input pipeline, key event normalization, filtering, UI/toolkit adapters, and IM logic.
- `UsedMask`/`SimpleMask` provide stable filtering subsets for matching and shortcut logic.

**Risks / maintenance concerns**
- Bit-position changes are ABI/behavior sensitive; downstream code may serialize/store these flags.
- High-bit flag `Repeat = 1U << 31` is safe in `uint32_t`, but careless signed casts in callers can cause bugs.
- Alias semantics (`Mod1..Mod4`) rely on historical/XKB conventions; platform adapters must map consistently.

**Study notes**
- Check event-processing code for mask filtering against `UsedMask`/`SimpleMask` to understand matching behavior.
- Confirm toolkit/backend mappings (X11/Wayland/GTK) for `Super2`, `Hyper2`, `Meta`, and `Virtual` handling.

