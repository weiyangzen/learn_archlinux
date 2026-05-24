# Research: sources/gaming/wine/dlls/msi/instadvert.bmp

Source group: `group-019100-33c5b48645c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msi/format.c`
- **Purpose:** Implements MSI “formatted string” expansion (`[Property]`, `[1]`, `{group}`, escapes, environment/file/component tokens) and public `MsiFormatRecordA/W`.
- **Important symbols/config:** `struct format`, `struct form_str`, parser token constants (`FORMAT_*`), stack helpers, `deformat_*` resolvers, `deformat_string_internal()`, `MSI_FormatRecordW()`.
- **Dependencies:** MSI record/property APIs (`MSI_Record*`, `msi_get_property`), package state (`msi_get_loaded_file/component`, `msi_get_target_folder`, `msi_resolve_source_folder`), Win32 env/path APIs, remote marshaling helpers.
- **Integration role:** Core formatter used by MSI message/action text and property-driven string resolution; bridges DB record fields and runtime package state.
- **Risks:** Complex bracket/group semantics (`propfailed/groupfailed/groups`) are fragile; many silent fallbacks to literal/NULL can mask formatting errors; heavy manual memory management and repeated realloc/copy paths raise leak/corruption regression risk if edited.
- **Study notes:** The parser is stack-based reduction on `[]`/`{}` pairs; `verify_format()` only validates bracket balance (not full syntax); `MsiFormatRecordW` pre-deformats each record field before formatting field 0 template.

## `sources/gaming/wine/dlls/msi/handle.c`
- **Purpose:** Global MSI handle table and object lifetime management.
- **Important symbols/config:** `handle_table` (`struct handle_info`), `alloc_msihandle()`, `alloc_msi_remote_handle()`, `msihandle2msiinfo()`, `msi_get_remote()`, `MsiCloseHandle()`, `MsiCloseAllHandles()`, object refcount helpers (`msiobj_addref/release`), two critical sections (`handle_cs`, `object_cs`).
- **Dependencies:** `MSIOBJECTHDR` contract (`magic`, `type`, `refcount`, destructor), RPC remote close path (`remote_CloseHandle`), Win32 threading primitives.
- **Integration role:** Fundamental ownership and type-safety gate for almost all exported MSI APIs that accept `MSIHANDLE`.
- **Risks:** Global mutable table with thread-affinity field can be contention-heavy; stale/invalid handles rely on magic/type checks only; remote/local union state must remain consistent when closing.
- **Study notes:** Handle IDs are `index + 1`; table expands 256 then doubles; `MsiCloseAllHandles` intentionally drops/reacquires lock per close to avoid deadlock recursion.

## `sources/gaming/wine/dlls/msi/insert.c`
- **Purpose:** Implements SQL `INSERT` view execution in MSI query engine.
- **Important symbols/config:** `struct insert_view`, `msi_query_merge_record()`, `arrange_record()`, `row_has_null_primary_keys()`, `INSERT_execute()`, `INSERT_CreateView()`.
- **Dependencies:** Query/view ops (`TABLE_CreateView`, `SELECT_CreateView`, `MSIVIEWOPS`), expression/column metadata (`column_info`, `EXPR_*`), record copy/set APIs.
- **Integration role:** Converts parsed INSERT AST/value list into table-row insertion, including wildcard substitution and column-order reconciliation.
- **Risks:** Matching columns by string compare each insertion is O(n²); wildcard merge errors fail late; several view ops are stubs (`fetch_int`, `modify`) returning `ERROR_FUNCTION_FAILED`.
- **Study notes:** If key columns are NULL, insert position is forced to row 0; when INSERT column list differs from table order, it pads/reorders via a new record.

## `sources/gaming/wine/dlls/msi/instabsent.bmp`
- **Purpose:** Bitmap resource for “feature/component absent” UI state.
- **Important symbols/config:** Embedded as resource ID `0x1002` (via `msi.rc`).
- **Dependencies:** Resource compilation/loading only.
- **Integration role:** Used by installer UI dialogs/status visuals.
- **Risks:** Binary asset; corruption or wrong palette/format would only surface at runtime UI render.
- **Study notes:** 4bpp BMP payload; no code logic in file.

## `sources/gaming/wine/dlls/msi/instadvert.bmp`
- **Purpose:** Bitmap resource for “advertised” install state.
- **Important symbols/config:** Embedded as resource ID `0x1001`.
- **Dependencies:** Resource system.
- **Integration role:** MSI UI iconography for advertised features.
- **Risks:** Same as other bitmap resources (silent build success but bad runtime visuals possible).
- **Study notes:** Binary BMP; maintained alongside absent/local variants.

