# Research: sources/graphics/xserver/xkb/XKM_file_format.txt

Source group: `group-022532-c468798be340`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/xkb/README.compiled`
- **Purpose:** Documents runtime semantics of the compiled keymap directory used by X server/XKB tools.
- **Important config:** Default compiled map naming is `X<num>-default.xkm` (`<num>` = display number), enabling multiple servers on one host to share a directory.
- **Integration role:** Operational guidance for `xkbcomp`/server keymap load pipeline (temporary artifact location).
- **Risks:** Directory is explicitly non-durable; files may be overwritten/deleted by server/tools. Cross-host directory sharing is warned as unsafe unless server behavior is changed.
- **Study notes:** Treat this directory as cache/scratch, not persistence.

### `sources/graphics/xserver/xkb/XKBAlloc.c`
- **Purpose:** Alloc/free lifecycle management for top-level XKB structures: compat map, names, controls, indicators, full keyboard, and component-name bundles.
- **Important symbols:** `XkbAllocCompatMap`, `XkbFreeCompatMap`, `XkbAllocNames`, `XkbFreeNames`, `XkbAllocKeyboard`, `XkbFreeKeyboard`, `XkbFreeComponentNames`.
- **Dependencies:** `xkbsrv.h`, geometry helpers (`XkbFreeGeometry`), map free routines (`XkbFreeClientMap`, `XkbFreeServerMap`), X error/status values.
- **Integration role:** Core memory plumbing used by parse/load/update paths before/after keymap operations.
- **Risks:** Several `reallocarray` failure paths free old buffers then zero metadata; callers must tolerate data loss on allocation failure. Correct mask/freeMap usage is critical to avoid partial leaks.
- **Study notes:** Good entry point for ownership model of `XkbDescRec` subtrees.

### `sources/graphics/xserver/xkb/XKBGAlloc.c`
- **Purpose:** Allocation, append, resize, and deep-free logic for XKB geometry graph (properties, colors, shapes, sections, rows, keys, overlays, doodads, aliases).
- **Important symbols:** `_XkbFreeGeomLeafElems`, `_XkbFreeGeomNonLeafElems`, `XkbGeomRealloc`, `_XkbGeomAlloc`, `XkbAllocGeometry`, `XkbAddGeom*` family, `XkbFreeGeometry`.
- **Dependencies:** `xkbgeom.h` structs/types, libc memory/string ops.
- **Integration role:** Supports geometry section construction/parsing from XKM and runtime geometry mutation.
- **Risks:** Complex nested ownership; partial-allocation unwind paths can be fragile. Some add-paths return partially initialized objects if later allocation fails (caller must handle null/failure immediately).
- **Study notes:** Distinction between “leaf” vs “non-leaf” free helpers is key for understanding deep cleanup behavior.

### `sources/graphics/xserver/xkb/XKBMAlloc.c`
- **Purpose:** Alloc/free and resizing for client/server map data (types, keysyms, actions, modifiers, behaviors), including keycode range changes.
- **Important symbols:** `XkbAllocClientMap`, `XkbAllocServerMap`, `XkbResizeKeyType`, `XkbResizeKeySyms`, `XkbResizeKeyActions`, `XkbChangeKeycodeRange`, `XkbFreeClientMap`, `XkbFreeServerMap`.
- **Dependencies:** XKB macros from `xkbsrv.h` (`XkbKeyNumSyms`, `XkbKeySymsPtr`, etc.), legal keycode checks, `XkbChangesRec` tracking.
- **Integration role:** Fundamental for dynamic keymap edits and parser/loaders that need to expand or reshape symbol/action tables.
- **Risks:** Heavy in-place remapping and offset rewriting; high regression risk if width/group math is wrong. Allocation failure often invalidates old buffers by design.
- **Study notes:** `XkbResizeKeyType` is central and subtle; its comments explain resize strategy and key filtering logic.

### `sources/graphics/xserver/xkb/XKBMisc.c`
- **Purpose:** Higher-level XKB transformation logic: core→XKB symbol/type normalization, compat-interpret application, key type changes, virtual-mod propagation.
- **Important symbols:** `XkbKeyTypesForCoreSymbols`, `_XkbFindMatchingInterp`, `XkbApplyCompatMapToKey`, `XkbChangeTypesOfKey`, `XkbVirtualModsToReal`, `XkbApplyVirtualModChanges`.
- **Dependencies:** Compat map (`sym_interpret`), server/client maps, controls/indicators, action encoding helpers.
- **Integration role:** Connects declarative key definitions to executable runtime behavior (actions, vmod masks, repeat/locking behavior).
- **Risks:** Dense protocol-driven logic; incorrect interpretation matching or group replication can silently alter behavior. Change-tracking ranges must stay consistent for client notifications.
- **Study notes:** The stepwise comments in `XkbKeyTypesForCoreSymbols` map directly to protocol section semantics.

### `sources/graphics/xserver/xkb/XKM_file_format.txt`
- **Purpose:** Reverse-engineered description of XKM binary exchange format (version 15) between server and `xkbcomp`.
- **Important content:** Header/TOC (`XKMHeader`, `XKMSectionInfo`), per-section schemas (Types, CompatMap, Symbols, Indicators, KeyNames, Geometry, VirtualMods), variable-length action/doodad records.
- **Dependencies:** Tied to X server ABI and XKB protocol constants.
- **Integration role:** Documentation aid for readers of parser/writer code (`xkmread.c`, `xkbout.c`, load path).
- **Risks:** File explicitly warns it is incomplete/non-authoritative and derived from parser behavior.
- **Study notes:** Useful for debugging malformed `.xkm` and understanding section offsets/duplication of `XKMSectionInfo`.

### `sources/graphics/xserver/xkb/ddxBeep.c`
- **Purpose:** DDX-side implementation of AccessX/XKB audible feedback patterns using pitch/duration sequences and timers.
- **Important symbols/config:** Beep constants (`LOW_PITCH`, `SHORT_TONE`, etc.), atom names (`AX_FeatureOn`, `AX_SlowKeyReject`, ...), `_XkbDDXBeepExpire`, `XkbDDXAccessXBeep`.
- **Dependencies:** device keyboard feedback (`kbdfeed`), timer API (`TimerSet`), bell dispatch (`XkbHandleBell`, `BellProc`), `serverGeneration` atom init.
- **Integration role:** Turns XKB accessibility state transitions into user-audible cues.
- **Risks:** Behavior varies across DDX implementations (async vs blocking beeps); timing compensation attempts to handle this but could drift. `doesPitch` is static and simplistic.
- **Study notes:** Switch-case on `beepType` is the behavior matrix for Accessibility sound semantics.

### `sources/graphics/xserver/xkb/ddxCtrls.c`
- **Purpose:** DDX bridge for applying keyboard controls, especially autorepeat handling.
- **Important symbols:** `XkbDDXKeybdCtrlProc`, `XkbDDXUsesSoftRepeat` (always returns 1), `XkbDDXChangeControls`.
- **Dependencies:** `DeviceIntPtr`, keyboard feedback control callbacks.
- **Integration role:** Ensures XKB soft-repeat policy is reflected into device control programming.
- **Risks:** `XkbDDXUsesSoftRepeat` hardcoded true may be wrong for some backends; could suppress hardware repeat unexpectedly.
- **Study notes:** Minimal file; mostly policy shim around device `CtrlProc`.

### `sources/graphics/xserver/xkb/ddxKillSrv.c`
- **Purpose:** Stub for terminate-server action execution.
- **Important symbols:** `XkbDDXTerminateServer`.
- **Dependencies:** global `inputInfo.keyboard`, `GiveUp(1)`.
- **Integration role:** Action hook for `XkbSA_Terminate`.
- **Risks:** Current logic only calls `GiveUp(1)` when `dev != inputInfo.keyboard`; condition is counterintuitive and worth verifying against intended security/ownership semantics.
- **Study notes:** Tiny but high-impact path due to server termination side effect.

### `sources/graphics/xserver/xkb/ddxLEDs.c`
- **Purpose:** Applies indicator (LED) state changes to the right feedback class.
- **Important symbols:** `XkbDDXUpdateIndicators`, `XkbDDXUpdateDeviceIndicators`.
- **Dependencies:** `KbdFeedback`/`LedFeedback` control procs, `XkbSrvLedInfoRec`.
- **Integration role:** Device-facing endpoint for indicator map/state changes from XKB core.
- **Risks:** Assumes callback pointers are valid; some branches guard (`kf && kf->CtrlProc`), base path calls directly via `dev->kbdfeed->CtrlProc`.
- **Study notes:** Understand `sli->class` dispatch when tracing LED update bugs.

### `sources/graphics/xserver/xkb/ddxLoad.c`
- **Purpose:** End-to-end keymap compile/load pipeline: generate xkbcomp input, run `xkbcomp`, read compiled `.xkm`, resolve rules (RMLVO), and fallback to defaults.
- **Important symbols/config:** `OutputDirectory`, `RunXkbComp`, `LoadXKM`, `XkbDDXLoadKeymapByNames`, `XkbDDXNamesFromRules`, `XkbCompileKeymap`, `XkbCompileKeymapFromString`; uses `XKM_OUTPUT_DIR`, `XkbBaseDirectory`, `XkbBinDirectory`.
- **Dependencies:** filesystem/process APIs (`Popen/Pclose`, temp dirs), XKM parser (`XkmReadFile`), rule engine (`XkbRF_*`), component free helpers.
- **Integration role:** Main runtime entry for provisioning keyboard maps for devices.
- **Risks:** External tool invocation and temp-file handling are failure-prone; output dir permissions are critical. Deletes compiled file after load (ephemeral cache behavior).
- **Study notes:** Good map of how RMLVO transforms into concrete KcCGST components and compiled binary load.

### `sources/graphics/xserver/xkb/ddxPrivate.c`
- **Purpose:** Stub handler for private XKB actions.
- **Important symbols:** `XkbDDXPrivate` returns `0`.
- **Dependencies:** minimal (`xkbsrv.h`, device/key/action types).
- **Integration role:** Placeholder hook for backend-specific private action support.
- **Risks:** No-op means private actions are effectively unsupported here.
- **Study notes:** Included via stub library; behavior likely overridden in platform-specific DDX variants.

### `sources/graphics/xserver/xkb/ddxVT.c`
- **Purpose:** Stub handler for VT/screen switch action.
- **Important symbols:** `XkbDDXSwitchScreen` returns `1`.
- **Dependencies:** basic XKB action signature types.
- **Integration role:** Default success-returning placeholder for `XkbSA_SwitchScreen` path.
- **Risks:** Returning success without side effect may mislead higher layers into thinking switch occurred.
- **Study notes:** Another stub intended for replacement in full DDX implementations.

### `sources/graphics/xserver/xkb/maprules.c`
- **Purpose:** Parser and evaluator for XKB rules files; maps model/layout/variant/options to keymap component names.
- **Important symbols:** line tokenizer (`GetInputLine`), mapping setup (`SetUpRemap`), rule/group parse (`CheckLine`), matcher (`XkbRF_CheckApplyRule`), substitution (`XkbRF_SubstituteVars`), public API (`XkbRF_LoadRules`, `XkbRF_GetComponents`, `XkbRF_Free`).
- **Dependencies:** XKB rules structs (`XkbRF_*`), string/token helpers, dynamic arrays.
- **Integration role:** Core of RMLVO→KcCGST resolution used by `ddxLoad.c`.
- **Risks:** Custom parser supports comments/continuations/`!` directives; malformed files can silently drop lines. Manual memory management across many strdup/concat paths.
- **Study notes:** Rule application phases (`Normal`, `Append`, `Option`) and pending wildcard matches explain many real-world rules outcomes.

### `sources/graphics/xserver/xkb/meson.build`
- **Purpose:** Build definition for XKB server-side static libraries.
- **Important config:** `libxserver_xkb` compiles main implementation files; `libxserver_xkb_stubs` compiles stub handlers (`ddxKillSrv.c`, `ddxPrivate.c`, `ddxVT.c`).
- **Dependencies:** `inc` include dirs and `common_dep`.
- **Integration role:** Encodes which sources are part of full XKB core vs optional/stub DDX hooks.
- **Risks:** Misplacing files between main/stubs libraries can change runtime behavior (real action vs no-op).
- **Study notes:** Useful dependency map for navigating source responsibilities quickly.

### `sources/graphics/xserver/xkb/xkb-procs.h`
- **Purpose:** Declares XKB protocol request handlers and swapped dispatcher entrypoints.
- **Important symbols:** `ProcXkb*` handlers (state, map, names, geometry, indicators, device info, debugging) and `SProcXkbDispatch`.
- **Dependencies:** X server client dispatch infrastructure (`ClientPtr`).
- **Integration role:** Public internal interface between request decode/dispatch tables and XKB implementation modules.
- **Risks:** Prototype/header drift can break dispatcher linkage or request ABI expectations.
- **Study notes:** Fast index of XKB protocol surface exposed to clients.

