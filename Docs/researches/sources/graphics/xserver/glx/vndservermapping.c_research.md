# Research: sources/graphics/xserver/glx/vndservermapping.c

Source group: `group-022361-69160f06a8c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/glx/vndservermapping.c`

- **Purpose**
  - Maintains GLX vendor mappings across XIDs, screens, and per-client context tags in a GLVND-style multi-vendor X server path.
  - Provides fallback vendor resolution for non-GLX-created drawables (regular X windows/pixmaps).

- **Important symbols / behavior**
  - `static ClientPtr requestClient`: global pointer used when resolving vendor from drawable fallback.
  - `GlxSetRequestClient(ClientPtr)`: updates `requestClient`.
  - `GlxGetXIDMap(XID)`: first checks `idResource`; if absent, tries `RC_DRAWABLE` lookup and resolves by screen via `GlxGetVendorForScreen(requestClient, draw->pScreen)`.
  - `GlxAddXIDMap`, `GlxRemoveXIDMap`: create/remove XID→vendor resource mappings.
  - `GlxAllocContextTag`: allocates/reuses per-client `GlxContextTagInfo`; doubles array size when full (initial size 16).
  - `GlxLookupContextTag`, `GlxFreeContextTag`: query/free context-tag slots.
  - `GlxSetScreenVendor`, `GlxSetClientScreenVendor`, `GlxGetVendorForScreen`: global screen vendor vs per-client screen vendor override logic.

- **Dependencies**
  - X server resource APIs: `dixLookupResourceByType`, `dixLookupResourceByClass`, `AddResource`, `FreeResourceByType`.
  - Core X types: `ClientPtr`, `ScreenPtr`, `DrawablePtr`, `XID`, `idResource`, `RC_DRAWABLE`.
  - GLX private data accessors: `GlxGetClientData`, `GlxGetScreen`.
  - Memory routines: `realloc`, `memset`, `assert`.

- **Integration role**
  - Central routing table for dispatching GLX work to the correct vendor backend at runtime.
  - Bridges legacy/non-GLX X resources to GLX vendor selection via drawable screen association.
  - Supports per-client vendor remapping for non-GPU screens.

- **Risks / edge cases**
  - `requestClient` is global mutable state; correctness depends on callers setting it before fallback lookups.
  - `GlxFreeContextTag` sets `vendor` to `NULL` twice (likely typo); no direct functional break, but signals cleanup fragility.
  - `GlxSetClientScreenVendor` indexes `cl->vendors[screen->myNum]`; assumes vendor array is sized for screen count.
  - Fallback path returns `NULL` if drawable lookup or client-private lookup fails, so callers must handle unresolved vendor.

- **Study notes**
  - Track call sites of `GlxSetRequestClient` to validate lifecycle/thread assumptions.
  - Cross-check `GlxClientPriv` allocation/init path to confirm `contextTags` and `vendors` capacity guarantees.
  - Compare cleanup semantics with context destruction flow to ensure tag data is fully invalidated.

---

### `sources/graphics/xserver/glx/vndservervendor.c`

- **Purpose**
  - Owns lifecycle of server-side GLX vendor objects and global list management.

- **Important symbols / behavior**
  - `struct xorg_list GlxVendorList`: intrusive global list of active vendors.
  - `GlxCreateVendor(const GlxServerImports *)`:
    - Validates required callbacks: `extensionCloseDown`, `handleRequest`, `getDispatchAddress`, `makeCurrent`.
    - Allocates `GlxServerVendor`, copies imports table, appends to `GlxVendorList`.
  - `GlxDestroyVendor(GlxServerVendor *)`: list removal + free.
  - `GlxVendorExtensionReset(const ExtensionEntry *)`:
    - Calls each vendor’s `extensionCloseDown`.
    - Destroys all vendor structs afterward (always, per comment).

- **Dependencies**
  - `vndservervendor.h`, `GlxServerImports` ABI contract.
  - Xorg list helpers: `xorg_list_append`, `xorg_list_del`, iteration macros.
  - X server logging: `ErrorF`.

