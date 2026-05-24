# Research: sources/graphics/xserver/hw/xfree86/ddc/interpret_edid.c

Source group: `group-022375-5bece463f9bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xfree86/ddc/DDC.HOWTO`
- **Purpose:** Historical driver-integration guide for adding DDC1/DDC2 monitor probing and EDID retrieval in XFree86/Xorg drivers.
- **Important symbols/config:** Documents required callbacks:
  - DDC1: `XXX_ddc1Read`, `XXX_ddc1SetSpeed` (or `vgaHWddc1SetSpeed`)
  - Probe entry points: `xf86DoEDID_DDC1(...)`, `xf86DoEDID_DDC2(...)`, `xf86PrintEDID(...)`
- **Dependencies:** `xf86DDC.h`; DDC2 additionally requires I2C (`xf86i2c.h`).
- **Integration role:** Advises calling DDC probing in `PreInit()` before mode processing so monitor capabilities can influence policy.
- **Risks:** DDC1 is slow/fragile and only supports one EDID 1.x block; DDC2 mode switch behavior can disable DDC1 until power cycle.
- **Study notes:** Confirms intended layering: transport read (DDC1/I2C) -> EDID parse -> optional print/use.

---

### `sources/graphics/xserver/hw/xfree86/ddc/ddc.c`
- **Purpose:** Core EDID acquisition over DDC1 and DDC2/I2C; exposes public probe APIs.
- **Important symbols/config:**
  - Options: `NoDDC`, `NoDDC1`, `NoDDC2`
  - Retry constant: `RETRIES = 4`
  - Public APIs: `xf86DoEDID_DDC1`, `xf86DoEEDID`, `xf86DoEDID_DDC2`
  - DDC1 path: `TestDDC1` -> `FetchEDID_DDC1` -> `GetEDID_DDC1` (+ checksum/header reordering)
  - DDC2 path: `DDC2Init`, `DDC2Read` with E-EDID segment handling (`0x60`)
- **Dependencies:** `xf86DDC.h`, Xorg option parsing/logging/signal APIs, xf86 I2C helpers (`xf86i2c` via header).
- **Integration role:** Hardware-facing data fetch layer; returns parsed monitor object via `xf86InterpretEDID/xf86InterpretEEDID`.
- **Risks:**
  - `reallocarray` result in `xf86DoEEDID` is not checked before reuse (possible NULL/lost pointer path).
  - Extension block reads during `complete` mode ignore per-block read failure (partial raw data may be parsed).
  - DDC1 decode relies on bitstream alignment heuristics (`find_start`/`find_header`), sensitive to noisy links.
- **Study notes:** Good example of protocol-specific recovery logic (segment pointer stop-bit hack, retries, checksum gating).

---

### `sources/graphics/xserver/hw/xfree86/ddc/ddcProperty.c`
- **Purpose:** Publishes raw EDID bytes as an X root-window property and attaches EDID to `Monitor` state.
- **Important symbols/config:**
  - Atom name: `XFree86_DDC_EDID1_RAWDATA`
  - Size logic: `edidSize()` includes extension sections when `EDID_COMPLETE_RAWDATA` flag is set.
  - Entry point: `xf86SetDDCproperties(...)`
- **Dependencies:** X server property internals (`property.h`, `propertyst.h`), atom/property APIs, xf86 monitor helpers.
- **Integration role:** Bridge from parsed/probed DDC data to server-visible property consumers and monitor config state.
- **Risks:** Assumes `pScrn->monitor->DDC` is valid when callback fires; lifecycle correctness depends on broader server init ordering.
- **Study notes:** Uses deferred root-property set during `xf86Initialising` via `RootWindowFinalizeCallback`.

---

### `sources/graphics/xserver/hw/xfree86/ddc/edid.h`
- **Purpose:** Central EDID schema header: byte offsets, parse macros, constants, and data structures (`xf86Monitor` ABI payload).
- **Important symbols/config:**
  - Core sizes: `EDID1_LEN=128`, `STD_TIMINGS=8`, `DET_TIMINGS=4`
  - Parsing macro set enabled by `_PARSE_EDID_`
  - Flags: `MONITOR_EDID_COMPLETE_RAWDATA` (alias `EDID_COMPLETE_RAWDATA`)
  - Extension tags/types: CEA/VTB/DisplayID/etc, HDMI OUI, CEA block structs
- **Dependencies:** X11 types (`Xmd.h`, `Xfuncproto.h`), used by both parser and printer.
- **Integration role:** Contract shared across acquisition (`ddc.c`), interpretation (`interpret_edid.c`), printing, and external SDK consumers.
- **Risks:**
  - Heavy macro parsing is powerful but brittle/readability-poor; side effects and implicit context (`c`, `v`) are easy to misuse.
  - ABI constraint comment indicates `xf86Monitor` layout is stability-sensitive.
