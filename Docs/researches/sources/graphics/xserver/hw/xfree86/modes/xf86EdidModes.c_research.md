# Research: sources/graphics/xserver/hw/xfree86/modes/xf86EdidModes.c

Source group: `group-022393-183166e4fe40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xfree86/modes/meson.build`
- **Purpose:** Defines the `xorg_modes` static library build unit for XFree86 mode/CRTC infrastructure and installs public SDK headers.
- **Important symbols/configuration:** `srcs_xorg_modes`; conditional `if build_dga` adds `xf86DiDGA.c`; `dependencies: [ common_dep, libxcvt_dep ]`; installs `xf86Crtc.h`, `xf86Modes.h`, `xf86RandR12.h` into `xorgsdkdir`.
- **Dependencies:** Internal include dirs (`inc`, `xorg_inc`), common xserver deps, and `libxcvt` for CVT timing generation.
- **Integration role:** Central build glue tying together mode validation, EDID conversion, RandR CRTC/output orchestration, rotation/cursor, and optional DGA.
- **Risks:** Feature skew when `build_dga` differs across builds; ABI/header install must stay aligned with implementation changes.
- **Study notes:** Track this first when adding/removing mode-stack files or public CRTC/modes APIs.

---

### `sources/graphics/xserver/hw/xfree86/modes/xf86Crtc.c`
- **Purpose:** Core runtime for CRTC/output lifecycle, initial mode selection, mode setting, DPMS, EDID/tile property exposure, and compatibility bridging to legacy single-output paths.
- **Important symbols/configuration:**  
  `xf86CrtcConfigInit`, `xf86CrtcCreate/Destroy`, `xf86OutputCreate/Destroy`, `xf86CrtcSetModeTransform`, `xf86InitialConfiguration`, `xf86SetDesiredModes`, `xf86ProbeOutputModes`, `xf86SetScrnInfoModes`, `xf86DPMSSet`, `xf86DisableUnusedFunctions`; options like `PreferredMode`, `ZoomModes`, `Position`, `RightOf`, `Primary`, `NoOutputInitialSize`.
- **Dependencies:** RandR 1.2/1.3 (`RRCrtc`, `RROutput`, provider/lease APIs), EDID/DDC helpers, mode helpers from `xf86Modes.*`, rotation subsystem, cursor subsystem, optional XV/DGA paths.
- **Integration role:** Acts as the orchestrator between driver hooks (`xf86CrtcFuncsRec` / `xf86OutputFuncsRec`) and xserver core objects (`ScrnInfo`, `Screen`, RandR resources). Most startup and runtime modeset policy lives here.
- **Risks:**  
  Complex heuristics for initial configuration can regress edge multi-monitor setups.  
  Leased outputs/CRTCs add conditional bypass paths that are easy to mishandle.  
  Several fallback/default branches mean behavior differs for GPU screens vs normal screens.  
  There is at least one suspicious dimension mix-up in `xf86DefaultScreenLimits` (`VDisplay` compared/assigned via `crtc_width`) worth targeted review.
- **Study notes:** Read in order: config init/create APIs -> probe/validate pipeline -> initial targeting heuristics (`Userpref`, `RightOf`, `Preferred`, `Aspect`, `Fallback`) -> mode application/cleanup paths -> RandR property helpers (EDID/TILE).

---

### `sources/graphics/xserver/hw/xfree86/modes/xf86Crtc.h`
- **Purpose:** Public ABI header defining CRTC/output/provider/lease structs, driver callback contracts, config structure, and exported helper APIs.
- **Important symbols/configuration:**  
  `xf86CrtcFuncsRec`, `xf86OutputFuncsRec`, `xf86ProviderFuncsRec`, `xf86CrtcConfigRec`; ABI/version markers (`XF86_CRTC_VERSION`, `XF86_OUTPUT_VERSION`, `XF86_LEASE_VERSION`); transform flags (`xf86DriverTransforms`); connector/status enums; inline compat helpers (`xf86CompatOutput`, `xf86CompatCrtc`).
- **Dependencies:** `randrstr.h`, `xf86Modes.h`, cursor/DDC/I2C/picture/damage headers; compile-time gates via `RANDR_*`, `XFreeXDGA`, `XV`.
- **Integration role:** Contract boundary between common mode code and hardware drivers; changing fields/callback semantics affects driver compatibility.
- **Risks:** ABI drift risk is high; many conditionally-compiled fields/function pointers can cause subtle mismatches if feature macros differ across components.
- **Study notes:** Treat as authoritative interface map before reading driver-specific code; verify callback requirements (`dpms`, `mode_fixup`, `mode_set`, cursor hooks, optional `set_mode_major`).

---

### `sources/graphics/xserver/hw/xfree86/modes/xf86Cursors.c`
- **Purpose:** Implements CRTC-aware hardware cursor pipeline, including rotation/reflection handling, ARGB/2-color conversion, multi-CRTC positioning, and cursor visibility control.
- **Important symbols/configuration:**  
  Rotation helpers (`xf86_crtc_rotate_coord*`), bit packing helpers (`cursor_bitpos`, `get_bit`, `set_bit`), driver compatibility wrappers (`*_check` fallback), init/fini (`xf86_cursors_init`, `xf86_cursors_fini`), global show/hide and per-CRTC operations.
