# Research: sources/gaming/wine/programs/regedit/regedit.svg

Source group: `group-020401-170872039354`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/regedit/regedit.svg`

**Purpose**
- Master SVG source for `regedit` icon assets, containing multiple rendered size variants and embedded PNG fallbacks.

**Important symbols/config**
- Large `<defs>` block with many `linearGradient`, `radialGradient`, and blur `filter` definitions reused by paths.
- Multiple icon regions/variants are explicitly laid out (`icon:16-*`, `icon:32-*`, `icon:48-*`, `icon:256-32`).
- Includes both vector groups (`<g id="g3361">`, `<g id="g3377">`, `<g id="g3162">`) and base64-embedded raster `<image>` tags.

**Dependencies**
- SVG namespaces (`xlink`, Inkscape/Sodipodi metadata).
- Tooling expectation: authored in Inkscape (`inkscape:version="0.48.3.1"`), so round-tripping is easiest there.

**Integration role**
- Source art for registry editor icons used by UI resources (`IDI_*` in `resource.h`), likely converted into ICO/PNG resources in build steps.

**Risks**
- Very high duplication in gradient defs/IDs; manual edits are error-prone.
- Mixed vector + embedded raster can cause inconsistent rendering between export pipelines.
- Inkscape-specific metadata may be noisy for non-Inkscape tooling/diffs.

**Study notes**
- Treat as generated/design asset, not hand-maintained logic.
- If updating icons, edit one canonical group and re-export target sizes to avoid drift.

---

## `sources/gaming/wine/programs/regedit/regproc.c`

**Purpose**
- Core registry import/export engine shared by regedit frontends:
  - Imports `.reg` text into Windows registry APIs.
  - Exports registry trees to REGEDIT4 (ANSI) or v5 Unicode format.
  - Deletes keys recursively.

**Important symbols/config**
- `struct parser` + `enum parser_state` implement FSM-based import parser.
- `parser_funcs[]` dispatches state handlers (`header_state`, `key_name_state`, `hex_data_state`, etc.).
- Header/version handling: `parse_file_header()` supports 3.1/4/5 and “fuzzy REGEDIT” behavior.
- Encoding path switch: `get_lineA` (ACP->UTF-16 conversion) vs `get_lineW` (UTF-16LE).
- Data parsing helpers:
  - `parse_data_type()`
  - `convert_hex_to_dword()`
  - `convert_hex_csv_to_hex()`
  - `REGPROC_unescape_string()`
- Export path:
  - `export_registry_data()` recursive traversal with `RegEnumValueW`/`RegEnumKeyExW`
  - `export_data()` chooses string/dword/hex format
  - line wrapping for hex via `MAX_HEX_CHARS`.

**Dependencies**
- Win32 registry APIs (`RegCreateKeyExW`, `RegSetValueExW`, `RegDeleteTreeW`, `RegEnum*`, etc.).
- Codepage conversion APIs (`MultiByteToWideChar`, `WideCharToMultiByte`).
- Shared globals/utilities from `main.h` (`reg_class_namesW`, `output_message`, `error_exit`, format constants).

**Integration role**
- Backend for command-line and GUI import/export actions.
- Resource string IDs in `resource.h` map to parser/export error messages emitted here.

**Risks**
- Parsing is permissive in some areas; malformed lines may be silently skipped depending on state transitions.
- Several allocations/reallocations on untrusted input; robustness depends on careful bounds and OOM handling.
- Uses ACP for ANSI paths (`CP_ACP`), so behavior varies by locale.
- Deep recursive export over large trees can be slow and stack-heavy.

**Study notes**
- Read parser as a strict state machine: each handler mutates parser state and returns next parse position.
- Windows-compat details (e.g., fuzzy `REGEDIT...` header accepted but not imported) are intentional and important for parity tests.

---

## `sources/gaming/wine/programs/regedit/resource.h`

**Purpose**
- Central numeric ID map for menus, dialogs, icons, controls, and localized strings used by regedit resources and message dispatch.

**Important symbols/config**
- Menu/action command IDs (`ID_REGISTRY_*`, `ID_EDIT_*`, `ID_VIEW_*`, etc.).
- Dialog/control IDs for edit/find/export UIs (`IDD_EDIT_*`, `IDC_*`).
- Icon/resource IDs (`IDI_REGEDIT`, `IDI_OPEN_FILE`, `IDI_CLOSED_FILE`, `IDI_ROOT`, etc.).
- CLI/runtime string resource IDs (`STRING_*`) used by parser/CLI error paths.

**Dependencies**
- Included by C sources and `.rc` resources; must remain synchronized with message handlers and UI templates.
- Depends on Win32 resource conventions (`windef.h`, `winuser.h`).

**Integration role**
- Contract layer between compiled resources and runtime code (treeview/menu handling, import/export messaging).

**Risks**
- ID collisions/regressions if values are reused.
- Some legacy/unused IDs may remain for compatibility; cleanup can break external expectations/tests.

**Study notes**
- Treat ID ranges as stable ABI within the program.
- `STRING_*` block is especially relevant to `regproc.c` diagnostics.

---

## `sources/gaming/wine/programs/regedit/string.ico`

**Purpose**
- Binary icon asset (likely string-value type icon) referenced by regedit resources.

**Important symbols/config**
- ICO header indicates a single 16x16, 4bpp image payload.

**Dependencies**
- Loaded via Win32 icon resource mechanisms (through `.rc`/resource IDs).

**Integration role**
- Visual indicator in tree/list UI for registry value types.

**Risks**
- Binary file is not diff-friendly; accidental corruption is easy.
- Palette/bit-depth limitations may look dated on modern scaling.

**Study notes**
- For modifications, regenerate from source artwork rather than byte-editing.
- Keep resource ID mapping in `resource.h`/`.rc` aligned.

---

## `sources/gaming/wine/programs/regedit/treeview.c`

**Purpose**
- Implements regedit’s tree-view UI behavior: initialization, lazy node expansion, path resolution, searching, insertion/deletion, sorting, and refresh.

**Important symbols/config**
- Icon indexes: `Image_Open`, `Image_Closed`, `Image_Root`; image list setup in `InitTreeViewImageLists()`.
- Path utilities:
  - `GetItemPath()` / `get_item_path()` reconstruct full key path from parent chain.
  - `FindPathInTree()` resolves a registry path to closest tree item.
- Lazy loading/expansion: `UpdateExpandingTree()` + `OnTreeExpanding()`.
- Refresh and reconciliation:
  - `RefreshTreeItem()` syncs UI children with registry subkeys.
  - `RefreshTreeView()` recursively refreshes roots and reselects caret item.
- Search traversal:
  - `FindNext()` DFS-like walk.
  - `match_item()` supports key/value/content search modes.

**Dependencies**
- Win32 common controls (`TreeView_*`, `TVM_*`, `TVITEM*`).
- Registry APIs for live key/value enumeration.
- `shlwapi` for case-insensitive substring match (`StrStrIW`).
- Shared constants/macros from `main.h` (`SEARCH_*`, `KEY_MAX_LEN`, `MAX_NEW_KEY_LEN`, `hInst`).

**Integration role**
- UI-facing registry navigation layer; bridges tree control events to backend registry data and selection-driven list updates.

**Risks**
- Memory-size bug risk: `realloc(*pKeyPath, *pMaxChars)` in `get_item_path()` appears to reallocate bytes, not `WCHAR` count.
- Error-path handle leak risk in `match_item()` if `RegQueryInfoKeyW` fails after `RegOpenKeyExW`.
- Recursive refresh/search on very large hives may be expensive and UI-blocking.
- Static reentrancy guard (`expanding`) is coarse; not thread-safe and assumes single-UI-thread usage.

**Study notes**
- Expansion logic intentionally defers child population until first expand (`TVIS_EXPANDEDONCE`).
- `lParam` carries root `HKEY` only for top-level nodes; descendant key resolution is path-based.

