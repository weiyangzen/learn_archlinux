# Research: sources/gaming/wine/dlls/mshtml/nsservice.c

Source group: `group-019086-c928562d4c78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mshtml/nsio.c`
- **Purpose:** Core Gecko networking bridge for Wine `mshtml`; wraps WinINet/URLMon `IUri` + COM constructs as Gecko `nsIURI`/`nsIChannel`-family objects and hooks Gecko IO service so navigation/request flow can be handled by Wine’s binding layer.
- **Important symbols/config:**
  - `nsWineURI` (`nsIFileURL` + `nsIStandardURL`) with lazy `IUri`/`IUriBuilder` materialization via `ensure_uri` / `ensure_uri_builder`.
  - URI helpers: `get_uri_nofrag`, `compare_uri_ignoring_frag`, `combine_url`, `nsuri_to_url`.
  - `nsChannel` vtables: `nsIHttpChannel`, `nsIUploadChannel`, `nsIHttpChannelInternal`, `nsICacheInfoChannel`.
  - Request method map: `request_method_strings[] = {"GET","PUT","POST"}`.
  - IO hook: `nsIOServiceHook` (`NewURI`, `NewChannel`, `GetProtocolHandler`, protocol flag checks).
  - Bootstrap/lifecycle: `init_nsio`, `release_nsio`, `create_onload_blocker_request`.
- **Dependencies:** Heavy use of Gecko XPCOM interfaces, Wine `mshtml_private.h`/`binding.h`, Win32 URL APIs (`IUri`, `IUriBuilder`, `CoInternet*`, URLMon monikers), and Wine task/binding plumbing (`create_channelbsc`, `start_binding`, `push_task`).
- **Integration role:** Sits between Gecko’s network abstractions and Wine document/navigation pipeline; participates in before-navigate checks (`before_async_open`, `fire_beforenavigate2`), load-group/callback wiring, referrer/header shaping, and async binding startup for document/subresource channels.
- **Risks/gaps:**
  - Large surface is `NS_ERROR_NOT_IMPLEMENTED`/`E_NOTIMPL` (security info, open/suspend/resume, many `nsIHttpChannelInternal` members, request header visitor variants, redirect controls, etc.).
  - HTTP behavior is partial (`aMerge` ignored in header set, simplistic cache/no-cache parsing, limited method set).
  - Referrer policy largely stubbed (only basic HTTPS->HTTP suppression + header set).
  - Charset/IDN handling has TODOs (`Uri_PUNYCODE_IDN_HOST` warnings).
  - `nsIOServiceHook_AddRef/Release` are fixed-value stubs; intentional singleton style but nonstandard lifetime semantics.
- **Study notes:** Trace `nsChannel_AsyncOpen` + `async_open` as the primary execution path, then map `create_nschannel` origins (`nsIOServiceHook_NewChannel`, redirects). For protocol edge cases, inspect `is_gecko_special_uri` and fallback `NS_SUCCESS_DEFAULT_ACTION` decisions.

## `sources/gaming/wine/dlls/mshtml/nsservice.c`
- **Purpose:** Registers lightweight Gecko services implemented by Wine: prompt service and tooltip text provider.
- **Important symbols/config:**
  - Contract/CID pairs: `NS_PROMPTSERVICE_*`, `NS_TOOLTIPTEXTPROVIDER_*`.
  - `nsPromptService` implementation (`nsIPromptServiceVtbl`), mostly stubs.
  - `nsTooltipTextProvider` implementation (`nsITooltipTextProvider_GetNodeText`) that walks node ancestors for non-empty HTML `title`.
  - `nsServiceFactory` generic wrapper exposing static service instances through `nsIFactory`.
  - Registration entrypoint: `register_nsservice`.
- **Dependencies:** Gecko DOM/XPCOM interfaces, Wine DOM/window mapping (`mozwindow_to_window`), and COM-like factory registration (`nsIComponentRegistrar_RegisterFactory`).
- **Integration role:** Supplies Gecko-expected embed services so host prompts/tooltips can function in Wine-hosted mshtml sessions.
- **Risks/gaps:**
  - Most prompt flows unimplemented (`Confirm`, `Prompt`, auth prompts, etc.).
  - `ConfirmEx` includes explicit “ugly hack” matching `"Continue"` label; behavior divergence likely outside targeted cases.
  - AddRef/Release are constant stubs (singleton assumption).
- **Study notes:** If debugging UX regressions, start with prompt method coverage matrix and callsites expecting return semantics; tooltip path is comparatively complete and deterministic.

## `sources/gaming/wine/dlls/mshtml/olecmd.c`
- **Purpose:** Implements `IOleCommandTarget` command routing for `HTMLDocumentNode`/`HTMLDocumentObj`, mapping OLE/MSHTML command IDs to Gecko/editor actions.
- **Important symbols/config:**
  - Command dispatch helpers: `do_ns_command`, `get_clipboard_commands`.
  - Major handlers: `exec_print`, `exec_refresh`/`reload_page`, `exec_select_all`, `exec_optical_zoom`, `exec_mshtml_{copy,cut,paste}`, mode switches (`exec_browsemode`, `exec_editmode`).
  - Tables: `exec_table` for standard `OLECMDID_*`, `base_cmds` for `CGID_MSHTML`.
  - Print template translation: `set_print_template`, `set_default_templates` converting IE-style tokens (`&p`, `&d`, `&u`, `&b`) to Gecko print settings.
  - Context menu path: `show_context_menu` with host override fallback.
- **Dependencies:** OLE command groups (`CGID_MSHTML`, `CGID_ShellDocView`, etc.), Gecko command manager/clipboard/print interfaces, Wine task queue and navigation (`load_uri`), resource strings/menus.
- **Integration role:** Central interoperability layer that lets host/container commands and context menu actions drive Gecko-backed document behavior while preserving MSHTML/OLE command contracts.
- **Risks/gaps:**
  - Many command handlers remain `E_NOTIMPL`; QueryStatus may report support for commands with weak/no implementation.
  - Refresh behavior differs for frame docs (explicit unsupported path).
  - Print customization uses fixed buffer (`PRUnichar nstemplate[200]`) and partial token support.
  - Some paths rely on host command targets; fallback behavior can diverge from native IE.
- **Study notes:** For behavioral mismatches, correlate `QueryStatus` flags vs actual `Exec` implementation per command ID/group, then validate host-mediated branches (`client`/`client_cmdtrg`) versus internal fallback logic.

