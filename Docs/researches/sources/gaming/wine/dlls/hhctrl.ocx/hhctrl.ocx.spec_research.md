# Research: sources/gaming/wine/dlls/hhctrl.ocx/hhctrl.ocx.spec

Source group: `group-018872-cfe3e89edc08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/hhctrl.ocx/Makefile.in`
- **Purpose:** Build recipe for `hhctrl.ocx` (Wine’s HTML Help control).
- **Important config:** `MODULE=hhctrl.ocx`, import lib `htmlhelp`, imports COM/UI/system DLLs, version metadata, and source/resource/IDL/SVG asset list.
- **Integration:** Ties together parser (`chm.c`, `stream.c`), UI (`help.c`), browser host (`webbrowser.c`), and tabs (`content.c`, `index.c`, `search.c`).
- **Risks/study notes:** Imported DLL set shows heavy COM/Win32 coupling; asset pairings (`*.svg` + bitmap resources) suggest generated/maintained icon pipeline.

## `sources/gaming/wine/dlls/hhctrl.ocx/chm.c`
- **Purpose:** CHM container access layer: open CHM storage, read metadata/streams, resolve paths/topics/window defaults.
- **Important symbols:** `OpenCHM`, `CloseCHM`, `ReadChmSystem`, `LoadWinTypeFromCHM`, `FindContextAlias`, `SetChmPath`, `GetChmStream`, `GetDocumentTitle`, `MergeChmProperties`.
- **Dependencies/integration:** Uses `IITStorage`/`IStorage`/`IStream`; feeds `HHInfo->WinType`, content/index/search loaders, and navigation functions.
- **Risks:** Multiple robustness gaps (partial-read checks, potential null-path usage, `GetDocumentTitle` continues after stream open failure), plus manual memory ownership complexity across merged strings.

## `sources/gaming/wine/dlls/hhctrl.ocx/content.c`
- **Purpose:** Parse `.hhc` table-of-contents and populate the Contents tree UI.
- **Important symbols:** `InitContent`, `parse_hhc/parse_ul/parse_sitemap_object`, `SetChmPath` usage for merged CHMs, `ActivateContentTopic`.
- **Dependencies/integration:** Consumes `stream.c` HTML-token parser, CHM stream access from `chm.c`, TreeView controls from `help.c`.
- **Risks:** Recursive traversal depth and missing-null safety (`ActivateContentTopic` dereferences fields directly); `free_content_item` frees fields but not node structs (leak).

## `sources/gaming/wine/dlls/hhctrl.ocx/help.c`
- **Purpose:** Main help viewer UI: parent window, toolbar, nav pane/tabs, sizebar, popup, event routing, and topic navigation glue.
- **Important symbols/config:** `CreateViewer`, `CreateHelpViewer`, `ReleaseHelpViewer`, `Help_WndProc`, tab constants/layout metrics, toolbar flag mapping, `decode_html`.
- **Dependencies/integration:** Central orchestrator calling CHM loader, content/index/search init, embedded browser (`webbrowser.c`), and `HtmlHelp*` command flow from `hhctrl.c`.
- **Risks:** Large stateful UI module with many HWND/message paths; ANSI-centric search input path; several `FIXME`/unsupported command branches and partial window-update support.

## `sources/gaming/wine/dlls/hhctrl.ocx/hhctrl.c`
- **Purpose:** DLL entrypoints and HtmlHelp API compatibility layer (`HtmlHelpA/W`, `doWinMain`).
- **Important symbols:** `HtmlHelpW` command switch, `resolve_filename`, `HH_CLOSE_ALL`, `HH_SET_WIN_TYPE`/`HH_GET_WIN_TYPE`, ANSI/Unicode `wintype` conversion helpers.
- **Dependencies/integration:** Bridges external WinHelp-style commands to internal viewer lifecycle (`CreateHelpViewer`, `NavigateToChm/Url`, `MergeChmProperties`).
- **Risks:** Some commands stubbed/unimplemented; `wintypeWtoA` appears to misassign `pszIndex` via `stringsA->pszFile` (likely bug); command behaviors differ from full Windows HTML Help feature set.