- **Study notes:** Key file for understanding EDID bitfields and why parser code is macro-driven.

---

### `sources/graphics/xserver/hw/xfree86/ddc/interpret_edid.c`
- **Purpose:** Converts raw EDID/E-EDID bytes into structured `xf86Monitor`; provides detailed/CEA block iterators and HDMI detection helpers.
- **Important symbols/config:**
  - Entry points: `xf86InterpretEDID`, `xf86InterpretEEDID`
  - Iterators/helpers: `xf86ForEachDetailedBlock`, `xf86ForEachVideoBlock`, `xf86MonitorFindHDMIBlock`
  - Quirk handling: `handle_edid_quirks`, `encode_aspect_ratio`, `gtf_supported`
  - Version guard: `MAX_EDID_MINOR=4`, `validate_version()`
- **Dependencies:** `xf86DDC.h`/`edid.h` macros (`_PARSE_EDID_`), Xorg logging/util helpers.
- **Integration role:** Semantic decoding layer between transport reads and mode-selection policy in drivers.
- **Risks:**
  - `xf86InterpretEEDID` currently delegates to base parser and leaves extension parsing mostly unimplemented.
  - CEA traversal requires `EDID_COMPLETE_RAWDATA`; callers using non-complete reads may miss HDMI/vendor data.
  - Some quirks intentionally rewrite monitor-reported values (safer behavior but may diverge from raw EDID truth).
- **Study notes:** Iterator pattern is important: consumers should use traversal APIs instead of manually indexing raw extension bytes.

---

### `sources/graphics/xserver/hw/xfree86/ddc/meson.build`
- **Purpose:** Build wiring for DDC subsystem.
- **Important symbols/config:**
  - Static library target: `xorg_ddc`
  - Sources: `ddc.c`, `interpret_edid.c`, `print_edid.c`, `ddcProperty.c`
  - Installs SDK headers: `edid.h`, `xf86DDC.h` to `xorgsdkdir`
- **Dependencies:** `common_dep`, include dirs `inc`, `xorg_inc`, and `xorg_c_args`.
- **Integration role:** Makes DDC functionality linkable internally and exposes API headers to out-of-tree driver builds.
- **Risks:** Static lib composition means ABI/API drift in installed headers can impact external modules.
- **Study notes:** Confirms module boundary: acquisition, parse, print, and property export are one build unit.

---

### `sources/graphics/xserver/hw/xfree86/ddc/print_edid.c`
- **Purpose:** Human-readable logging of parsed EDID and raw hex dump.
- **Important symbols/config:**
  - Main API: `xf86PrintEDID(xf86MonPtr)`
  - Uses quirk pipeline: `xf86DDCDetectQuirks` + `xf86DetTimingApplyQuirks`
  - Handles EDID detailed blocks and CEA-derived detailed timings via `xf86ForEachDetailedBlock`
- **Dependencies:** `xf86DDC.h`, `edid.h`, Xorg logging APIs.
- **Integration role:** Diagnostics/observability layer for driver bring-up, bug reports, and monitor capability verification.
- **Risks:**
  - Logging-oriented sanity checks are permissive; malformed-but-parsed fields may still be printed as valid.
  - Output relies on mixed `xf86DrvMsg`/`xf86ErrorF`, which can complicate log parsing consistency.
- **Study notes:** Useful map from parsed struct fields to user-visible semantics (DPMS, color encoding, ranges, CVT, timings).

---

### `sources/graphics/xserver/hw/xfree86/ddc/xf86DDC.h`
- **Purpose:** Public DDC/EDID API surface for XFree86/Xorg drivers and related modules.
- **Important symbols/config:**
  - Probe APIs: `xf86DoEDID_DDC1`, `xf86DoEDID_DDC2`, `xf86DoEEDID`
  - Parse/print: `xf86InterpretEDID`, `xf86InterpretEEDID`, `xf86PrintEDID`
  - Property hook: `xf86SetDDCproperties`
  - Capability helpers: `xf86MonitorIsHDMI`, `gtf_supported`, block iterators
  - Quirk enum `ddc_quirk_t` and quirk-application APIs
- **Dependencies:** `edid.h`, `xf86i2c.h`, `xf86str.h`.
- **Integration role:** Contract tying transport probing, parsing, quirks, and downstream mode logic.
- **Risks:** Header includes legacy naming/comments and old flag aliasing; consumers must distinguish modern vs historical APIs/flags.
- **Study notes:** Start here for call graph entry points; then map into `ddc.c` (read) and `interpret_edid.c` (decode).

