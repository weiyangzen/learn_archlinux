# Research: sources/graphics/xserver/hw/xfree86/shadowfb/sfbmodule.c

Source group: `group-022409-3fea9ddb01fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xfree86/shadowfb/meson.build`
- **Purpose:** Builds `shadowfb` as an Xorg loadable module and installs its public header for SDK consumers.
- **Important build symbols/config:**
  - `shared_module('shadowfb', ['shadowfb.c', 'sfbmodule.c'], ...)`
  - Uses shared include sets: `inc`, `xorg_inc`
  - Compile flags: `xorg_c_args`
  - Links to server core: `link_with: xorg_server`
  - Installs module to `module_dir`
  - Installs API header `shadowfb.h` to `xorgsdkdir`
- **Dependencies:** `common_dep` plus Xorg server internal library (`xorg_server`).
- **Integration role:** Packaging glue that makes shadow framebuffer hooks available both as runtime module and as header-level API for drivers/modules.
- **Risks:** Build/link fragility if ABI or include paths change in Xorg core; header install location implies downstream API coupling.
- **Study notes:** This file confirms `shadowfb` is intended as reusable infra, not just private static code.

---

### `sources/graphics/xserver/hw/xfree86/shadowfb/sfbmodule.c`
- **Purpose:** Declares module metadata entrypoint (`shadowfbModuleData`) for Xorg module loader.
- **Important symbols/config:**
  - `XF86ModuleVersionInfo VersRec` with:
    - `modname = "shadowfb"`
    - semantic version `1.0.0`
    - ABI class/version: `ABI_CLASS_ANSIC`, `ABI_ANSIC_VERSION`
    - server version: `XORG_VERSION_CURRENT`
  - Exported loader symbol: `_X_EXPORT XF86ModuleData shadowfbModuleData`
- **Dependencies:** `xf86Module.h` and build-time macros (`MODULEVENDORSTRING`, `MODINFOSTRING*`, version macros).
- **Integration role:** Required module-identification shim so Xorg can discover/validate/load `shadowfb`.
- **Risks:** ABI/version mismatch can prevent module load; otherwise intentionally minimal.
- **Study notes:** No runtime logic here; all behavior is in `shadowfb.c`.

---

### `sources/graphics/xserver/hw/xfree86/shadowfb/shadowfb.c`
- **Purpose:** Implements shadow framebuffer damage-listener plumbing that triggers driver callbacks on modified regions (pre-op and/or post-op).
- **Important symbols/config:**
  - Private state: `ShadowScreenRec` (`pScrn`, callbacks, wrapped `CloseScreen`/`CreateWindow`)
  - Per-screen private key: `ShadowScreenKeyRec`
  - Public init APIs:
    - `ShadowFBInit(ScreenPtr, RefreshAreaFuncPtr)` (post-only compatibility API)
    - `ShadowFBInit2(ScreenPtr, pre, post)` (full API)
  - Hooks:
    - Replaces `pScreen->CloseScreen` with `ShadowCloseScreen`
    - Replaces `pScreen->CreateWindow` with `ShadowCreateRootWindow` (one-time root setup)
  - Damage callbacks:
    - `shadowfbReportPre` / `shadowfbReportPost`
    - Uses `DamageReportRawRegion`; post path sets `DamageSetReportAfterOp(..., TRUE)`
  - Gating: skips refresh if `!pScrn->vtSema` (inactive VT).
- **Dependencies:** Core Xserver internals (`scrnintstr.h`, `windowstr.h`, etc.), XFree86 interfaces (`xf86*`), and damage extension API (`DamageCreate`, `DamageRegister`, `DamageSetReportAfterOp`).
- **Integration role:** Middle layer between Xserver drawing damage and driver-specific shadow-to-hardware update routines; enables efficient dirty-rect synchronization.
- **Risks:**
  - Callback assumptions: `preRefresh`/`postRefresh` must handle raw rectangle arrays safely.
  - Lifecycle coupling: relies on root-window creation timing and damage listener cleanup semantics.
  - Threading/reentrancy not explicit (typical Xorg single-thread assumptions).
  - `ShadowFBInit2` requires at least one callback; invalid use returns `FALSE`.
- **Study notes:**
  - Design intentionally avoids emptying damage regions for performance (documented in comments).
  - Pre/post split supports operations needing staging before and after framebuffer writes.
  - Wrapping `CreateWindow` only for root is a targeted hook point minimizing overhead.

---

### `sources/graphics/xserver/hw/xfree86/shadowfb/shadowfb.h`
- **Purpose:** Public API contract for initializing shadowfb callback behavior.
- **Important symbols/config:**
  - Callback type: `typedef void (*RefreshAreaFuncPtr)(ScrnInfoPtr, int, BoxPtr);`
  - Exported APIs:
    - `ShadowFBInit(ScreenPtr, RefreshAreaFuncPtr)`
    - `ShadowFBInit2(ScreenPtr, RefreshAreaFuncPtr pre, RefreshAreaFuncPtr post)`
- **Dependencies:** `xf86str.h` for `ScrnInfoPtr` and related Xorg types.
- **Integration role:** Driver-facing interface; drivers pass refresh handlers to receive dirty-rect notifications.
- **Risks:** API surface is narrow but low-level; misuse of rectangle count/pointer can cause memory errors in consumers.
- **Study notes:** `ShadowFBInit2` is the preferred superset API; `ShadowFBInit` is compatibility shorthand for post-refresh only.

