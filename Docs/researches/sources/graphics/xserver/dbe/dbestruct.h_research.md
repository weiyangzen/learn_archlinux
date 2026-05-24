# Research: sources/graphics/xserver/dbe/dbestruct.h

Source group: `group-022339-3cb3e1b09c1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/dbe/dbe.c`

- **Purpose**: Core DIX-side DBE extension implementation for X server protocol handling, resource lifecycle, request dispatch (normal + byte-swapped), and per-screen/per-window extension wiring.
- **Important symbols/configuration**:
  - Globals: `dbeScreenPrivKeyRec`, `dbeWindowPrivKeyRec`, `dbeDrawableResType`, `dbeWindowPrivResType`, `dbeErrorBase`.
  - Init/reset/lifecycle: `DbeExtensionInit`, `DbeResetProc`, `DbeDestroyWindow`, `DbeStubScreen`.
  - Protocol handlers: `ProcDbe*`, `SProcDbe*`, `ProcDbeDispatch`, `SProcDbeDispatch`.
  - Resource deleters: `DbeDrawableDelete` (NOOP), `DbeWindowPrivDelete` (real cleanup).
  - Build/config guards: `PANORAMIX`, `DISABLE_MI_DBE_BY_DEFAULT`.
- **Dependencies**:
  - X server core request/resource/private APIs (`dixLookup*`, `AddResource`, `FreeResource`, `CreateNewResourceType`, `dixRegisterPrivateKey`).
  - DBE data contracts from `dbestruct.h` and MI bootstrap `miDbeInit` from `midbe.h`.
  - Security hooks via `xace.h` (`XaceHookScreenAccess` used in visual query path).
- **Integration role**:
  - Bridges client DBE protocol to DDX/MI function pointers stored in `DbeScreenPrivRec`.
  - Manages DBE buffer IDs as X resources tied to windows and drawable aliases.
  - Wraps screen `DestroyWindow` (and expects DDX to wrap `PositionWindow`) for cleanup and resize behavior coordination.
- **Risks / code-quality observations**:
  - In `ProcDbeAllocateBackBufferName`, if `AddResource(...dbeWindowPrivResType...)` fails for non-first ID, function can still increment `nBufferIDs` and return success-like status; potential state/resource inconsistency.
  - In `DbeExtensionInit` “all screens stubbed” cleanup loop, `dixSetPrivate` uses `pScreen` instead of `screenInfo.screens[i]`, suggesting likely wrong-screen/nulling bug.
  - `DbeDrawableDelete` intentionally NOOP means correctness depends on `DbeWindowPrivDelete` always handling full cleanup ordering.
- **Study notes**:
  - DBE protocol validation is defensive (`REQUEST_*`, action enum checks, duplicate-window checks, overflow-aware size checks).
  - `BeginIdiom/EndIdiom` are accepted but no-op in this implementation.
  - Multi-window swap strategy is delegated: DIX loops while DDX/MI consumes swap entries.

---

### FILE: `sources/graphics/xserver/dbe/dbestruct.h`

- **Purpose**: Shared DBE structures/macros linking DIX and DDX/MI layers.
- **Important symbols/configuration**:
  - Visual info structs: `XdbeVisualInfo`, `XdbeScreenVisualInfo`.
  - Swap record: `DbeSwapInfoRec`.
  - Per-window state: `DbeWindowPrivRec` (IDs array, front/back pixmaps, size/position, swap action, device privates).
  - Per-screen vtable/state: `DbeScreenPrivRec` (`GetVisualInfo`, `AllocBackBufferName`, `SwapBuffers`, `WinPrivDelete`, wrapped funcs).
  - Tunables: `DBE_INIT_MAX_IDS=2`, `DBE_INCR_MAX_IDS=4`, free marker `DBE_FREE_ID_ELEMENT=0`.
  - Access macros: `DBE_SCREEN_PRIV*`, `DBE_WINDOW_PRIV`.
- **Dependencies**:
  - X extension protocol types (`dbeproto.h`), window internals (`windowstr.h`), private-key mechanism (`privates.h`).
