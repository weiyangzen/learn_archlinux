# Research: sources/graphics/xserver/hw/xfree86/os-support/shared/platform_noop.c

Source group: `group-022403-9adfff79d69e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/VTsw_noop.c`
- **Purpose:** Stub VT-switch implementation for OS targets without virtual terminal support.
- **Important symbols/config:** `xf86VTSwitchPending()`/`xf86VTSwitchAway()` always `FALSE`; `xf86VTSwitchTo()`/`xf86VTActivate()` always `TRUE`.
- **Dependencies:** `xf86.h`, `xf86Priv.h`, `xf86_OSlib.h`, X11 `Bool`.
- **Integration role:** Satisfies shared VT API so higher layers can link regardless of platform VT capability.
- **Risks:** Callers may treat `TRUE` from activate/switch-to as real success even though no VT operation occurred.
- **Study notes:** Compare against real backend (`VTsw_usl.c`) to see intended state transitions/signaling.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/VTsw_usl.c`
- **Purpose:** Real VT-switch handler for USL-style ioctl platforms (historically several SysV-like OSes; now mainly Linux path per comment).
- **Important symbols/config:** `xf86VTRequest()` signal handler sets `xf86Info.vtRequestsPending`; `xf86VTSwitchAway()` uses `ioctl(VT_RELDISP,1)`; `xf86VTSwitchTo()` uses `ioctl(VT_RELDISP,VT_ACKACQ)`; optional `VT_ACTIVATE`.
- **Dependencies:** Global `xf86Info` (console FD + pending flag), `OsSignal`, VT ioctl constants from OS headers.
- **Integration role:** Bridges signal-driven VT events and server VT ownership transitions.
- **Risks:** Signal handler only flips shared state; race/synchronization expectations are implicit. Failure paths are boolean-only with no detailed error propagation.
- **Study notes:** Track who installs VT signal and when `xf86Info.consoleFd` is valid.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/agp_noop.c`
- **Purpose:** Stub AGP GART API for platforms lacking AGP support.
- **Important symbols/config:** All operations fail/empty (`Supported` false, alloc `-1`, info `NULL`).
- **Dependencies:** AGP-facing types like `AgpInfoPtr` from Xorg OS-private headers.
- **Integration role:** Keeps driver-side AGP call sites compilable; capability probing should disable AGP paths.
- **Risks:** If caller forgets to gate on support/probe, behavior degrades silently to repeated failures.
- **Study notes:** Review call sites for robust fallback to PCI/UMA/non-AGP mapping paths.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/drm_platform.c`
- **Purpose:** Platform-bus DRM device discovery/hotplug support (guarded by `XSERVER_PLATFORM_BUS`), including logind FD handling.
- **Important symbols/config:** `get_drm_info()` (open/take fd, `drmGetVersion`, add platform device), `xf86PlatformDeviceProbe/Reprobe`, `NewGPUDeviceRequest`, `DeleteGPUDeviceRequest`, bus-id matching in `xf86PlatformDeviceCheckBusID`.
- **Dependencies:** `libdrm` (`drmGetVersion`), systemd-logind helpers, platform bus globals (`xf86_num_platform_devices`, `xf86_platform_devices`), hotplug helpers, VT ownership (`xf86VTOwner()`).
- **Integration role:** Main path for dynamic GPU add/remove and deferred probing when VT is not owned.
- **Risks:** Mixed ownership/lifetime between `attribs`, device arrays, and delayed probe flow is error-prone; return type mismatch pattern (`Bool ret` compared to `-1`) is a maintainability smell.
- **Study notes:** Follow add/remove invariants around `config_odev_free_attributes()`, unowned-device flag, and driver attach/detach ordering.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/ioperm_noop.c`
- **Purpose:** Stub I/O permission control for platforms where explicit port permission toggling is unnecessary.
- **Important symbols/config:** `xf86EnableIO()` always `TRUE`; `xf86DisableIO()` no-op.
- **Dependencies:** Minimal shared xf86 headers.
- **Integration role:** Normalizes API for low-level IO gating without platform-specific privilege code.
- **Risks:** Hardware drivers assuming real privilege transition may get false confidence.
- **Study notes:** Confirm platform selection ensures this only builds where implicit permission model is valid.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/kmod_noop.c`
- **Purpose:** Stub kernel-module loader.
- **Important symbols/config:** `xf86LoadKernelModule()` ignores pathname and returns `0` (documented as failure).
- **Dependencies:** `xf86_OSproc.h`.
- **Integration role:** Disables runtime module loading path on unsupported platforms.
- **Risks:** Upstream caller must not treat `0` as success in this API.
- **Study notes:** Verify convention of success/failure return values at all call sites.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/platform_noop.c`
- **Purpose:** No-op implementation of platform-bus hotplug API when platform backend is absent (still behind `XSERVER_PLATFORM_BUS`).
- **Important symbols/config:** Bus-ID check returns `FALSE`; probe/reprobe/new/delete callbacks empty.
- **Dependencies:** Platform bus/public hotplug headers for symbol compatibility.
- **Integration role:** Link-time placeholder parallel to `drm_platform.c`.
- **Risks:** Silent dropping of hotplug events if this backend is selected unexpectedly.
- **Study notes:** Build-system selection between noop and real platform backend is critical.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/pm_noop.c`
- **Purpose:** Stub power-management OS hook layer.
- **Important symbols/config:** `xf86OSPMOpen()` returns `NULL` (`PMClose` function pointer type).
- **Dependencies:** `os.h`, xf86 private OS headers.
- **Integration role:** Indicates no PM callback provider for this platform.
- **Risks:** PM-capable code must null-check returned close hook before use.
- **Study notes:** Locate PM initialization sequence to confirm graceful no-PM behavior.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/posix_tty.c`
- **Purpose:** POSIX serial/TTY utility layer (open/configure/read/write/poll/flush/modem control) used by xf86 input/device paths.
- **Important symbols/config:** `xf86OpenSerial`, `xf86SetSerial`, `xf86SetSerialSpeed`, `xf86WaitForInput`, modem bit translators (`xf2osState`, `os2xfState`), option keys like `Device`, `BaudRate`, `StopBits`, `DataBits`, `Parity`, `FlowControl`, `Vmin/Vtime`.
- **Dependencies:** `termios`, `fcntl`, `ioctl` modem flags (`TIOCM*`), `xserver_poll`, xf86 option parsing helpers.
- **Integration role:** Shared abstraction for serial-based devices with uniform option semantics across UNIX-like OSes.
- **Risks:** Many platform `#ifdef`s; unsupported options may hard-fail (`ClearRTS` path), and logging/debug paths can assume positive read/write lengths.
- **Study notes:** Audit edge cases around non-tty FDs, error returns from `tcgetattr/tcsetattr`, and modem-bit macro variability.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/sigio.c`
- **Purpose:** Installs/removes SIGIO-driven async input callbacks; multiplexes readiness via poll because SIGIO lacks fd identity.
- **Important symbols/config:** Handler registry `xf86SigIOFuncs`, dynamic `pollfd` list, `xf86InstallSIGIOHandler`, `xf86RemoveSIGIOHandler`, signal handler `xf86SIGIO`, cap `MAX_FUNCS` (`MAXDEVICES + 1` fallback 16).
- **Dependencies:** POSIX signals, `fcntl(O_ASYNC/F_SETOWN)`, optional STREAMS `I_SETSIG`, `xserver_poll`, global `inSignalContext`.
- **Integration role:** Core async notification plumbing for input/DRM descriptors on platforms using SIGIO.
- **Risks:** Signal-context work includes polling and callback invocation; correctness depends on callback safety and careful errno preservation.
- **Study notes:** Check threading/signal-mask expectations (`block_sigio/release_sigio`) and limits when device count approaches `MAX_FUNCS`.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/sigiostubs.c`
- **Purpose:** Stub SIGIO API when async signal I/O backend is unavailable.
- **Important symbols/config:** `xf86InstallSIGIOHandler`/`xf86RemoveSIGIOHandler` always return `0`.
- **Dependencies:** Shared xf86 headers only.
- **Integration role:** Compile-time fallback preserving ABI.
- **Risks:** Features expecting async callbacks must have polling fallback, otherwise input latency or non-functionality.
- **Study notes:** Identify runtime fallback path used when install returns failure.

### `sources/graphics/xserver/hw/xfree86/os-support/shared/vidmem.c`
- **Purpose:** Common entry point for video-memory subsystem initialization.
- **Important symbols/config:** Static `VidMemInfo vidMemInfo`; `xf86InitVidMem()` lazy-inits then calls platform hook `xf86OSInitVidMem(&vidMemInfo)`.
- **Dependencies:** `VidMemInfo`/OS-private video memory APIs from `xf86OSpriv.h`, plus core server headers.
- **Integration role:** One-time bridge from shared layer to OS-specific mmap/vidmem policy.
- **Risks:** Not visibly synchronized; assumes single-threaded init ordering.
- **Study notes:** Follow where `vidMemInfo.initialised` is set (likely in OS hook) and how failures are reported/handled.

