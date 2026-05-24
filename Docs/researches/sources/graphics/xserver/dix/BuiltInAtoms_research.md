# Research: sources/graphics/xserver/dix/BuiltInAtoms

Source group: `group-022340-133469b5fc27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/dix/.gitignore`
- **Purpose**: Local build-artifact ignore rule for the `dix` subtree.
- **Key config/symbols**: Ignores `dix.O` only.
- **Dependencies/role**: Used by Git tooling; no runtime impact.
- **Risks**: Minimal. If build output naming changes, stale artifacts may become tracked.
- **Study notes**: Confirms this directory historically produced a monolithic object artifact.

### FILE: `sources/graphics/xserver/dix/BuiltInAtoms`
- **Purpose**: Canonical atom definition source used to generate `include/XAtom.h` and `dix/initatoms.c`; these generated files must not be edited directly.
- **Important symbols/configuration**:
  - Strict file format: atom names in column 1, line ends with mandatory `@`.
  - Atom order is protocol-significant; reordering/changing implies server minor version compatibility impact.
  - Defines protocol namespaces (property names/types, selections, font properties, etc.).
- **Dependencies/integration**:
  - Feeds compile-time generation of predefined atom constants (`XA_*`) and string table initialization.
  - Consumed by atom initialization path checked in `atom.c` (`lastAtom == XA_LAST_PREDEFINED` invariant).
- **Risks**:
  - Format violations can break code generation.
  - Silent ABI/protocol behavior shifts if order changes.
  - Comments are explicitly noted as potentially outdated versus protocol docs.
- **Study notes**:
  - Includes historical ICCCM-style atoms (`WM_*`, `CUT_BUFFER*`, `RGB_*`, font metadata atoms), useful for understanding legacy client/window-manager interop.

### FILE: `sources/graphics/xserver/dix/atom.c`
- **Purpose**: Runtime atom table implementation (name ↔ atom ID), including initialization, validation, lookup, and teardown.
- **Important symbols/configuration**:
  - `NodeRec` BST node with `fingerPrint`, `string`, `Atom a`.
  - Globals: `atomRoot`, `nodeTable` (ID-indexed), `lastAtom`, `tableLength`.
  - `InitialTableSize = 256`.
  - `MakeAtom()` handles lookup/create; predefined atoms reuse static strings, dynamic atoms use `strndup`.
  - `InitAtoms()` calls `MakePredeclaredAtoms()` and verifies `XA_LAST_PREDEFINED`.
- **Dependencies/integration**:
  - Depends on generated predeclared atom set (`MakePredeclaredAtoms`, `XA_LAST_PREDEFINED`).
  - Uses DIX alloc helpers (`xallocarray`, `reallocarray`), fatal path via `FatalError`.
  - Core service for property/event/protocol atom resolution throughout server.
- **Risks**:
  - Unbalanced BST worst-case lookup cost.
  - Correctness depends on strict predefined atom count/order matching generated sources.
  - Manual memory ownership split (predefined vs dynamic strings) is delicate.
- **Study notes**:
  - Fingerprint-first compare is a speed heuristic; full lexical compare resolves collisions.
  - `NameForAtom()` is O(1) via `nodeTable` once atom ID is known.

### FILE: `sources/graphics/xserver/dix/closestr.h`
- **Purpose**: Defines closure/state structs used across asynchronous or multi-step DIX operations (fonts/text rendering paths).
- **Important symbols/configuration**:
  - `OFclosureRec` for OpenFont workflow.
  - `LFWIclosureRec`, `LFclosureRec`, and `LFWIstateRec` for `ListFonts`/`ListFontsWithInfo`.
  - `PTclosureRec` and `ITclosureRec` for PolyText/ImageText request execution context.
  - `XLFDMAXFONTNAMELEN = 256`.
- **Dependencies/integration**:
  - Pulls in client/drawable/GC/font path types from `closure.h`, `gcstruct.h`, `dix.h`, `Xproto.h`.
  - Used as cross-callback state carriers between request parsing and font backend operations.
- **Risks**:
  - Several raw pointers + saved-state fields imply lifetime/ownership sensitivity.
  - Fixed-size font pattern buffer (`pattern[256]`) requires upstream length discipline.
- **Study notes**:
  - Good map of legacy DIX font/text pipeline phases and what state each phase needs.

