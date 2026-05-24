# Research: sources/gaming/proton/docs/DEBUGGING-WINDOWS.md

Source group: `group-017919-18e8bee9529a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/docs/CONTROLLERS.md`
- Purpose: Explains Proton’s controller-input architecture across Windows APIs (`dinput`, `xinput`, `winmm`, `hid`, `rawinput`) and Linux backends.
- Important symbols/configuration: Conceptual mapping only; key components are `winebus.sys`, `SDL2`, `hidraw`, Linux input events, and Steam virtual controller behavior.
- Dependencies: Wine input stack (`winebus.sys`), SDL2 controller mapping, kernel device interfaces (`hidraw`, event devices), Steam Input virtual devices.
- Integration role: Defines why Proton exposes multiple controller paths simultaneously and when it emulates Xbox/XInput vs preserves native device identity (e.g., DualShock-specific game support).
- Risks: HID emulation fidelity issues (especially Xbox compatibility HID), distro `hidraw` permission gaps (udev rules), duplicate/multi-path device visibility causing game-side confusion.
- Study notes: Treat this as the canonical model for debugging controller mismatch reports; verify whether a title is reading `xinput` only or direct HID/raw paths before changing mappings.

## `sources/gaming/proton/docs/DEBUGGING-LINUX.md`
- Purpose: Practical Linux-side debugging workflow for Proton/Wine developers, including symbolized builds, attach flows, and runtime-container shell access.
- Important symbols/configuration: `PROTON_WAIT_ATTACH=1`, `PROTON_LOG=1`, `STEAM_COMPAT_LAUNCHER_SERVICE=proton`, `PRESSURE_VESSEL_SHELL=instead`, `set follow-fork-mode child`.
- Dependencies: Steam Runtime / pressure-vessel, GDB (optionally Wine-patched fork + Python support), Proton debug beta (`debug - unstripped`), Wine helper scripts (`gdbunwind.py`, `gdbinit.py`).
- Integration role: Provides operational procedures for reproducing and diagnosing runtime issues in-container with correct env and symbols.
- Risks: Wrong symbol setup leads to unusable stacks; process-following mistakes miss child execution; command substitution tricks can misfire if shell quoting/path spaces are mishandled.
- Study notes: For modern Proton (>=9.0-2 Experimental), symbols should autoload; older versions require manual `load-symbol-files`. Prefer per-app runtime shell when debugging env-sensitive bugs.

## `sources/gaming/proton/docs/DEBUGGING-WINDOWS.md`
- Purpose: Windows-tooling-oriented debugging guide for Proton builds (minidumps + live debugging) using familiar tools.
- Important symbols/configuration: Symbol server URL `https://proton-archive.steamos.cloud/`; WinDbg path format `srv*https://proton-archive.steamos.cloud/`; Proton `debug - unstripped` beta.
- Dependencies: Visual Studio or WinDbg symbol-store support, Steam Deck developer workflows for live debugging.
- Integration role: Bridges Windows-native debugging workflows with Proton internals by making Wine/Proton symbols resolvable in standard Windows debuggers.
- Risks: Missing symbol-server config yields opaque callstacks; developers may misinterpret external-code frames if not enabled in VS.
- Study notes: Since Proton 9, released builds are symbol-published, reducing need for custom local symbol builds for many crash investigations.

## `sources/gaming/proton/docs/ICMP_ECHO.md`
- Purpose: Documents why some games need ICMP echo and how Proton can support ping behavior under Linux privilege constraints.
- Important symbols/configuration: `net.ipv4.ping_group_range`, `sudo sysctl -w ...`, persistent setting via `/etc/sysctl.conf` or `/etc/sysctl.d/*`.
- Dependencies: Linux kernel ICMP socket policy, user/group IDs, sysctl configuration pipeline.
- Integration role: OS-level prerequisite note for networking compatibility issues where games expect ICMP reachability/latency checks.
- Risks: Security/policy implications of broad ping group ranges (`0 4294967295`), non-persistent runtime-only config causing intermittent repro.
- Study notes: Distinguish RAW-socket privilege failures from DGRAM ICMP policy denial during network bug triage.

## `sources/gaming/proton/docs/PRIME.md`
- Purpose: Guidance for running Proton under PRIME/offloading setups across DXVK/VKD3D, OpenGL paths, and Vulkan device selection.
- Important symbols/configuration: `DXVK_FILTER_DEVICE_NAME`, `DRI_PRIME=1`, `__NV_PRIME_RENDER_OFFLOAD=1`, `__GLX_VENDOR_LIBRARY_NAME=nvidia`, `MESA_VK_DEVICE_SELECT`, `__VK_LAYER_NV_optimus=NVIDIA_only`, `PROTON_LOG=1 WINEDEBUG=+d3d VKD3D_DEBUG=trace`.
- Dependencies: PRIME-capable GPU stack, Mesa/NVIDIA drivers, Vulkan tools (`vulkaninfo`), DXVK/VKD3D/Wine logging.
- Integration role: Central tuning/troubleshooting doc for GPU-selection correctness in hybrid/multi-GPU Linux gaming with Proton.
- Risks: Mis-set launch options force wrong GPU or degrade perf; logging flags can severely impact performance; typo risk (`$command%` appears once where `%command%` is expected).
- Study notes: Use logs to validate selected renderer/device IDs per layer (wined3d, DXVK, VKD3D) before assuming game-side adapter bugs.

## `sources/gaming/proton/docs/REBASING_TIPS.md`
- Purpose: Maintainer workflow for rebasing Proton patch stacks onto new upstream Wine releases with commit provenance discipline.
- Important symbols/configuration: Use `git cherry-pick -x` only for upstreamed commits; avoid `-x` for non-upstream patches; includes helper `pick_commits` bash script.
- Dependencies: Git history conventions, Wine release tags/branches, conflict-resolution during sequential cherry-picks.
- Integration role: Preserves traceability for future rebases by encoding “already upstreamed” status in commit messages.
- Risks: Incorrect `-x` usage corrupts future drop-detection heuristics; scripted pick loop is intentionally “clumsy” and can stall on conflict handling if operator process is inconsistent.
- Study notes: This is process-critical technical debt control; commit metadata policy is part of the rebase mechanism, not just documentation preference.

## `sources/gaming/proton/docs/THREAD_PRIORITY.md`
- Purpose: Explains Proton thread-priority mapping from Windows base priorities to Linux niceness and required host configuration.
- Important symbols/configuration: Linux `setpriority(2)` behavior; `/etc/security/limits.conf` or `/etc/security/limits.d/*` entry `* hard nice -15` (range `[-20,0]`).
- Dependencies: PAM/limits enforcement, host scheduler policy, user privilege boundaries.
- Integration role: Host tuning note enabling Proton’s intended per-thread priority behavior for latency-sensitive game workloads.
- Risks: Over-aggressive niceness floor can reduce overall system responsiveness; config may not apply uniformly depending on session/PAM setup.
- Study notes: Validate effective niceness changes in real sessions; treat this as optional performance/behavior optimization with system-level tradeoffs.