## `sources/gaming/wine/dlls/msi/install.c`
- **Purpose:** Top-level install-session APIs: action/sequence execution, target/source path getters/setters, run mode, feature/component state and cost operations.
- **Important symbols/config:** `MsiDoAction*`, `MsiSequence*`, `MsiGet/SetTargetPath*`, `msi_resolve_source_folder()`, `MsiGet/SetMode`, `MSI_SetFeatureStateW`, `ACTION_UpdateComponentStates`, `MsiGetFeatureCost*`, `MsiGetFeatureInfo*`, `MsiGet/SetComponentState*`, `MsiSetInstallLevel`.
- **Dependencies:** Package model (`MSIPACKAGE`, `MSIFEATURE`, `MSICOMPONENT`, folders/files), property engine, remote RPC shims (`remote_*`), path/file helpers.
- **Integration role:** Session-time control plane for feature/component planning and directory resolution used by execute sequence and custom actions.
- **Risks:** Recursive feature-state propagation to children can have side effects; component state recalculation is complex and cross-feature dependent; several modes are partial/stubbed (`MsiGetFeatureValidStates*` minimal).
- **Study notes:** Most APIs follow local-handle path then remote fallback; source resolution behavior depends on summary-info flags (`compressed`, `SFN`).

## `sources/gaming/wine/dlls/msi/instlocal.bmp`
- **Purpose:** Bitmap resource for “installed locally” state.
- **Important symbols/config:** Embedded as resource ID `0x1003`.
- **Dependencies:** Resource compiler/runtime.
- **Integration role:** Completes the trio of feature-state UI icons.
- **Risks:** Asset-only; mismatches affect UI consistency.
- **Study notes:** 4bpp BMP binary matching style of other MSI state bitmaps.

## `sources/gaming/wine/dlls/msi/media.c`
- **Purpose:** Media and cabinet handling: locate source media, prompt for disk changes, read cabinets from file or embedded streams, extract files.
- **Important symbols/config:** `msi_load_media_info()`, `ready_media()`, `find_published_source()`, `change_media()`, `msi_cabextract()`, FDI callbacks (`cabinet_*`, `cabinet_notify*`), `msi_add_cabinet_stream()`.
- **Dependencies:** Cabinet FDI API (`FDICreate/FDICopy`), MSI Media table queries, source list APIs, filesystem and volume APIs, COM `IStorage/IStream` for embedded cabinets.
- **Integration role:** Critical bridge between planned file install and actual payload retrieval across local disk/network/URL/internal stream sources.
- **Risks:** Global `package_disk` state for stream callback context is non-reentrant/thread-fragile; many fallback branches (download/source-list/media prompt) are hard to test; file-in-use rename scheduling affects reboot requirements.
- **Study notes:** `#cabname` means internal cabinet stream; continuous cabinets advance `disk_id` and re-query Media table; source usage is persisted via `INSTALLPROPERTY_LASTUSEDSOURCEW`.

## `sources/gaming/wine/dlls/msi/msi.c`
- **Purpose:** Large umbrella of exported MSI APIs: product/package open/configure/install/reinstall, patch applicability/sequencing, product/patch/component/feature queries, UI hooks, file metadata/hash/signature helpers, and many stubs.
- **Important symbols/config:** `msi_locate_product()`, `MSI_OpenProductW()`, `MsiInstallProductW()`, `MsiConfigureProductExW()`, `MsiGetProductInfo*`, `MsiGetPatchInfoEx*`, `MsiGetComponentPathEx*`, `MsiQueryFeatureState*`, `MsiGetFileVersion*`, `MsiGetFileHash*`, `MsiSetInternalUI`, `MsiSetExternalUI*`.
- **Dependencies:** Registry abstraction layer (`MSIREG_*`), package open/install engine (`MSI_OpenPackageW`, `MSI_InstallPackage`), source list, XML DOM for patch XML, WinTrust/crypto/version APIs, handle/object layer.
- **Integration role:** Public API surface coordinating policy/validation, registry state interpretation, and dispatch into lower MSI engine modules.
- **Risks:** High concentration of compatibility behavior and edge-case parameter semantics; many semi-stubs/FIXMEs can yield misleading success (`ERROR_SUCCESS` stubs); mixed ANSI/Unicode wrappers increase conversion/buffer-size bug surface.
- **Study notes:** Context-sensitive registry lookups (managed/unmanaged/machine) are central; many APIs treat missing data as empty string rather than hard failure for compatibility.

## `sources/gaming/wine/dlls/msi/msi.rc`
- **Purpose:** MSI DLL resources: user-facing strings, standard action text/templates, embedded registry script, and state bitmaps.
- **Important symbols/config:** STRINGTABLE entries (errors, CLI help, action descriptions/templates), `WINE_REGISTRY msiserver.rgs`, bitmap resources `0x1001/0x1002/0x1003`.
- **Dependencies:** `resource.h`, RC toolchain, runtime resource loading (`MsiLoadString*` in `msi.c`).
- **Integration role:** Provides localized/static text consumed by logging, dialogs, and progress reporting; binds visual resources.
- **Risks:** Message-token format (`[1]`, `[Time]`, `{{...}}`) must stay consistent with formatter behavior; changing IDs/strings can break tests or expected installer output.
- **Study notes:** English + neutral language sections coexist; includes full `msiexec` usage text and standard action narrative strings used throughout execute sequence logging.