- **Integration role**
  - Enforces ABI completeness at vendor registration time.
  - Provides extension-generation reset hook to notify vendors and reclaim vendor handles.

- **Risks / edge cases**
  - If vendor callbacks retain external resources incorrectly, reset-time cleanup may leak or race elsewhere.
  - Unconditional destroy-on-reset assumes re-creation occurs reliably each generation.

- **Study notes**
  - Inspect where `GlxCreateVendor` is called to understand vendor load ordering and error handling.
  - Verify vendor ABI versioning/compat checks in adjacent files (not shown here).

---

### `sources/graphics/xserver/glx/vndservervendor.h`

- **Purpose**
  - Public interface/type declarations for GLX server vendor objects and vendor list/reset API.

- **Important symbols / configuration**
  - `struct GlxServerVendorRec`:
    - `GlxServerImports glxvc` (callback table imported from vendor).
    - `struct xorg_list entry` (global list linkage).
  - Extern global: `GlxVendorList`.
  - API: `GlxCreateVendor`, `GlxDestroyVendor`, `GlxVendorExtensionReset`.
  - C++ guards and include guards are present.

- **Dependencies**
  - `glxvndabi.h` (defines ABI types like `GlxServerImports`).
  - `list.h` (intrusive list implementation).
  - `dix-config.h`.

- **Integration role**
  - Contract boundary between GLX core and vendor backends.
  - Defines minimum structure required for list-managed vendor instances.

- **Risks / edge cases**
  - Header exposes global list directly, so misuse elsewhere can corrupt list invariants.
  - ABI drift in `glxvndabi.h` would break runtime compatibility if not validated.

- **Study notes**
  - Review `glxvndabi.h` to map mandatory vs optional callbacks and any version fields.

---

### `sources/graphics/xserver/glx/xfont.c`

- **Purpose**
  - Implements GLX `UseXFont`: converts X font glyphs into OpenGL bitmap display lists.

- **Important symbols / behavior**
  - `__glXMakeBitmapFromGlyph(FontPtr, CharInfoPtr)`:
    - Computes glyph dimensions/padding.
    - Uses stack buffer (`2048` bytes) or heap allocation for glyph bitmap.
    - Reverses glyph rows (top-to-bottom transform) before `glBitmap`.
  - `MakeBitmapsFromFont(FontPtr, first, count, list_base)`:
    - Sets unpack pixel store state.
    - Iterates glyph range, resolves glyph via `pFont->get_glyphs`.
    - Emits one `glNewList`/`glEndList` per character, calling bitmap builder when glyph exists.
  - `__glXDisp_UseXFont(__GLXclientState *, GLbyte *)`:
    - Parses request (`xGLXUseXFontReq`), forces current context, rejects when currently compiling another list (`GL_LIST_INDEX != 0`).
    - Resolves font via `dixLookupFontable`.
    - Calls bitmap generation.

- **Dependencies**
  - GLX server internals: `glxserver.h`, `glxutil.h`, `indirect_dispatch.h`, request structs.
  - OpenGL fixed-function API: `glBitmap`, `glNewList`, `glEndList`, `glPixelStorei`, `glGetIntegerv`.
  - X font internals/macros: `dixfontstr.h`, glyph metric macros, `FontPtr` interfaces.
  - X drawable/pixmap/window headers included for related server types.

- **Integration role**
  - Legacy GLX protocol support path for server-side display-list font rendering in indirect GLX.
  - Connects X font storage format to OpenGL bitmap list compilation.

- **Risks / edge cases**
  - Global GL unpack state is modified and not restored; relies on surrounding GLX context/state expectations.
  - Large `count` values could create many display lists; no explicit quota checks here.
  - Glyph lookup failures are handled by empty lists (when `nglyphs == 0`), which may be surprising but protocol-consistent.
  - Uses classic display-list/bitmap pipeline (deprecated in modern GL), so portability is tied to compatibility contexts.

- **Study notes**
  - Trace `__glXForceCurrent` and dispatch path to confirm context/state isolation across clients.
  - Check protocol validation upstream for `first/count/listBase` bounds to assess abuse surface.