## `sources/gaming/wine/dlls/hhctrl.ocx/hhctrl.h`
- **Purpose:** Shared types/prototypes/constants for the module.
- **Important symbols:** Core structs (`HHInfo`, `CHMInfo`, `ContentItem`, `IndexItem`, `SearchItem`, `WebBrowserContainer`), tab IDs, utility converters (`strdupAtoW`, `strdupWtoA`).
- **Dependencies/integration:** Includes COM, HTML Help, common controls, and Wine ITSS/list headers; defines interface contracts across all `.c` units.
- **Risks/study notes:** Memory ownership is distributed (many raw pointers); review lifecycle paths using this header to reason about leaks and dangling references.

## `sources/gaming/wine/dlls/hhctrl.ocx/hhctrl.ocx.spec`
- **Purpose:** Wine spec export table for the OCX.
- **Important symbols:** Ordinal exports: `13 doWinMain`, `14 HtmlHelpA`, `15 HtmlHelpW`; private COM registration/class object exports.
- **Integration:** Connects Wine loader/export resolution to implemented entrypoints in `hhctrl.c`.
- **Risks/study notes:** ABI/ordinal stability is critical for compatibility.

## `sources/gaming/wine/dlls/hhctrl.ocx/hhctrl.rc`
- **Purpose:** UI resources (strings, menus, bitmap resource bindings).
- **Important symbols:** Tab/button strings, popup/webbrowser context menus, `IDB_HHTOOLBAR`, `IDB_HHTREEVIEW`.
- **Dependencies/integration:** Referenced by toolbar/menu logic in `help.c` and context menu in `webbrowser.c`.
- **Risks/study notes:** Localization-sensitive text keys (`#msgctxt#...`) and menu IDs must stay aligned with `resource.h`.

## `sources/gaming/wine/dlls/hhctrl.ocx/hhctrl_tlb.idl`
- **Purpose:** Type library definition for HHCtrl COM identities.
- **Important symbols:** `HHCTRLLib`, `IHHCtrl` (empty/`FIXME`), `_HHCtrlEvents`, and three coclasses (`OldHHCtrl1/2`, `HHCtrl`) with known GUIDs/progids.
- **Integration:** ABI/type registration compatibility rather than functional automation implementation.
- **Risks/study notes:** Interface methods are not defined; compatibility relies mostly on typelib presence and GUID/progid identity.

## `sources/gaming/wine/dlls/hhctrl.ocx/hhtoolbar.bmp`
- **Purpose:** Raster toolbar sprite sheet used at runtime.
- **Integration:** Loaded via `IDB_HHTOOLBAR` and indexed with `HHTB_*` constants.
- **Risks/study notes:** Binary asset; editing should generally flow from SVG source to avoid drift.

## `sources/gaming/wine/dlls/hhctrl.ocx/hhtoolbar.svg`
- **Purpose:** Vector source for toolbar icons/sprite composition.
- **Important content:** Multi-icon canvas (`width=144`, `height=24`) with gradients and themed glyph groups.
- **Integration:** Source-of-truth candidate for regenerating `hhtoolbar.bmp`.
- **Risks/study notes:** Complex Inkscape-generated structure; manual edits are error-prone without asset pipeline consistency checks.

## `sources/gaming/wine/dlls/hhctrl.ocx/hhtreeview.bmp`
- **Purpose:** Raster image list for treeview document/folder/open-folder icons.
- **Integration:** Loaded in Contents tab (`AddContentTab`) and mapped with `HHTV_*` IDs.
- **Risks/study notes:** Binary sprite asset; ensure index order stays synchronized with `resource.h`.