- **Integration role**:
  - Defines the ABI contract between request handlers (`dbe.c`) and machine-independent backend (`midbe.c`) or alternative DDX implementations.
- **Risks**:
  - ID-array growth/shrink logic is performance-optimized but easy to break if invariants (`nBufferIDs` packed at head) are violated.
- **Study notes**:
  - Design emphasizes locality for common single-buffer case (`initIDs` inline) and function-pointer pluggability per screen.

---

### FILE: `sources/graphics/xserver/dbe/meson.build`

- **Purpose**: Build wiring for DBE module.
- **Important symbols/configuration**:
  - Sources: `dbe.c`, `midbe.c`.
  - Output: static library `libxserver_dbe`.
  - Uses common include path `inc` and dependency set `common_dep`.
- **Dependencies**:
  - Meson build system + parent project variables (`inc`, `common_dep`).
- **Integration role**:
  - Packages DIX + MI DBE code into server build; no standalone executable logic.
- **Risks**:
  - Minimal file; risk is mainly upstream dependency/config mismatch.
- **Study notes**:
  - Confirms MI DBE is always compiled in this target when DBE directory is enabled.

---

### FILE: `sources/graphics/xserver/dbe/midbe.c`

- **Purpose**: Machine-independent DBE backend implementing visual enumeration, back-buffer allocation, swap behavior, resize handling, and per-window cleanup.
- **Important symbols/configuration**:
  - Init entry: `miDbeInit` installs wrappers and function pointers in `DbeScreenPrivRec`.
  - Core ops: `miDbeGetVisualInfo`, `miDbeAllocBackBufferName`, `miDbeSwapBuffers`, `miDbePositionWindow`, `miDbeWinPrivDelete`, `miDbeAliasBuffers`.
  - Swap semantics implemented for `XdbeUndefined`, `XdbeBackground`, `XdbeUntouched`, `XdbeCopied`.
- **Dependencies**:
  - Screen/pixmap/GC primitives (`CreatePixmap`, `DestroyPixmap`, `CopyArea`, `PolyFillRect`, `ValidateGC`, scratch GC APIs).
  - Resource DB APIs (`AddResource`, `ChangeResourceValue`, `FreeResource`) and security hook `XaceHookResourceAccess`.
  - Geometry/gravity helpers (`GravityTranslate`).
- **Integration role**:
  - Default DDX path used by `dbe.c` when MI DBE is enabled; provides functional DBE without hardware-specific backend.
  - Maintains drawable aliasing so all DBE IDs for a window map to current back pixmap.
- **Risks / behavior caveats**:
  - `miDbeSwapBuffers` processes one window per call by design; correctness depends on caller loop contract (`ProcDbeSwapBuffers`).
  - Resize path (`miDbePositionWindow`) may destroy all DBE buffers on pixmap allocation failure; correctness-first but disruptive for clients.
  - Heavy copy/clear on swap/resize can be expensive on large windows.
- **Study notes**:
  - `XdbeUntouched` path preserves old front contents by temporary copy + pointer swap + resource re-alias.
  - Cleanup ownership intentionally centralized: when last ID removed, pixmaps are destroyed here.

---

### FILE: `sources/graphics/xserver/dbe/midbe.h`

- **Purpose**: Public header for users of MI DBE init path and DBE private/resource globals.
- **Important symbols/configuration**:
  - `miDbeInit(ScreenPtr, DbeScreenPrivPtr)`.
  - External private keys and convenience macros: `dbeScreenPrivKey`, `dbeWindowPrivKey`.
  - External resource types: `dbeDrawableResType`, `dbeWindowPrivResType`.
- **Dependencies**:
  - `privates.h` and compile-time `dix-config.h`.
- **Integration role**:
  - Connects extension init (`dbe.c`) with MI backend (`midbe.c`) and shared private key/resource type declarations.
- **Risks**:
  - Header relies on consistent include ordering for types (`ScreenPtr`, `DbeScreenPrivPtr`) from other server headers.
- **Study notes**:
  - Small but central for cross-file linkage; symbol ownership is split (declared here, defined in `dbe.c`).

