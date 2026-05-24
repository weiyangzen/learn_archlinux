# Research: sources/gaming/wine/dlls/quartz/filtermapper.c

Source group: `group-019354-cd37e268294d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/quartz/filtergraph.c`

**Purpose**
- Implements Wine’s DirectShow `FilterGraph` COM object (`CLSID_FilterGraph` / `FilterGraphNoThread`) and most graph-facing interfaces: `IFilterGraph2`, `IMediaControl`, `IMediaFilter`, `IMediaSeeking`, `IMediaEventEx`, `IBasicAudio`, `IBasicVideo2`, `IVideoWindow`, `IGraphConfig`, `IObjectWithSite`, `IGraphVersion`, `IVideoFrameStep`.
- Owns filter lifecycle, graph connection/render logic, event dispatch, state transitions (stop/pause/run), sync clock propagation, and seeking fan-out.

**Important symbols / configuration**
- Core state structs: `struct filter_graph`, `struct filter`, `struct media_event`.
- Locking split: `cs` (graph topology/state) vs `event_cs` (event queue / completion bookkeeping) to avoid deadlocks from streaming thread callbacks.
- Graph versioning: `graph->version` invalidates `IEnumFilters` instances (`VFW_E_ENUM_OUT_OF_SYNC`).
- Autoplug pipeline: `autoplug()`, `autoplug_through_filter()`, `autoplug_through_sink()`, `get_autoplug_types()`, recursion capped at depth `5`.
- Ordering logic: `sort_filters()` performs dependency-aware traversal via connected input pins.
- Event flow: `IMediaEventSink::Notify()` -> `queue_media_event()` -> `IMediaEventEx::GetEvent()` / notify window message.
- Threaded filter creation option: global message thread (`message_thread_run`) used by threaded graph creation path.
- Interface delegation cache: `ItfCacheEntries[MAX_ITF_CACHE_ENTRIES]` for `IBasicAudio`/`IBasicVideo`/`IVideoWindow` delegation to underlying filters.

**Dependencies**
- Heavy COM/DirectShow APIs (`strmif.h`, `dshow.h`, `IMoniker`, `IBaseFilter`, `IPin`, `IFilterMapper2`, `IReferenceClock`).
- Wine infra: `wine/list.h`, `strmbase_get_typeinfo()`, debug channels, helper media-type dump/parsing.
- Windows sync/threading primitives: critical sections, events, threadpool work/callbacks, Win32 messages.

**Integration role**
- Runtime heart of Quartz graph execution; consumes filter registration metadata indirectly through `IFilterMapper2::EnumMatchingFilters` (implemented in `filtermapper.c`) during autoplug/render.
- Exposed to COM through class factory wiring in `main.c`.
- Bridges high-level app automation interfaces (`IMediaControl`, `IMediaPosition`) to per-filter operations.

**Risks / notable issues**
- Large stub surface (`GraphConfig_*`, `VideoFrameStep_*`, parts of `IMediaControl`, some seeking functions) limits compatibility.
- `BasicVideo2_GetPreferredAspectRatio()` appears to recurse into itself instead of forwarding to target interface; likely functional bug.
- `GetTargetInterface()` caches by raw `riid` pointer equality, not GUID value equality; fragile if caller passes equivalent GUID from different storage.
- `EnumFilters_Next()` computes `LIST_ENTRY(enum_filters->cursor, ...)` before null check; potential invalid access on null cursor.
- Event list operations are not uniformly lock-guarded in all helper paths; concurrency correctness depends on call-site discipline.
- Autoplug heuristic is merit/type based and intentionally bounded; can fail on complex graphs (`VFW_E_CANNOT_CONNECT` / partial render).

**Study notes**
- Read in three passes: (1) COM identity/aggregation and interface vtables, (2) graph topology + autoplug, (3) state/event/seeking timing model.
- Track lock ownership comments carefully; deadlock avoidance is explicit design here.
- For behavior debugging, prioritize `MediaControl_Run()`, `MediaFilter_GetState()`, `MediaEventSink_Notify()`, and `autoplug()` call chain.

---

### `sources/gaming/wine/dlls/quartz/filtermapper.c`

**Purpose**
- Implements `IFilterMapper3`, legacy `IFilterMapper`, and `IAMFilterData` for filter registration and discovery.
- Encodes/decodes `REGFILTER2` filter metadata blob and enumerates matching filters via device monikers.

**Important symbols / configuration**
- COM object: `FilterMapper3Impl` with aggregated inner/outer unknown pattern.
- Enumerators:
  - `enum_reg_filters` for legacy `IEnumRegFilters`.
  - `enum_moniker` for `IEnumMoniker`.
