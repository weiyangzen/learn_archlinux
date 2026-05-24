# Research: sources/graphics/xserver/xkb/xkbfmisc.c

Source group: `group-022535-d3a8a9ec165a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/xkb/xkbUtils.c`
- **Purpose:** Core XKB server-side utility layer for device lookup, keymap/action/state recomputation, map application, notification triggering, and deep keymap copy/apply between devices.
- **Important symbols/config:**
  - Device resolvers: `_XkbLookupAnyDevice`, `_XkbLookupKeyboard`, `_XkbLookupBellDevice`, `_XkbLookupLedDevice`, `_XkbLookupButtonDevice`.
  - Mod/action helpers: `XkbSetActionKeyMods`, `XkbMaskForVMask`.
  - Mapping update pipeline: `XkbUpdateKeyTypesFromCore` -> `XkbUpdateDescActions` -> `XkbUpdateActions` -> `XkbCheckSecondaryEffects`.
  - Core/XKB symbol bridge: `XkbGetCoreMap` (implements XKB protocol group-width redistribution behavior).
  - Runtime control/state: `XkbSetRepeatKeys`, `XkbDisableComputedAutoRepeats`, `XkbStateChangedFlags`, `XkbAdjustGroup`, `XkbComputeDerivedState`, `XkbEnableDisableControls`.
  - Keymap duplication/apply: `_XkbCopyClientMap/_ServerMap/_Names/_Compat/_Geom/_Indicators/_Controls`, `XkbCopyKeymap`, `XkbDeviceApplyKeymap`, `XkbCopyDeviceKeymap`.
  - Effective group/device merge: `XkbGetEffectiveGroup`, `XkbMergeLockedPtrBtns`.
- **Dependencies:** Tight coupling to DIX input device structures (`DeviceIntPtr`, feeds/controls), `xkbsrv.h` map/state APIs, geometry API (`xkbgeom.h`), and server notification/event machinery.
- **Integration role:** Central mutation point when core protocol requests (`ChangeKeyboardMapping`, modifier map changes) are translated into XKB-internal map/state changes and outward XKB notifications.
- **Risks:**
  - Very high memory-management complexity in `_XkbCopy*` and geometry copying; partial-failure paths can leave mixed old/new state (explicitly documented).
  - Several range/merge computations are easy to get wrong; e.g. `XkbUpdateDescActions` key-action range merge logic is non-obvious and worth targeted verification.
  - Repeated `gap`-based memset/copy patterns in map arrays are fragile and should be reviewed for indexing intent.
- **Study notes:** Trace one end-to-end path (`XkbApplyMappingChange`) with watchpoints on `changes.map.changed`/`changes.ctrls.changed_ctrls` to understand when indicator/state notifications fire.

## `sources/graphics/xserver/xkb/xkbfmisc.c`
- **Purpose:** Miscellaneous XKB helpers for keysym case classification, keymap-by-name text emission, key-name lookup, and component-mask translation between protocol namespaces.
- **Important symbols/config:**
  - `_XkbKSCheckCase`: script-aware upper/lower classification for Latin blocks.
  - `XkbWriteXKBKeymapForNames`: decides whether to emit inline section config vs include-by-name sections.
  - `XkbFindKeycodeByName`: direct and alias-aware keycode lookup.
  - `XkbConvertGetByNameComponents`: maps `XkbGBN_*` <-> `Xkm*` masks.
- **Dependencies:** Uses writer functions from `xkbout.c` (`XkbWriteXKBKeycodes`, `XkbWriteXKBKeyTypes`, etc.), Atom name helpers, and XKM/XKB mask constants.
- **Integration role:** Glue between “get/set by names” flows and concrete section writers; determines what components are complete vs need fallback names/defaults.
- **Risks:**
  - Function mutates `xkb->defined` during emission decision-making; callers must not assume it remains untouched.
  - Some default-section paths are explicitly unimplemented (stderr warnings), so fallback behavior is incomplete.
- **Study notes:** Good entry point for understanding section completeness rules (`XkmKeymapRequired`, `XkmSemanticsRequired`, `XkmLayoutRequired`).

## `sources/graphics/xserver/xkb/xkbgeom.h`
- **Purpose:** Server-side XKB geometry model and API contract (types, masks, add/alloc/free/compute function declarations).
- **Important symbols/config:**
  - Hierarchy structs: `XkbGeometryRec` -> sections/rows/keys, shapes/outlines/points, doodads, overlays, properties/colors/aliases.
  - Utility macros for index/pointer conversion (`XkbGeomColorIndex`, `XkbSet*` macros).
  - Reallocation policy enum: `XkbGeomClearance` (`NONE`, `EXCESS`, `ALL`).
  - Geometry mask bits (`XkbGeom*Mask`) and allocator/free function surface.