## `sources/gaming/wine/dlls/hhctrl.ocx/hhtreeview.svg`
- **Purpose:** Vector/source container for treeview icons (embedded PNG images).
- **Integration:** Asset companion to `hhtreeview.bmp`.
- **Risks/study notes:** Uses embedded base64 PNGs rather than pure vector paths; regeneration/editing may require image replacement, not simple vector tweaks.

## `sources/gaming/wine/dlls/hhctrl.ocx/index.c`
- **Purpose:** Parse `.hhk` index and populate Index tab list with optional subtopics.
- **Important symbols:** `InitIndex`, `parse_hhindex`, `parse_li`, `parse_index_sitemap_object`, `ReleaseIndex`.
- **Dependencies/integration:** Uses `stream.c` parser and `decode_html`; integrates with Index tab selection/popup logic in `help.c`.
- **Risks:** `ReleaseIndex` does not free node structs (leak); parser assumes forgiving HTML structure and can mis-handle malformed nesting.

## `sources/gaming/wine/dlls/hhctrl.ocx/resource.h`
- **Purpose:** Shared resource ID definitions.
- **Important symbols:** String/menu IDs, toolbar bitmap indices (`HHTB_*`), treeview bitmap indices (`HHTV_*`), search button ID.
- **Integration:** Contract between `.rc` resources and C code message handlers/UI builders.
- **Risks/study notes:** Off-by-one/index mismatches directly break icon/button mapping.

## `sources/gaming/wine/dlls/hhctrl.ocx/search.c`
- **Purpose:** Full-text-ish CHM search by scanning HTML stream content and listing matches.
- **Important symbols:** `InitSearch`, `SearchCHM_Storage`, `SearchCHM_File`, `fill_search_tree`, `ReleaseSearch`.
- **Dependencies/integration:** Recurses `IStorage` hierarchy, reuses stream tokenization, feeds Search tab list in `help.c`.
- **Risks:** Naive text extraction/search (no indexing/ranking, CPU-heavy), and `ReleaseSearch` leaks nodes/titles (frees only `filename` while advancing).

## `sources/gaming/wine/dlls/hhctrl.ocx/stream.c`
- **Purpose:** Lightweight tokenizer/helpers for CHM HTML-like stream parsing.
- **Important symbols:** `stream_init`, `next_node`, `next_content`, `get_node_name`, `get_attr`, `strbuf_*`.
- **Dependencies/integration:** Fundamental parser utility used by content/index/search/title extraction paths.
- **Risks:** Minimal parser (not full HTML); attribute parsing uses fixed `name_buf[32]` and simplistic quoting assumptions, so malformed/unusual markup can break parsing.

## `sources/gaming/wine/dlls/hhctrl.ocx/stream.h`
- **Purpose:** Parser data structures/constants and function declarations.
- **Important symbols/config:** block constants (`BLOCK_BITS/SIZE/MASK`), `strbuf_t`, `stream_t`.
- **Integration:** Shared contract for all parser consumers and CHM string block caching logic.
- **Risks/study notes:** Block-size constants are coupled to CHM string caching behavior in `chm.c`.

## `sources/gaming/wine/dlls/hhctrl.ocx/webbrowser.c`
- **Purpose:** COM host container for embedding `IWebBrowser2` and handling browser UI/actions.
- **Important symbols:** `InitWebBrowser`, `ReleaseWebBrowser`, `ResizeWebBrowser`, `DoPageAction`, COM vtables (`IOleClientSite`, `IOleInPlaceSite`, `IOleInPlaceFrame`, `IDocHostUIHandler`).
- **Dependencies/integration:** Called by viewer creation/layout; provides context menu commands and navigation actions used by toolbar and tabs.
- **Risks:** COM interface glue is sensitive; notable QI mapping oddity (`IID_IOleInPlaceFrame` returns `IOleInPlaceSite` pointer) may be a bug; many methods are stubs returning `E_NOTIMPL`/`S_FALSE`.

