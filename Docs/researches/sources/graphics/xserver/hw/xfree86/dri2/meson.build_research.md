# Research: sources/graphics/xserver/hw/xfree86/dri2/meson.build

Source group: `group-022379-4fcc876b7296`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xfree86/dri2/dri2.c`

- **Purpose:** Core DRI2 server-side state machine for drawables/screens/clients: buffer lifecycle, swap scheduling/completion, MSC/SBC waits, throttling, PRIME/offload handling, and DDX callback dispatch.
- **Important symbols/configuration:** `DRI2DrawableRec` (per-drawable swap/buffer state), `DRI2ScreenRec` (per-screen DDX callback table), private keys (`dri2ScreenPrivateKey`, `dri2WindowPrivateKey`, `dri2PixmapPrivateKey`, `dri2ClientPrivateKey`), resource type `dri2DrawableRes`, globals `dri2_major/dri2_minor`, `prime_id_allocate_bitmask`.
- **Dependencies:** Xorg core internals (devPrivates, resources, client sleep/wake, drawable/window/pixmap types), region/damage APIs, screen hooks (`ConfigNotify`, `SetWindowPixmap`, `ReplaceScanoutPixmap`), optional `libdrm` and PCI driver map (`pci_id_driver_map.h`).
- **Integration role:** This is the implementation behind `dri2.h` API, called by `dri2ext.c` request handlers and by DDX-provided callbacks in `DRI2InfoRec` (`CreateBuffer*`, `ScheduleSwap`, `GetMSC`, `AuthMagic*`, etc.).
- **Risks:** Complex lifetime/resource coupling (drawable refs + fake IDs + private teardown) is UAF/leak-prone; explicit comment notes driver-name leak in old probing path; PRIME path adds fragile cross-screen pixmap ownership; error paths in buffer allocation/teardown are intricate; global PRIME-ID allocator is process-global state.
- **Study notes:** Trace end-to-end flows: `DRI2CreateDrawable2` → `do_get_buffers` → `DRI2SwapBuffers`/`DRI2SwapComplete` and wake paths (`WAKE_SWAP/MSC/SBC`). Verify behavior differences between legacy callbacks and v9 `*2` callbacks. Check why `DRI2Version()` returns fixed `1.2` while protocol query reply uses negotiated `dri2_minor`.

---

### FILE: `sources/graphics/xserver/hw/xfree86/dri2/dri2.h`

- **Purpose:** Public DRI2 DDX-facing API/ABI contract: buffer structs, callback typedefs, `DRI2InfoRec` capability table, exported entry points.
- **Important symbols/configuration:** `DRI2BufferRec`, `DRI2SwapEventPtr`, callback families (`ScheduleSwap`, `GetMSC`, `ScheduleWaitMSC`, `AuthMagic/AuthMagic2`, `CreateBuffer2/CopyRegion2`, `GetParam`), `DRI2INFOREC_VERSION 9`.
- **Dependencies:** X server types (`ClientPtr`, `DrawablePtr`, `ScreenPtr`, `RegionPtr`), DRI2 protocol token header `dri2tokens.h`.
- **Integration role:** DDX drivers populate `DRI2InfoRec` and call `DRI2ScreenInit`; extension code and core code use these function pointers as the hardware/driver abstraction boundary.
- **Risks:** Versioned struct extension pattern is ABI-sensitive; partial callback population must match `version`; semantics differ between legacy and newer auth/buffer APIs; incorrect callback contracts can break blocking/wakeup guarantees.
- **Study notes:** Useful as authoritative contract when auditing a DDX driver’s DRI2 implementation; map each provided callback to the corresponding call site in `dri2.c`.

---

### FILE: `sources/graphics/xserver/hw/xfree86/dri2/dri2ext.c`

- **Purpose:** X11 protocol front-end for DRI2 extension: request decoding/validation, local-client policy enforcement, marshaling replies/events, dispatch to core `dri2.c`.
- **Important symbols/configuration:** `ProcDRI2*` handlers, `validDrawable`, event emission (`DRI2InvalidateBuffersEvent`, `DRI2SwapEvent`), dispatcher split (`ProcDRI2Dispatch` vs `SProcDRI2Dispatch`), extension init via `AddExtension`, `DRI2EventBase`.
- **Dependencies:** DRI2 protocol headers (`dri2proto.h`), X server request/reply/event machinery, XFixes region validation (`VERIFY_REGION`), `protocol-versions.h`, and exported `dri2.h` API.
- **Integration role:** Security/transport boundary between untrusted client requests and trusted DRI2 core logic; handles byte-order paths and request-size checks before invoking backend.
- **Risks:** `ProcDRI2DestroyDrawable` is intentionally no-op beyond access check (surprising, easy to misread during debugging); `ProcDRI2Connect` fail path writes zero-length strings after failed connect (pointer state relies on zero-length behavior); throttling paths alter request sequencing (`ResetCurrentRequest`, `sequence--`) and are sensitive to restart/async edge cases.
- **Study notes:** For protocol debugging, start at `ProcDRI2Dispatch` switch and follow one opcode path to the matching `dri2.c` function; pay attention to local-only restriction (`!client->local`) and swapped-client behavior.

---

### FILE: `sources/graphics/xserver/hw/xfree86/dri2/dri2int.h`

- **Purpose:** Minimal internal header exposing only `DRI2ModuleSetup()` for internal module wiring.
- **Important symbols/configuration:** `extern Bool DRI2ModuleSetup(void);`
- **Dependencies:** Relies on surrounding DRI2 compilation unit; no standalone types/constants defined here.
- **Integration role:** Bridge used by extension init (`dri2ext.c`) to create the DRI2 resource type before serving requests.
- **Risks:** Very low by itself; correctness depends entirely on implementation in `dri2.c`.
- **Study notes:** Treat as internal linkage seam, not public API surface.

---

### FILE: `sources/graphics/xserver/hw/xfree86/dri2/meson.build`

- **Purpose:** Build/install definition for DRI2 server component.
- **Important symbols/configuration:** Static library target `xorg_dri2` from `dri2.c` and `dri2ext.c`; dependencies `common_dep`, `libdrm_dep`; exports SDK header install of `dri2.h` to `xorgsdkdir`.
- **Dependencies:** Meson project variables `inc`, `xorg_inc`, `xorg_c_args`; `libdrm_dep` indicates optional/auth/probe code expectations in source.
- **Integration role:** Produces linkable DRI2 unit for Xorg build and installs public header for DDX/module consumers.
- **Risks:** Static library linkage means feature availability is compile-time; header install exposes ABI that must stay compatible with DDX consumers.
- **Study notes:** When tracking DRI2 feature regressions, confirm build flags/deps first (especially `libdrm_dep`) before diving into runtime logic.