- **Dependencies:** `xkbstr.h` and Atom/XKB core types.
- **Integration role:** Shared schema used by geometry readers (`xkmread.c`), writers (`xkbout.c`), and deep-copy logic (`xkbUtils.c`).
- **Risks:**
  - Heavy pointer-index macros assume valid indices and contiguous backing arrays.
  - Multiple `num_*`/`sz_*` fields require strict invariants; mismatch can corrupt geometry operations.
- **Study notes:** Keep a quick mental map of ownership: many members are heap pointers whose lifetime is managed by `XkbFreeGeom*`/`XkbFreeGeometry`.

## `sources/graphics/xserver/xkb/xkbout.c`
- **Purpose:** Serializes in-memory `XkbDesc` data into XKB text format sections (keycodes/types/compat/symbols/geometry).
- **Important symbols/config:**
  - Section writers: `XkbWriteXKBKeycodes`, `XkbWriteXKBKeyTypes`, `XkbWriteXKBCompatMap`, `XkbWriteXKBSymbols`, `XkbWriteXKBGeometry`.
  - Formatting helpers: `WriteXKBVModDecl`, `WriteXKBAction`, `WriteXKBIndicatorMap`, geometry emitters (`WriteXKBOutline`, `WriteXKBDoodad`, `WriteXKBOverlay`, `WriteXKBSection`).
  - `showImplicit` toggles whether implicit/derived details are commented or omitted.
- **Dependencies:** Text conversion helpers from `xkbtext.c`, geometry API/types from `xkbgeom.h`, section indexing constants from XKM format headers.
- **Integration role:** Human-readable export path and include-fragment generation used by higher-level keymap writer logic.
- **Risks:**
  - Assumes map consistency (indices, pointer validity, naming completeness); malformed maps can yield invalid output or unsafe dereferences.
  - Emission choices (`simple` key form vs expanded groups/actions) can hide implicit behavior unless `showImplicit` is enabled.
- **Study notes:** Compare emitted symbols/actions with `XkbKeyNumGroups`, `XkbKeyGroupsWidth`, and `XkbKeyHasActions` to understand canonical text layout.

## `sources/graphics/xserver/xkb/xkbtext.c`
- **Purpose:** Converts XKB internal values (atoms, masks, actions, behaviors, geometry units) into textual forms for XKB/C/debug output.
- **Important symbols/config:**
  - Ring-buffer allocator: `tbGetBuffer`/`tbGetBufferString` (`NUM_BUFFER=8` rotating scratch buffers).
  - Key text APIs: `XkbAtomText`, `XkbVModMaskText`, `XkbModMaskText`, `XkbKeyNameText`, `XkbIMWhichStateMaskText`, `XkbControlsMaskText`.
  - Action/behavior serialization: `XkbActionText`, `XkbBehaviorText` plus per-action `Copy*Args` dispatch table.
  - Escaping/format: `XkbStringText`, `XkbGeomFPText`, `XkbIndentText`.
- **Dependencies:** Atom lookup (`NameForAtom`), XKB constants/types from `xkbstr.h`/`xkbsrv.h`, action bitfield macros.
- **Integration role:** Shared textual backend for `xkbout.c` and diagnostics; centralizes representation rules.
- **Risks:**
  - Static rotating buffers are not thread-safe/reentrant and are overwritten by subsequent text calls.
  - `TryCopyStr` truncation behavior can silently produce incomplete action strings when buffers fill.
- **Study notes:** When debugging odd output, check call chains for multiple formatter calls in one expression (buffer reuse hazards).

## `sources/graphics/xserver/xkb/xkmread.c`
- **Purpose:** Binary XKM reader: parses file TOC and section payloads into an `XkbDesc` (virtual mods, keycodes, types, compat, indicators, symbols, geometry).
- **Important symbols/config:**
  - Primitive readers: `XkmGetCARD8/16/32`, `XkmGetCountedString`, `XkmSkipPadding`, `XkmInsureSize`.
  - Section readers: `ReadXkmVirtualMods`, `ReadXkmKeycodes`, `ReadXkmKeyTypes`, `ReadXkmCompatMap`, `ReadXkmIndicators`, `ReadXkmSymbols`, `ReadXkmGeometry` (+ geometry sub-readers).
  - File orchestration: `XkmReadTOC`, `XkmReadFile`.
  - Defensive compat hack: skips known broken `XkbSA_XFree86Private` Any+AnyOfOrNone(All) interpret entries.
- **Dependencies:** XKM wire structs (`XKMformat.h`), XKB alloc/add APIs, atom intern (`MakeAtom` wrapper), geometry constructors from `xkbgeom.h`.
- **Integration role:** Import path from compiled keymap artifacts into server runtime structures.
- **Risks:**
  - Many partial-read/partial-alloc paths; failures can leave partially populated `xkb` with no rollback.
  - Direct wire-to-struct decoding means correctness depends on exact format assumptions and bounds checks.
  - Several indices from file data are trusted after limited validation (needs careful fuzz/robustness review).
- **Study notes:** `XkmReadFile`’s `need/want` mask handling is key for understanding incremental loading and why some sections may remain unresolved.

