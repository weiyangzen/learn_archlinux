# Research: sources/graphics/xserver/pseudoramiX/pseudoramiX.c

Source group: `group-022516-67807cf06278`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/pseudoramiX/meson.build`
- **Purpose**: Builds `pseudoramiX.c` as static library `libxserver_pseudoramiX`.
- **Important symbols/config**: `static_library(...)`, `include_directories: inc`, `dependencies: common_dep`.
- **Dependencies**: Inherits shared Xserver include/dependency sets via `inc` and `common_dep`; no file-local compile flags shown.
- **Integration role**: Packaging boundary for the pseudo-Xinerama implementation so it can be linked into the X server build.
- **Risks**: If `inc/common_dep` drift, this target can silently lose required headers/macros; static-library linkage order may matter at final link stage.
- **Study notes**: Next place to inspect for wiring is the parent Meson file that links `libxserver_pseudoramiX` into the server binary/extension set.

### `sources/graphics/xserver/pseudoramiX/pseudoramiX.c`
- **Purpose**: Minimal PanoramiX/Xinerama server-side extension for environments (notably rootless mode) where multi-screen layout is already abstracted as one large desktop; serves protocol replies from an internal synthetic screen list.
- **Important symbols/configuration**:
  - Global toggles/state: `noPseudoramiXExtension`, external `noRRXineramaExtension`, `pseudoramiXGeneration`, `pseudoramiXNumScreens`.
  - Screen model: `PseudoramiXScreenRec {x,y,w,h}`, dynamic array `pseudoramiXScreens` with manual growth.
  - Lifecycle: `PseudoramiXAddScreen`, `PseudoramiXResetScreens`, `PseudoramiXExtensionInit`, `PseudoramiXResetProc`.
  - Request handlers: `Proc*` and swapped-endian `SProc*` for `QueryVersion`, `GetState`, `GetScreenCount`, `GetScreenSize`, `IsActive`, `QueryScreens`.
  - Dispatch: `ProcPseudoramiXDispatch`/`SProcPseudoramiXDispatch` keyed by `stuff->data` opcodes.
- **Dependencies**:
  - X server internals: `extnsionst.h`, `nonsdk_extinit.h`, `dixstruct.h`, `window.h`, `globals.h`.
  - Protocol/types: `<X11/extensions/panoramiXproto.h>`, `xXinerama*`/`xPanoramiX*` request-reply structs, byte-swap helpers.
  - Extension framework: `AddExtension`, `WriteToClient`, `dixLookupWindow`, `serverGeneration`.
  - External function: `ProcPanoramiXQueryVersion`.
- **Integration role**:
  - Registers extension under `PANORAMIX_PROTOCOL_NAME`.
  - Forces mutual exclusion with RandR Xinerama emulation via `noRRXineramaExtension = success`.
  - Exposes client-visible Xinerama/PanoramiX answers based solely on added pseudo screens, independent of core `screenInfo`.
- **Risks**:
  - `reallocarray` return is unchecked; allocation failure can lead to null dereference/heap loss on subsequent writes.
  - `PseudoramiXResetScreens` resets count only; memory is retained for process lifetime (likely intentional, but persistent footprint).
  - No locking around global mutable state (assumes X server request model/serialization).
  - Behavior depends on callers re-adding screens each generation; missing re-add yields empty/incorrect topology.
  - Extension-disable flag interactions (`noPseudoramiXExtension`, `noRRXineramaExtension`) can cause subtle feature conflicts.
- **Study notes**:
  - Compare with full `panoramiX.c` and RRXinerama path to understand compatibility differences.
  - Trace callers of `PseudoramiXAddScreen` to see who owns topology updates and when generation resets occur.
  - Verify expected semantics when `pseudoramiXNumScreens == 0` (currently legal, returns empty screen set).

### `sources/graphics/xserver/pseudoramiX/pseudoramiX.h`
- **Purpose**: Public minimal interface for pseudo-Xinerama screen management.
- **Important symbols/config**: Declares `PseudoramiXAddScreen(...)` and `PseudoramiXResetScreens(void)`.
- **Dependencies**: No includes/types required beyond primitive ints; intended for simple cross-module calls.
- **Integration role**: Lets other server components feed synthetic screen rectangles and clear them during lifecycle events.
- **Risks**: Header does not expose init function (`PseudoramiXExtensionInit`), so init is coordinated elsewhere; misuse risk if callers add screens without matching generation/reset lifecycle.
- **Study notes**: Identify all include sites of this header to map true ownership of pseudo-screen population.