- Filter-data serialization format:
  - Headers: `REG_RF`, per-pin `REG_RFP`, per-type `REG_TYPE`.
  - Helpers: `FM2_WriteFilterData()`, `FM2_ReadFilterData()`, `FM2_DeleteRegFilter()`.
- Matching engine:
  - `FilterMapper3_EnumMatchingFilters()` scans `CLSID_ActiveMovieCategories`, reads moniker `FilterData`, applies `MatchTypes()`, sorts by merit (`mm_compare`).

**Dependencies**
- COM moniker/property bag stack: `ICreateDevEnum`, `IEnumMoniker`, `IPropertyBag`, `IParseDisplayName`.
- Registry APIs for category/filter/pin registration (`RegCreateKeyExW`, `RegSetValueExW`, `RegDeleteKeyW`, etc.).
- DirectShow types in `strmif.h` (`REGFILTER2`, `REGFILTERPINS2`, `REGPINTYPES`, `REGPINMEDIUM`).

**Integration role**
- Supplies discovery backend used by graph building/autoplug in `filtergraph.c`.
- Handles registration/unregistration used by DLL server setup in `main.c`.
- Provides compatibility layer for old `IFilterMapper` callers by bridging to `IFilterMapper3`.

**Risks / notable issues**
- Matching ignores several inputs (`pMedIn`, `pPinCategoryIn`, `pMedOut`, `pPinCategoryOut`) and `dwFlags` is mostly ignored.
- Enumerator `Next()` methods return `S_OK` whenever any item returned, even if fewer than requested; COM callers may expect `S_FALSE` for partial fetch.
- `AMFilterData_ParseFilterData()` stores result through `*ppRegFilter2 = (BYTE *)&prf2` (address of pointer variable), which looks incorrect and thread-unsafe (`static` pointer).
- Serialization/deserialization uses many allocations and minimal structured unwind; error-path leak risk exists.
- Registry manipulation uses broad HKCR writes/deletes; incorrect usage can leave stale category/filter entries.

**Study notes**
- Understand `FilterData` blob format first; most matching logic depends on correct parse.
- Then follow `EnumMatchingFilters` category scan to see how merits and pin media types drive autoplug candidate ordering.
- Compare legacy `IFilterMapper_EnumMatchingFilters()` wrapper behavior with native expectations for edge-case compatibility.

---

### `sources/gaming/wine/dlls/quartz/main.c`

**Purpose**
- Quartz DLL entry/class-factory/registration hub.
- Maps CLSIDs to concrete constructor functions, delegates base COM exports, and registers built-in DirectShow filters with merits and pin descriptors.

**Important symbols / configuration**
- `object_creation[]`: central CLSID -> `create_instance` mapping (FilterGraph, FilterMapper, renderers, splitters, codecs, clock, etc.).
- `DllGetClassObject()`: creates `IClassFactory` instances over mapped constructors, falls back to `QUARTZ_DllGetClassObject`.
- `DllRegisterServer()` / `DllUnregisterServer()`:
  - Builds `REGFILTER2` descriptors for key filters.
  - Calls `IFilterMapper2_RegisterFilter()` / `UnregisterFilter()` with merits and categories.
- `array_reserve()`: generic growth helper (capacity doubling with overflow guard).
- Diagnostics helpers: `qzdebugstr_guid()`, `AMGetErrorTextA/W()`.
- Minor stubs: `AmpFactorToDB()`, `DBToAmpFactor()` mostly placeholder behavior.

**Dependencies**
- Depends on constructors and helper exports from `quartz_private.h` modules (including `filter_graph_create`, `filter_mapper_create`).
- Uses COM registration path via `IFilterMapper2`.
- Uses `uuids.h`/GUID table for symbolic debug string mapping.

**Integration role**
- Bootstraps the two core subsystems in this work item:
  - Runtime graph engine from `filtergraph.c`.
  - Registry/discovery mapper from `filtermapper.c`.
- Registration metadata here feeds filter discovery in mapper, which in turn feeds graph autoplug/render decisions.

**Risks / notable issues**
- Registration sequence is fail-fast; partial failure can leave partially registered filter set.
- Merit values are hardcoded and materially affect autoplug filter choice/order.
- Error text helper is generic (`"Error: 0x%lx"`), not mapped to descriptive DirectShow strings.
- Stubbed audio-factor conversion behavior may not match applications relying on precise semantics.

**Study notes**
- Treat `DllRegisterServer()` as policy: it defines default graph-building behavior through filter merits/types.
- Cross-reference each registered filter CLSID with `object_creation[]` to ensure creatable implementations exist.
- For debugging graph-selection issues, inspect registration merits here before changing autoplug logic.

