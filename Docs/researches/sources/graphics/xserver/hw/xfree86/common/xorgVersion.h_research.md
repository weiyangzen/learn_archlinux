# Research: sources/graphics/xserver/hw/xfree86/common/xorgVersion.h

Source group: `group-022374-3d47923a7d64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xfree86/common/xf86xvmc.h`

- **Purpose**
  - Public DDX-facing interface for XvMC (X-Video Motion Compensation) adaptors in XFree86/Xorg.
  - Defines driver callback contracts and adaptor/surface metadata used by DIX ↔ driver integration.

- **Important symbols / configuration**
  - `XF86MCImageIDList`: list of Xv image IDs usable as subpictures.
  - `XF86MCSurfaceInfoRec`: per-surface-type capabilities (`surface_type_id`, size limits, `mc_type`, `flags`, compatible subpictures).
  - Callback typedefs:
    - `xf86XvMCCreateContextProcPtr` / `DestroyContext`
    - `xf86XvMCCreateSurfaceProcPtr` / `DestroySurface`
    - `xf86XvMCCreateSubpictureProcPtr` / `DestroySubpicture`
  - `XF86MCAdaptorRec`: top-level adaptor descriptor with arrays of surfaces/subpictures plus callbacks.
  - API entry points: `xf86XvMCScreenInit`, `xf86XvMCCreateAdaptorRec`, `xf86XvMCDestroyAdaptorRec`.
  - Notable lifetime rule: adaptor data is **not copied** by screen init; caller-owned structures must persist for server lifetime.

- **Dependencies**
  - `xvmcext.h`, `xf86xv.h` for XvMC/Xv core types (`XvMCContextPtr`, `XF86ImagePtr`, `ScrnInfoPtr`, etc.).

- **Integration role**
  - Driver fills adaptor records and registers them through `xf86XvMCScreenInit`.
  - DIX initializes most object fields; driver fills/owns `driver_priv` and optional return payload (`num_priv`, `CARD32 **priv`).

- **Risks**
  - Lifetime/memory mistakes around non-copied adaptor structures.
  - Mis-sized `num_priv` payloads or non-dynamic allocation can break client handoff/freeing.
  - Non-unique `surface_type_id` per port can cause capability collisions.
  - Legacy field `color_description` marked unused; avoid relying on it.

- **Study notes**
  - Trace where `xf86XvMCScreenInit` consumes adaptor arrays to understand runtime ownership.
  - Verify how `flags`, `mc_type`, and subpicture compatibility map to protocol-visible capabilities.

---

### `sources/graphics/xserver/hw/xfree86/common/xf86xvpriv.h`

- **Purpose**
  - Internal/private DDX structures for XVideo (Xv) handling in xf86 layer.
  - Captures wrapped screen hooks, adaptor private function table, and per-port/window state.

- **Important symbols / configuration**
  - `DevPrivateKey XF86XvScreenKey`: screen-private key registration anchor.
  - `XF86XVScreenRec`: saved/wrapped screen and VT/mode hooks (`DestroyWindow`, `ClipNotify`, `EnterVT`, `LeaveVT`, `ModeSet`, `CloseScreen`, etc.).
  - `XvAdaptorRecPrivate`: function pointer table for video operations (`PutVideo`, `PutImage`, `StopVideo`, attribute getters/setters, etc.) plus `flags`.
  - `XvPortRecPrivate`: active port state (drawable, clip regions, geometry, on/off state, driver private union).
  - `XF86XVWindowRec`: linked-list node connecting windows to port records.

- **Dependencies**
  - `xf86xv.h` for Xv function/type definitions.
  - `privates.h` for X server private-key/private-storage mechanisms.

- **Integration role**
  - Provides storage and dispatch backbone for xf86 Xv implementation:
    - screen-level wrapping/unwrapping of core hooks,
    - adaptor op dispatch,
    - per-port clipping/compositing/geometry tracking.

- **Risks**
  - Hook chaining errors (forgetting to call wrapped original funcs) can break window/screen behavior.
  - Region ownership (`clientClip`, `ckeyFilled`, `pCompositeClip`, `FreeCompositeClip`) is leak/UAF-prone.
  - State desync in geometry/`clipChanged`/`isOn` can cause rendering artifacts or stale overlays.

- **Study notes**
  - Follow callsites that allocate/free `XvPortRecPrivate` and region fields.
  - Audit VT enter/leave and mode-set transitions for video restart correctness.

---

### `sources/graphics/xserver/hw/xfree86/common/xisb.c`

- **Purpose**
  - Implements `XISBuffer`: buffered serial I/O helper for XInput drivers using serial devices.
  - Provides controlled read blocking semantics and optional byte-level tracing.