- **Dependencies:** CRTC config/state, cursor core (`xf86CursorInfoRec`, `xf86InitCursor`), input cursor objects, render/rotation flags, driver transform flags (`XF86DriverTransformCursorImage/Position`).
- **Integration role:** Bridges generic cursor framework with per-CRTC hardware hooks; respects screen transforms and driver-owned transform responsibilities.
- **Risks:** Cursor bit-order/interleave handling is flag-heavy and easy to break on uncommon hardware formats; transformed multi-CRTC positioning has many coordinate-space conversions.
- **Study notes:** Validate in three paths: monochrome cursor load, ARGB cursor load, rotated/reflected position updates. Pay attention to fallback behavior when driver supports only one cursor format.

---

### `sources/graphics/xserver/hw/xfree86/modes/xf86DiDGA.c`
- **Purpose:** Optional DGA integration layer over CRTC/mode lists.
- **Important symbols/configuration:** `_xf86_di_dga_init_internal`, `_xf86_di_dga_reinit_internal`, mode translation `xf86_dga_get_modes`, DGA function table `xf86_dga_funcs`.
- **Dependencies:** DGA server APIs (`DGAInit`, `DGAReInitModes`), `scrn->modes` circular list, `xf86SwitchMode`, `AdjustFrame`.
- **Integration role:** Exposes current mode set as DGA modes and reinitializes when mode lists change.
- **Risks:** Public wrappers (`xf86DiDGAInit`, `xf86DiDGAReInit`) are stubs returning `TRUE`; real behavior is via internal functions, so call-site expectations must match this design.
- **Study notes:** Confirm whether downstream code uses internal vs exported wrappers; mode list circularity assumptions are critical.

---

### `sources/graphics/xserver/hw/xfree86/modes/xf86EdidModes.c`
- **Purpose:** Converts parsed EDID into X mode lists, applies monitor quirks, and fills monitor sync/range metadata.
- **Important symbols/configuration:**  
  Quirk detection/mapping (`xf86DDCDetectQuirks`, `ddc_quirks[]`), detailed timing conversion (`DDCModeFromDetailedTiming`), established/DMT/CVT/CEA mode extraction, preferred-mode policy (`xf86DDCSetPreferredRefresh`), monitor population (`xf86EdidMonitorSet`).
- **Dependencies:** EDID parser structures/callback walkers (`xf86ForEachDetailedBlock`, `xf86ForEachVideoBlock`), mode utilities (`xf86ModesAdd`, `xf86PruneDuplicateModes`, CVT/GTF/DMT helpers).
- **Integration role:** Feeds `xf86ProbeOutputModes` with EDID-derived candidate timings and monitor limits; key for correct auto-detection.
- **Risks:** Static quirk table can lag real hardware; interlace and HDTV normalization hacks are necessarily heuristic; incorrect quirk application can prefer wrong modes.
- **Study notes:** Follow data flow: EDID blocks -> quirk-adjusted timing conversion -> merged mode pool -> duplicate prune -> monitor range/max clock extraction.

---

### `sources/graphics/xserver/hw/xfree86/modes/xf86Modes.c`
- **Purpose:** Shared mode math, copying/comparison, validation, pruning, list management, and CVT generation glue.
- **Important symbols/configuration:**  
  `xf86ModeHSync/VRefresh/Width/Height/Bandwidth`; mode lifecycle (`xf86DuplicateMode`, `xf86DeleteMode` consumers, `xf86SaveModeContents`); validators (`xf86ValidateModes*`); pruning (`xf86PruneInvalidModes`, `xf86PruneDuplicateModes`); config/default mode loaders; `xf86CVTMode` via `libxcvt`.
- **Dependencies:** `libxcvt`, xserver config parser structures, global default mode tables (`xf86DefaultModes`, `xf86NumDefaultModes`), logging/status strings.
- **Integration role:** Core utility layer used by CRTC policy and EDID pipelines; centralizes rejection reasons and modeline handling.
- **Risks:** Mixed linear/circular mode-list handling requires care (`xf86ValidateModesSize` and prune paths include circular break checks); incorrect status setting order can hide root-cause rejections.
- **Study notes:** Good entry points for testing are validator functions since they encode most policy constraints.

---

### `sources/graphics/xserver/hw/xfree86/modes/xf86Modes.h`
- **Purpose:** Public declarations for mode utilities, validation APIs, EDID-mode APIs, and CVT/GTF generation hooks.
- **Important symbols/configuration:** Exported prototypes for `xf86Mode*`, `xf86ValidateModes*`, `xf86Prune*`, `xf86Get*Modes`, `xf86DDCApplyQuirks`.
- **Dependencies:** Pulls core server and parser headers (`xf86.h`, `edid.h`, `xf86Parser.h`) and is consumed by CRTC, EDID, and driver code.
- **Integration role:** Defines the callable API surface for all mode-list construction and filtering logic.
- **Risks:** Header/API stability matters for out-of-tree drivers; declaration drift from `xf86Modes.c` would break linkage/ABI expectations.
- **Study notes:** Use with `xf86Crtc.h` as the minimal interface pair for understanding mode selection and programming end-to-end.

