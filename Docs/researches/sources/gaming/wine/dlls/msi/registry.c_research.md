# Research: sources/gaming/wine/dlls/msi/registry.c

Source group: `group-019102-9c8918aa8649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/msi/registry.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/registry.c)
- **Purpose:** Central MSI registry plumbing: GUID encoding/decoding, install-context key path resolution, and public MSI enumeration APIs for products/components/features/patches/clients.
- **Important symbols/configuration:** `squash_guid` / `unsquash_guid`, base85 helpers (`encode_base85_guid`, `decode_base85_guid`), many `MSIREG_Open*`/`MSIREG_Delete*` helpers, `MsiEnum*Ex*` families, `MSIINSTALLCONTEXT_*`, WOW64 key flags.
- **Dependencies:** Win32 registry APIs (`Reg*`), SID/token APIs (`OpenProcessToken`, `GetTokenInformation`, `ConvertSidToStringSidW`), MSI internals (`msi_locate_product`, `msi_strcpy_to_awstring`), GUID conversion APIs.
- **Integration role:** Acts as the bridge between MSI logical objects and Windows registry layout under HKLM/HKCU/HKU across managed/unmanaged/machine scopes.
- **Risks:** Several enumeration APIs use static `last_index` state, enforcing sequential index calls and introducing non-reentrant/thread-safety risk; heavy reliance on exact registry layout; many error paths collapse to generic codes.
- **Study notes:** Track path patterns per context (`UserData`, `Classes\\Installer`, `Installer\\Products`), and follow patch filtering logic in `check_product_patches()` for behavioral nuances.

### [sources/gaming/wine/dlls/msi/resource.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/resource.h)
- **Purpose:** Numeric resource ID map for MSI errors, action descriptions, and action templates.
- **Important symbols/configuration:** `MSIERR_*`, `IDS_ERROR_BASE`, `IDS_DESC_*`, `IDS_TEMP_*`, plus specific media/cabinet errors.
- **Dependencies:** Consumed by resource/message-loading code elsewhere in `msi.dll`.
- **Integration role:** Keeps user-visible message IDs stable and consistent with MSI action/error taxonomy.
- **Risks:** ID drift/collision if new entries are added inconsistently; semantic mismatch if resource tables and these defines diverge.
- **Study notes:** `IDS_DESC_*` and `IDS_TEMP_*` are paired action description/template ranges and useful for action logging UI mapping.

### [sources/gaming/wine/dlls/msi/script.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/script.c)
- **Purpose:** Executes MSI script custom actions (JScript/VBScript) through Active Scripting COM.
- **Important symbols/configuration:** `struct script_site` (`IActiveScriptSite` impl), `MsiActiveScriptSite_GetItemInfo()` exposing only `Session`, `call_script()`, `map_return_value()` MSI-result mapping.
- **Dependencies:** COM/ActiveScript (`IActiveScript`, `IActiveScriptParse*`), MSI automation object constructors (`create_msiserver`, `create_session`), OLE automation (`IDispatch` invoke).
- **Integration role:** Runtime execution layer for script-based custom actions during install transactions.
- **Risks:** Limited named-item exposure (only `Session`); script errors mostly logged then folded into generic failure; COM init/uninit is always attempted per call.
- **Study notes:** Architecture split for `_WIN64` parse interface aliases is key when tracing cross-arch behavior.

### [sources/gaming/wine/dlls/msi/select.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/select.c)
- **Purpose:** Implements projection view (`SELECT` column mapping) over underlying table/query views.
- **Important symbols/configuration:** `struct select_view`, `SELECT_AddColumn()`, `translate_record()`, `SELECT_modify()` semantics for `UPDATE` vs `ASSIGN`/`MERGE`.
- **Dependencies:** MSI view ops (`MSIVIEWOPS`), record helpers (`MSI_RecordCopyField`, `MSI_RecordGetIStream`, `msi_record_get_string`), query planner helpers (`VIEW_find_column`).
- **Integration role:** Core relational layer piece that remaps selected columns while delegating storage/scan to wrapped views.
- **Risks:** Bitmask math (`1 << sv->num_cols`) can be fragile at high column counts; behavior differences across modify modes are subtle and easy to regress.
- **Study notes:** `msi_select_update()` is central for partial-column UPDATE behavior and matches tested MSI semantics noted in comments.

### [sources/gaming/wine/dlls/msi/source.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/source.c)
- **Purpose:** MSI SourceList management (network/URL/media sources, last-used source metadata, media disk entries).
- **Important symbols/configuration:** `OpenSourceKey()`, `OpenMediaSubkey()`/`OpenNetworkSubkey()`/`OpenURLSubkey()`, `MsiSourceList*` API family, `msi_set_last_used_source()`, `struct media_info`.
- **Dependencies:** Registry key helpers from `registry.c` (`MSIREG_Open*`), Win32 registry APIs, SID/account lookup APIs.
- **Integration role:** Maintains installer source resolution state used for repair/install media lookup.
- **Risks:** Multiple `static index` enumerator counters make APIs stateful/non-reentrant; several clear/force APIs are stubs returning success; some options (`MSICODE_PATCH`) marked unhandled.
- **Study notes:** Source entries are stored as numbered values (`"1"`, `"2"`, ...), and insertion can renumber downstream entries via in-memory list rewrite.

### [sources/gaming/wine/dlls/msi/sql.y](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/sql.y)
- **Purpose:** Bison grammar/parser for MSI SQL dialect, constructing query view trees and expression ASTs.
- **Important symbols/configuration:** grammar productions for `SELECT/INSERT/UPDATE/DELETE/CREATE/ALTER/DROP`, `PARSER_BUBBLE_UP_VIEW`, `EXPR_*` builders, `SQL_MarkPrimaryKeys()`.
- **Dependencies:** Lexer/tokenizer (`sqliteGetToken`), query constructors (`TABLE_CreateView`, `WHERE_CreateView`, `SELECT_CreateView`, etc.), parser memory list (`SQL_input.mem`).
- **Integration role:** Front-door query compiler from SQL text to executable `MSIVIEW` graph.
- **Risks:** Error handling is terse (`sql_error` returns 0), so diagnostics are weak; parser-owned memory arena must be cleaned by caller; grammar supports only MSI subset.
- **Study notes:** `tablelist` is flattened into space-separated table string; joins and filters are represented by chaining `WHERE_CreateView` and sort ops.

### [sources/gaming/wine/dlls/msi/storages.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/storages.c)
- **Purpose:** Implements `_Storages` pseudo-table view over compound-storage child storages.
- **Important symbols/configuration:** `struct storages_view`, `stream_to_storage()`, `STORAGES_set_row()`, `STORAGES_modify()` handling assign/insert/update.
- **Dependencies:** COM structured storage APIs (`IStorage`, `IEnumSTATSTG`, `ILockBytes`), MSI string table (`msi_add_string`, `msi_string_lookup`), view ops framework.
- **Integration role:** Enables SQL-style access/update of embedded storages inside MSI database storage.
- **Risks:** `STORAGES_delete_row()` is stub; several modify modes return `ERROR_CALL_NOT_IMPLEMENTED`; memory/COM lifetime handling is complex during stream-to-storage conversion.
- **Study notes:** Name column is treated as primary key-like and non-modifiable via `set_string`.

### [sources/gaming/wine/dlls/msi/streams.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/streams.c)
- **Purpose:** Implements `_Streams` table view and stream cache/commit logic for MSI storage streams.
- **Important symbols/configuration:** `struct streams_view`, `load_streams()`, `msi_get_stream()`, `msi_commit_streams()`, `STREAMS_modify()` mode dispatch.
- **Dependencies:** COM stream/storage APIs, stream name encode/decode helpers (`encode_streamname`, `decode_streamname`), transform list fallback (`db->transforms`).
- **Integration role:** Keeps in-memory stream metadata synchronized with physical structured storage and supports SQL modifications.
- **Risks:** Several modify modes unimplemented; `STREAMS_fetch_stream()` does not validate `col`; deletion depends on encoded storage element naming correctness.
- **Study notes:** `load_streams()` excludes table streams (`*name == 0x4840`) and merges streams from base DB plus transforms on open fallback.

### [sources/gaming/wine/dlls/msi/string.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/string.c)
- **Purpose:** MSI string-table core: deduplication, ID mapping, reference counts, codepage conversion, persistence to `_StringPool`/`_StringData`.
- **Important symbols/configuration:** `string_table`, `msi_add_string()`, `msi_string2id()`, `msi_string_lookup()`, `msi_load_string_table()`, `msi_save_string_table()`, codepage validation.
- **Dependencies:** Win32 charset conversion APIs, storage stream helpers (`read_stream_data`, `write_stream_data`), MSI DB string usage across query/stream tables.
- **Integration role:** Fundamental shared dictionary underpinning table cells, stream names, and many MSI metadata lookups.
- **Risks:** Reallocation failure path in `st_find_free_entry()` is delicate; persistent vs nonpersistent refcount semantics are easy to misuse; long-string (>64K) pool encoding is nuanced.
- **Study notes:** Search path uses binary search over `sorted[]`; IDs are stable slots, while `sorted[]` is lexical order index.

### [sources/gaming/wine/dlls/msi/suminfo.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/msi/suminfo.c)
- **Purpose:** Reads/writes MSI Summary Information stream (`\5SummaryInformation`) and exposes `MsiSummaryInfo*` API behavior.
- **Important symbols/configuration:** property set structs (`property_set_header`, etc.), `load_summary_info()`, `save_summary_info()`, type mapping (`get_type()`), `msi_suminfo_get_prop()` / `msi_suminfo_set_prop()`.
- **Dependencies:** COM storage/stream APIs, PROPVARIANT conversion (`PropVariantChangeType` via `propsys.dll`), MSI handle/remote plumbing, FILETIME/system time conversion.
- **Integration role:** Provides package metadata handling (author, template, revision/package code, word count) and import/export support.
- **Risks:** Explicit FIXME for endian handling in property parsing; property export iterates by count, which can miss sparse property IDs; transform summary creation API is stub.
- **Study notes:** `msi_load_suminfo_properties()` feeds package properties like `PackageCode` and `WordCount`, affecting install-time behavior beyond pure metadata display.

