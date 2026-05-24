# Research: sources/graphics/xserver/hw/xfree86/os-support/linux/systemd-logind.c

Source group: `group-022399-90ac5757924b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/linux.h`
- **Purpose:** Linux-specific tiny interface header for VT handling used by other OS-support units.
- **Important symbols/config:** `linux_parse_vt_settings(int may_fail)`, `linux_get_keeptty(void)`.
- **Dependencies:** None beyond include guards; implemented in `lnx_init.c`.
- **Integration role:** Lets non-`lnx_init.c` code query/trigger Linux VT/`-keeptty` state parsing without exposing internals.
- **Risks:** Very thin contract; behavior details (side effects, one-time parse) are implicit and must be learned from implementation.
- **Study notes:** Read this together with `systemd-logind.c` (calls both APIs) and `lnx_init.c` for actual semantics.

## FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/lnx_acpi.c`
- **Purpose:** ACPI power/video event backend via `acpid` UNIX socket.
- **Important symbols/config:** `ACPI_SOCKET` (`/var/run/acpid.socket`), notify constants (`0x80..0x89`), `lnxACPIOpen`, `lnxCloseACPI`, `lnxACPIGetEventFromOs`, reopen timer (`ACPI_REOPEN_DELAY=1000` ms), global `ACPIihPtr`.
- **Dependencies:** Xorg PM callback hooks (`xf86PMGetEventFromOs`, `xf86PMConfirmEventToOs`), handler API (`xf86AddGeneralHandler`), timer API (`TimerSet`), UNIX sockets.
- **Integration role:** Preferred PM source when enabled; maps selected ACPI video notifications to `XF86_APM_CAPABILITY_CHANGED`.
- **Risks:** Parser handles only first event per read and has FIXME on interrupted/multi-event reads; fixed line buffer (`80`) may truncate unexpected input; reconnect loop depends on timer retries.
- **Study notes:** Trace through `xf86OSPMOpen()` in `lnx_apm.c` to see ACPI-vs-APM selection and fallback behavior.

## FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/lnx_agp.c`
- **Purpose:** AGP GART abstraction layer for Linux/*BSD kernel AGP interfaces.
- **Important symbols/config:** `AGP_DEVICE` (`/dev/agpgart`), `AGP_PAGE_SIZE=4096`, version floor (`0.99`), globals `gartFd`, `acquiredScreen`, `initDone`; APIs `xf86AcquireGART`, `xf86AllocateGARTMemory`, bind/unbind/deallocate.
- **Dependencies:** Kernel AGP ioctls (`AGPIOC_INFO/ACQUIRE/RELEASE/ALLOCATE/BIND/UNBIND/DEALLOCATE`), Xorg logging/types (`AgpInfo`).
- **Integration role:** Driver-facing memory aperture management for legacy AGP accelerators.
- **Risks:** Global singleton state across screens, explicit comment notes missing refcount model; behavior divergence Linux vs BSD on release semantics; legacy path likely lightly tested on modern systems.
- **Study notes:** Follow callers in DDX drivers using `xf86*GART*` APIs to understand ownership discipline (`acquiredScreen` must match).

## FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/lnx_apm.c`
- **Purpose:** Power-management backend selector plus APM implementation (with ACPI preference when enabled).
- **Important symbols/config:** Compile gates `HAVE_ACPI`/`HAVE_APM`; `xf86OSPMOpen`; APM endpoints `APM_PROC`/`APM_DEVICE`; event map table `LinuxToXF86[]`; `lnxPMGetEventFromOs` and `lnxPMConfirmEventToOs`.
- **Dependencies:** Linux APM headers/ioctls (`APM_IOC_STANDBY`, `APM_IOC_SUSPEND`), Xorg PM handler hooks.
- **Integration role:** Installs OS PM event read/confirm callbacks and event fd handler; ACPI attempted first unless explicitly disabled.
- **Risks:** APM path includes known semantic uncertainty (comment about `EBUSY` handling); APM is obsolete on many systems; dual-backend behavior depends on build flags and runtime disable flag.
- **Study notes:** Inspect `xf86acpiDisableFlag` origin and PM event consumers to verify expected suspend/resume flow.

## FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/lnx_bell.c`
- **Purpose:** Implements terminal bell via Linux console tone ioctl.
- **Important symbols/config:** `xf86OSRingBell(int loudness, int pitch, int duration)`, `KDMKTONE`, PIT base `1193190`.
- **Dependencies:** `xf86Info.consoleFd` from console init; Linux `kd.h`.
- **Integration role:** OS-specific bell primitive used by server bell logic when running on VT console.
- **Risks:** No ioctl error handling/logging; behavior is no-op without console fd/pitch/loudness; console-only mechanism.
- **Study notes:** Pair with `lnx_init.c` to understand when `consoleFd` is valid.

## FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/lnx_init.c`
- **Purpose:** Core Linux VT/console lifecycle management, argument parsing, and tty mode transitions.
- **Important symbols/config:** Globals `KeepTty`, `activeVT`, `tty_attr`, `tty_mode`; APIs `linux_parse_vt_settings`, `linux_get_keeptty`, `xf86OpenConsole`, `xf86CloseConsole`, `xf86ProcessArgument`, `xf86UseMsg`; args `vtXX`, `-keeptty`, `-masterfd`.
- **Dependencies:** Linux VT/KD ioctls (`VT_ACTIVATE`, `VT_WAITACTIVE`, `VT_SETMODE`, `KDSETMODE`, `KDSKBMODE`), termios, process/session APIs (`setpgid`, `setsid`), global `xf86Info`.
- **Integration role:** Establishes server ownership of VT, switches graphics/text modes, installs VT signal handling, restores state on exit; also exposes parsed VT/keeptty state for logind gate logic.
- **Risks:** Complex state machine with many privileged ioctls and partial-failure branches; restoration correctness is critical; auto-`KeepTty` heuristic depends on stdio device inspection; `-masterfd` blocked for setuid/setgid for safety.
- **Study notes:** High-value file for control-flow tracing across startup/shutdown generations and interaction with logind/DRM master handling.

## FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/lnx_kmod.c`
- **Purpose:** Helper to load kernel modules through `modprobe`.
- **Important symbols/config:** `xf86LoadKernelModule(const char *modName)`, `MODPROBE_PATH_FILE` (`/proc/sys/kernel/modprobe`), fallback `/sbin/modprobe`.
- **Dependencies:** `fork`/`execl`/`waitpid`, `setreuid(0,0)`, environment `PATH=/sbin`.
- **Integration role:** Used by graphics stack startup paths (historically DRI/DRM) to request kernel module availability.
- **Risks:** Elevation attempt may fail; stdout/stderr not captured into X log (explicitly noted); retry loop for `waitpid` is heuristic; assumes modprobe path readability/executability.
- **Study notes:** Confirm modern call sites and whether this path is bypassed by udev/kmod policies in current deployments.

## FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/lnx_video.c`
- **Purpose:** Linux video-memory/I/O permission OS layer.
- **Important symbols/config:** `xf86OSInitVidMem` (marks initialized), `xf86EnableIO`/`xf86DisableIO`, global `ExtendedEnabled`; arch-specific `hwEnableIO/hwDisableIO`.
- **Dependencies:** Arch-dependent low-level APIs: `ioperm`, `iopl`, IA64/PowerPC special handling, `/dev/mem` + `mmap`, `/proc/ioports` parsing.
- **Integration role:** Grants/revokes direct hardware I/O access needed by legacy drivers; includes safety step to deny keyboard/timer port access on x86.
- **Risks:** Highly privileged and architecture-fragile code; `/proc/ioports` string parsing is brittle; failures can block device access or create security/stability issues.
- **Study notes:** Review with current driver model usage (many modern paths rely less on raw port I/O due to KMS/DRM).

## FILE: `sources/graphics/xserver/hw/xfree86/os-support/linux/systemd-logind.c`
- **Purpose:** systemd-logind session/device mediation over D-Bus (device fd leasing, pause/resume, session control).
- **Important symbols/config:** `systemd_logind_info` (`conn`, `session`, `active`, `vt_active`); APIs `systemd_logind_take_fd/release_fd`, `systemd_logind_drop_master`, `systemd_logind_vtenter`, `systemd_logind_init/fini`; D-Bus methods/signals (`TakeControl`, `TakeDevice`, `ReleaseDevice`, `PauseDevice`, `ResumeDevice`, `PauseDeviceComplete`).
- **Dependencies:** `libdbus`, Xorg dbus-core hook framework, platform bus/device structures, input device list and VT entry helpers, `linux_parse_vt_settings`/`linux_get_keeptty`.
- **Integration role:** Central policy path when running with logind: acquires device fds from logind, coordinates VT/device pause-resume ordering, updates shared input fds, and releases control on shutdown.
- **Risks:** Synchronous blocking D-Bus calls across many paths; subtle ordering/race handling around VT and DRM pause/resume; shared input-node fd refcounting is manual; strict init gate disables logind unless `-keeptty` conditions are met on seat0+TTY.
- **Study notes:** Key file for understanding modern rootless/session-managed Xorg behavior; trace interactions with `xf86Events.c`, platform device flags (`XF86_PDEV_PAUSED`), and input reprobe flow.