### FILE: `sources/graphics/xserver/dix/colormap.c`
- **Purpose**: Core colormap lifecycle and color allocation logic for all visual classes (Static/Gray/Pseudo/True/Direct), including per-client ownership tracking.
- **Important symbols/configuration**:
  - Channel constants: `REDMAP`, `GREENMAP`, `BLUEMAP`, `PSEUDOMAP`.
  - Sentinel refcounts: `AllocPrivate (-1)`, `AllocTemporary (-2)`.
  - Key APIs: `CreateColormap`, `FreeColormap`, `AllocColor`, `AllocColorCells`, `AllocColorPlanes`, `FreeColors`, `StoreColors`, `QueryColors`.
  - Internal alloc helpers: `AllocDirect`, `AllocPseudo`, `AllocCP`, `AllocShared`, `FreeCo`.
  - Pixel-mask helpers/macros: `NUMRED/GREEN/BLUE`, `RGBMASK`, `ALPHAMASK`, `GetNextBitsOrBreak`.
- **Dependencies/integration**:
  - Integrates with screen hooks: `CreateColormap`, `DestroyColormap`, `StoreColors`, `ResolveColor`, install/uninstall notifications.
  - Uses resource DB (`AddResource`, `FreeResource`, fake client cmap-entry tracking) and XACE access hooks.
  - Sends `ColormapNotify` events to affected windows.
- **Risks**:
  - High algorithmic complexity and many edge cases around refcount/shared-cell semantics.
  - Extensive manual memory/realloc paths increase leak/partial-failure risk.
  - Mask/plane combinatorics in `AllocCP` can be slow for large maps/non-contiguous masks.
  - Behavior differs substantially by visual class; regressions are easy when changing shared code.
- **Study notes**:
  - Understand invariants first (`refcnt`, `fShared`, client pixel lists).
  - Follow one path end-to-end (e.g., `AllocColor` + `FreeColors`) per visual class before modifying.
  - `ResizeVisualArray` includes ABI-compat repair logic for reallocated visual arrays.

### FILE: `sources/graphics/xserver/dix/cursor.c`
- **Purpose**: Cursor object creation, sharing, realization across screens/devices, reference management, and destruction.
- **Important symbols/configuration**:
  - `GlyphShare` cache for reusable glyph-based `CursorBits`.
  - Global `cursorSerial` for cursor serial numbers.
  - Key APIs: `AllocARGBCursor`, `AllocGlyphCursor`, `CreateRootCursor`, `FreeCursor`, `RefCursor/UnrefCursor`.
  - `CheckForEmptyMask()` detects fully transparent/empty cursors.
- **Dependencies/integration**:
  - Uses font subsystem (`OpenFont`, glyph extraction), screen cursor hooks (`RealizeCursor`/`UnrealizeCursor`), input device list, and XACE resource checks.
  - Cursor resources integrate with server resource table and per-screen cursor realization state.
- **Risks**:
  - Complex rollback in `RealizeCursorAllScreens()` on partial failure.
  - Shared glyph-bits lifetime is subtle (`bits->refcnt`, `sharedGlyphs`, `CloseFont` on final release).
  - ARGB pre-multiplication fix-up mutates incoming pixel data based on heuristic detection.
- **Study notes**:
  - Distinguish cursor object refcount vs shared `CursorBits` refcount.
  - Root cursor bootstrap path (`CreateRootCursor`) is critical for server startup behavior.

### FILE: `sources/graphics/xserver/dix/devices.c`
- **Purpose**: Central DIX input-device management: creation, activation, enable/disable, hierarchy attach/pairing, class setup, protocol request handlers, and teardown.
- **Important symbols/configuration**:
  - Device lifecycle: `AddInputDevice` → `ActivateDevice` → `EnableDevice` / `DisableDevice` → `RemoveDevice` / `CloseDownDevices`.
  - Core virtual devices: `InitCoreDevices`, `CorePointerProc`, `CoreKeyboardProc`.
  - XI properties: `XI_PROP_ENABLED`, `XI_PROP_TRANSFORM` with `DeviceSetProperty`.
  - Hierarchy helpers: `AttachDevice`, `GetMaster`, `GetPairedDevice`, `AllocDevicePair`.
  - Class init/free APIs: button, valuator, touch, gesture, focus, feedback classes.
  - Acceleration schemes via `pointerAccelerationScheme`.
- **Dependencies/integration**:
  - Heavy integration with XI/XI2, XKB, event pipeline (`mieqProcessDeviceEvent`), sprite/cursor subsystems, sync idle timers, security hooks (XACE), and resource/client state.
  - Implements many core protocol requests (`ProcGet/Set*Mapping`, keyboard/pointer controls, bell, motion history, keymap).
- **Risks**:
  - Concurrency/ordering sensitivity (`input_lock`, enable/disable ordering, master/slave dependencies).
  - Many cross-subsystem side effects on attach/detach and device removal.
  - Partial-failure cleanup paths are long; easy to leak state or leave inconsistent hierarchy.
- **Study notes**:
  - Track master/slave/floating semantics first; many routines branch on these.
  - Follow one lifecycle trace for a device hotplug and one for shutdown to understand invariants.
  - `RecalculateMasterButtons` and class-change event emission are key for client-visible consistency.