- **Important symbols / configuration**
  - `XisbNew(fd, size)`: allocates buffer/state; initializes `current=1`, `end=0` to force initial read.
  - `XisbRead`: refills internal buffer via `xf86ReadSerial`; returns:
    - byte value `0..255` on success,
    - `-1` timeout/no data,
    - `-2` read error.
  - `XisbWrite`: passthrough to `xf86WriteSerial` with optional trace output.
  - `XisbTrace`: enable/disable debug logging.
  - `XisbBlockDuration`:
    - `-1` means caller asserts fd ready; next call skips pre-select then auto-resets to `0`,
    - `>=0` uses `xf86WaitForInput(fd, duration)` before read.

- **Dependencies**
  - Xorg OS/input utility APIs: `xf86WaitForInput`, `xf86ReadSerial`, `xf86WriteSerial`.
  - Core includes: `misc.h`, `xf86.h`, `xf86_OSproc.h`, `xf86Xinput.h`, and local `xisb.h`.

- **Integration role**
  - Shared utility layer for serial-based input drivers; centralizes buffering and avoids repeated syscall/boilerplate in drivers.

- **Risks**
  - Ambiguous negative return contract (timeout vs error) requires strict caller handling.
  - Trace path logs raw bytes/characters; potential log noise or data leakage in verbose builds.
  - No explicit thread-safety; concurrent access to one `XISBuffer` would race.
  - Large `size` passed to allocator/read path can increase memory or latency impact.

- **Study notes**
  - Check all callers interpret `-1` vs `-2` consistently.
  - Verify event loop paths set `block_duration=-1` only when fd readiness is guaranteed.

---

### `sources/graphics/xserver/hw/xfree86/common/xisb.h`

- **Purpose**
  - Public header for `XISBuffer` serial buffer abstraction used by input drivers.

- **Important symbols / configuration**
  - `struct _XISBuffer` fields:
    - fd/tracing/blocking policy (`fd`, `trace`, `block_duration`),
    - buffer cursoring (`current`, `end`, `buffer_size`, `buf`).
  - Exported API declarations:
    - `XisbNew`, `XisbFree`, `XisbRead`, `XisbWrite`, `XisbTrace`, `XisbBlockDuration`.

- **Dependencies**
  - `unistd.h` for `ssize_t`.
  - `_X_EXPORT` visibility macro expected from broader Xorg headers/build environment.

- **Integration role**
  - Contract boundary consumed by serial input drivers; pairs with `xisb.c` implementation.

- **Risks**
  - Consumers may misuse struct internals directly (not opaque), increasing coupling.
  - API does not encode errno-style detail; callers must rely on coarse negative codes from implementation.

- **Study notes**
  - Prefer treating `XISBuffer` as logical opaque despite exposed struct to reduce cross-module fragility.
  - Review whether any drivers directly poke fields beyond official helper calls.

---

### `sources/graphics/xserver/hw/xfree86/common/xorgHelper.c`

- **Purpose**
  - Tiny helper translation unit exporting server version query function for loadable components.

- **Important symbols / configuration**
  - `xorgGetVersion(void) -> CARD32`: returns `XORG_VERSION_CURRENT`.

- **Dependencies**
  - Includes many server headers (`os.h`, `xf86Priv.h`, `loaderProcs.h`, etc.) plus `xorgVersion.h`.
  - Effective dependency is the compile-time macro `XORG_VERSION_CURRENT`.

- **Integration role**
  - Runtime-accessible helper allowing modules/plugins to query the server version in numeric encoded form.

- **Risks**
  - Minimal logic; main risk is ABI expectation mismatch if consumers decode version differently.

- **Study notes**
  - Identify callsites in loader/module code to confirm how compatibility checks are enforced.

---

### `sources/graphics/xserver/hw/xfree86/common/xorgVersion.h`

- **Purpose**
  - Version encoding/decoding macro definitions for Xorg server numeric versioning.

- **Important symbols / configuration**
  - Compile guard requires `XORG_VERSION_CURRENT` predefinition (`#error` if absent).
  - `XORG_VERSION_NUMERIC(major,minor,patch,snap,dummy)` encodes to integer.
  - Decode macros:
    - `XORG_GET_MAJOR_VERSION`
    - `XORG_GET_MINOR_VERSION`
    - `XORG_GET_PATCH_VERSION`
    - `XORG_GET_SNAP_VERSION`
  - Convenience macros for current build: `XORG_VERSION_MAJOR/MINOR/PATCH/SNAP`.

- **Dependencies**
  - Pure preprocessor layer; depends on build system/header chain providing `XORG_VERSION_CURRENT`.

- **Integration role**
  - Shared canonical format for version comparisons across server and modules.

- **Risks**
  - Numeric packing assumptions (digit ranges) must remain stable; overflow or malformed inputs can misreport fields.
  - Macro includes an unused `dummy` parameter, which may confuse readers but preserves historical call signatures.

- **Study notes**
  - Confirm where `XORG_VERSION_CURRENT` is defined in this tree/build config.
  - When auditing compatibility logic, check integer comparisons use this exact encoding scheme.

