# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/modprobe.d/broadcom-wl.conf

## Purpose
This file is a releng ArchISO-side `modprobe.d` override note for Broadcom wireless support. It documents why conflicting Broadcom kernel modules are not pre-blacklisted in the live ISO, so the image can remain broadly hardware-compatible by default.

## Important symbols/config
- File path places it in live rootfs config scope: `airootfs/etc/modprobe.d/`.
- References effective precedence/interaction with vendor defaults in `/usr/lib/modprobe.d/`.
- Operational guidance embedded in comments:
  - If `wl` is needed, remove this file.
  - Unload already loaded modules via `rmmod`.
  - Then load `wl` via `modprobe wl`.

## Dependencies
- Linux module loading stack: `modprobe`, `rmmod`, kernel module state.
- Broadcom driver ecosystem: proprietary `wl` versus in-kernel Broadcom modules that can conflict.
- ArchISO releng image build, which copies this file into the live environment.

## Integration role
- Acts as a policy exception layer in the releng profile rather than hard coding module behavior in build scripts.
- Keeps the default ISO behavior neutral for many devices while preserving a documented operator path to switch to `wl` at runtime.

## Risks
- Manual step risk: users may miss required unload/reload order and think `wl` is broken.
- Ambiguity risk: because this file is comment-only, final behavior depends on other blacklist files and loaded module state.
- Supportability risk: runtime edits in a live environment are ephemeral and may not persist across sessions.

## Study notes
- This is documentation-as-configuration context, not an active blacklist rule file.
- The real behavior is determined by combined `modprobe.d` precedence and current module load order.
- For deeper analysis, pair this with related Broadcom blacklist files in `/usr/lib/modprobe.d/` and releng package selection for `broadcom-wl`.
