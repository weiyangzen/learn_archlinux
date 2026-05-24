# Research: sources/gaming/wine/dlls/mshtml/omnavigator.c

Source group: `group-019087-2f4e3472846f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mshtml/oleobj.c`

- **Purpose:** Core COM/OLE glue for `mshtml` document hosting. It exposes `HTMLDocumentObj`/`HTMLDocumentNode` through many IE-era interfaces (`IOleObject`, `IOleDocument`, `IOleControl`, in-place activation, container, safety, document interfaces) and wires host/embedder behavior.
- **Important symbols/configuration:** `DocObjOleObject_SetClientSite` (host handshake and service discovery), `DocObjOleObject_DoVerb` (activation path), `HTMLDocumentObj_QueryInterface` (large interface routing incl. compat-gated `IEventTarget`), `HTMLDocument_LockContainer`, `create_document_object` (`HTMLDocument_Create`/`MHTMLDocument_Create`), forwarding macros (`HTMLDOCUMENTOBJ_*`, `HTMLDOCUMENTOBJ_FWD_TO_NODE_*`), `DOCHOST_DOCCANNAVIGATE`.
- **Dependencies:** Win32 COM/OLE (`IOle*`, `IAdvise*`, `IProvideMultipleClassInfo`, etc.), host ambient `IDispatch` properties (`DISPID_AMBIENT_*`), browser services (`IBrowserService`, `ITravelLog`, `IDocObjectService`), registry (`HKCU\Software\Microsoft\Internet Explorer\Zoom\ZoomFactor`), Gecko bridge (`nsIWebBrowser`, `nsIScrollable`, URI/channel helpers), mshtml dispatch/event infrastructure.
- **Integration role:** Central bridge between embedding container and internal DOM/window engine. Node-facing interfaces mostly delegate to doc object; doc object owns lifecycle, activation state, host UI policy, ambient property reaction, and compatibility behavior.
- **Risks/limitations:** Large number of `E_NOTIMPL`/`FIXME` paths (verbs, monikers, many OLE/UI hooks, object safety queries); several ambient modes acknowledged but unsupported (`silent`, offline, dlcontrol); `EnumUnknown` enumerator intentionally empty; conditional `IEventTarget` exposure intentionally breaks strict COM stability to match native behavior; host key paths are queried but not applied.
- **Study notes:** Trace this sequence first: `create_document_object` → `SetClientSite` → `DoVerb`/view activation → ambient property updates → `InPlaceDeactivate`/`Close` → `Release`. Also map which interfaces are true implementations vs macro-forwarded calls into `doc_node`.

## FILE: `sources/gaming/wine/dlls/mshtml/omnavigator.c`

- **Purpose:** Implements window-exposed browser/platform objects around navigation/runtime APIs: `navigator`, `history`, `screen`, DOM parser/serializer, DOM implementation, performance timing/navigation, namespace collection, console, media query list, and crypto wrappers.
- **Important symbols/configuration:** `create_navigator`, `create_history`, `create_html_screen`, `create_performance`, `create_media_query_list`, `create_crypto`; user-agent path via undocumented `MapBrowserEmulationModeToUserAgent`; compat-gated `dispex_static_data_t` (`min_compat_mode`/`max_compat_mode`) for IE9/10/11 behavior; `Performance*_init_dispex_info` hooks (`toString`/`toJSON` exposure differences by mode).
- **Dependencies:** Gecko DOM APIs (`nsIDOMDOMImplementation`, `nsIDOMParser`, `nsIDOMMediaQueryList*`, `nsIDOMWindow_MatchMedia`), Win32 system APIs (screen metrics, locale/LCID conversion), Wine JS bridge (`IWineJScript`, `IWineJSDispatch`), mshtml dispatch/cycle-collection helpers, travel log integration for history length.
- **Integration role:** Supplies JS-visible host objects tied to `HTMLInnerWindow` and compat mode; most objects are `DispatchEx` instances with lazy subobject allocation (`performance.navigation`, `performance.timing`, `navigator.plugins/mimeTypes`).
- **Risks/limitations:** Many methods are stubs or semi-stubs (console methods, namespace ops, crypto subtle APIs, history navigation, navigator connectivity/cookie/java values); plugin/mime arrays always empty; several APIs return fixed compatibility values rather than real platform/browser state; behavior may diverge from modern web expectations.
- **Study notes:** For implementation priority, focus on partially-wired components first (`DOMParser.parseFromString`, `XMLSerializer.serializeToString`, `performance`, media query listeners). Then address high-impact stubs (`history.go/back/forward`, `navigator` capability flags, `crypto.subtle`). Compatibility gating in `dispex` tables is the key to understanding why features appear/disappear across document modes.

