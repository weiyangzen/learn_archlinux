# Research: sources/virtualization-containers/libvirt/src/security/apparmor/usr.lib.libvirt.virt-aa-helper.local

Source group: `group-029648-69a573cc0535`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/TEMPLATE.lxc`
- **Purpose:** Base per-container AppArmor template for LXC guests; intended to be copied/instantiated per domain UUID.
- **Important symbols/config:** `profile LIBVIRT_TEMPLATE flags=(attach_disconnected)` and inclusion of `<abstractions/libvirt-lxc>`. Also grants broad `file`, `capability`, and `network`.
- **Dependencies:** AppArmor tunables (`<tunables/global>`) and custom abstraction `libvirt-lxc`.
- **Integration role:** Acts as the top-level guest profile skeleton that libvirt tooling can specialize (name/UUID replacement).
- **Risks:** The explicit global allows (`file, capability, network,`) are intentionally permissive; security depends heavily on downstream narrowing and abstraction denies.
- **Study notes:** Compare with `TEMPLATE.qemu` to see how LXC starts permissive while QEMU relies more on detailed abstraction rules.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/TEMPLATE.qemu`
- **Purpose:** Base per-VM AppArmor template for QEMU guests.
- **Important symbols/config:** `profile LIBVIRT_TEMPLATE flags=(attach_disconnected)` includes only `<abstractions/libvirt-qemu>`.
- **Dependencies:** AppArmor global tunables + `libvirt-qemu` abstraction.
- **Integration role:** Thin wrapper; most security policy lives in the abstraction file and dynamic per-domain rule generation.
- **Risks:** If abstraction is overly broad or local overrides are loose, every generated VM profile inherits that exposure.
- **Study notes:** This template is intentionally minimal; policy complexity is centralized in `libvirt-qemu`.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/libvirt-lxc`
- **Purpose:** Shared AppArmor abstraction for LXC containers managed by libvirt.
- **Important symbols/config:** Signal receive from `libvirtd`; mount/umount controls; many targeted `deny` rules for `/proc/sys`, `/sys`, kernel memory endpoints; optional include `abstractions/libvirt-lxc.d`.
- **Dependencies:** `<abstractions/base>`, AppArmor variables like `@{PROC}` and optional site extension include.
- **Integration role:** Provides baseline container confinement used by `TEMPLATE.lxc`, especially around kernel interface hardening.
- **Risks:** Mount allowances (`tmpfs`, `mqueue`, `fuse.*`, `proc`, `sysfs`) are broad and rely on deny layering; mis-ordered or missing denies could widen attack surface.
- **Study notes:** The large generated deny block is prefix-pattern hardening to allow limited exceptions while blocking most sensitive sysctl/sysfs writes.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/libvirt-qemu`
- **Purpose:** Shared AppArmor abstraction for QEMU processes launched by libvirt.
- **Important symbols/config:** Extensive capability/device/file rules; ptrace/signal relations with `libvirtd`/`virtqemud`; executable allowlist for many QEMU binaries; child profile `passt`; optional include `abstractions/libvirt-qemu.d`.
- **Dependencies:** `<abstractions/base>`, `<abstractions/consoles>`, `<abstractions/nameservice>`, host paths for firmware/PKI/devices, swtpm/passt/ceph ecosystem files.
- **Integration role:** Core VM confinement policy used by `TEMPLATE.qemu`; balances VM functionality (hostdev, graphics, TPM, networking, migrations) with selective denials.
- **Risks:** Large surface area and compatibility-driven allowances (`/tmp` owner reads, sound/shared memory, many executables/plugins) increase policy complexity and chance of over-permission.
- **Study notes:** Comments document historical distro bugs and tradeoffs; these are key for understanding why seemingly broad rules exist.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/meson.build`
- **Purpose:** Build/install wiring for AppArmor profiles and abstractions.
- **Important symbols/config:** `apparmor_gen_profiles` list; `configuration_data` substitutions (`sysconfdir`, `sbindir`, `runstatedir`, `libexecdir`); `configure_file` and `install_data`.
- **Dependencies:** Meson build system and matching `.in` profile templates.
- **Integration role:** Ensures generated daemon profiles land in `apparmor.d`, abstractions in `apparmor.d/abstractions`, and guest templates in `apparmor.d/libvirt`.
- **Risks:** Path substitution mistakes or packaging layout changes can silently break profile loading locations.
- **Study notes:** This file is the authoritative map from source templates to installed AppArmor filesystem layout.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/usr.lib.libvirt.virt-aa-helper.in`
- **Purpose:** AppArmor profile for `virt-aa-helper`, which generates/updates guest AppArmor policy safely.
- **Important symbols/config:** UUID regex vars (`@{hextet}`, `@{UUID}`); controlled execution of `apparmor_parser` (`Ux`); denies direct block device reads; writable access to `/etc/apparmor.d/libvirt/libvirt-@{UUID}*`.
- **Dependencies:** `<abstractions/base>`, `<abstractions/openssl>`, configured `@libexecdir@/@sysconfdir@`, procfs/sysfs visibility for device discovery.
- **Integration role:** Enforces “policy changes go through helper” model used by `libvirtd`/`virtqemud`.
- **Risks:** Broad image-path read patterns (`/**.qcow2`, etc., plus `@{HOME}/** r`) may expose metadata; security depends on strict write-deny boundaries.
- **Study notes:** Key control point: daemon profiles deny direct parser/profile writes and delegate to this confined helper.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/usr.lib.libvirt.virt-aa-helper.local`
- **Purpose:** Site-local extension stub for `virt-aa-helper`.
- **Important symbols/config:** Placeholder comment only.
- **Dependencies:** Loaded via `include if exists <local/usr.lib.libvirt.virt-aa-helper>` from main profile.
- **Integration role:** Customization hook for admins/distributions without patching upstream profile.
- **Risks:** Local overrides can weaken confinement if used for broad allows.
- **Study notes:** Empty by default; investigate deployment-specific local files when auditing real systems.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/usr.sbin.libvirtd.in`
- **Purpose:** AppArmor profile for monolithic `libvirtd` daemon.
- **Important symbols/config:** High capability set; mount namespace manipulation for QEMU device setup; broad process/network permissions; `change_profile -> libvirt-@{UUID}`; child profile `qemu_bridge_helper`; explicit denies to direct AppArmor parser/profile mutation.
- **Dependencies:** `<abstractions/base>`, `<abstractions/dbus>`, helper binaries in `@libexecdir@`, UUID-based guest profile naming convention.
- **Integration role:** Orchestrator profile: keeps daemon permissive for host management while forcing guest confinement through `virt-aa-helper` and UUID-scoped profiles.
- **Risks:** Very permissive (`/** rwmkl`) by design; daemon compromise remains high impact despite guest confinement.
- **Study notes:** Security model here prioritizes guest isolation over daemon hardening; explicit in comments.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/usr.sbin.virtqemud.in`
- **Purpose:** AppArmor profile for modular QEMU daemon `virtqemud` (split-daemon architecture).
- **Important symbols/config:** Near-parity with `usr.sbin.libvirtd.in`: capabilities, mount moves, network/ptrace/signal rules, helper delegation, UUID profile switching, child `qemu_bridge_helper`.
- **Dependencies:** Base/dbus abstractions, `@libexecdir@` helpers, installed qemu bridge helper path variants.
- **Integration role:** Modern equivalent of libvirtd’s QEMU-management permissions in modular deployments.
- **Risks:** Same intentional broadness (`/** rwmkl`) and privileged capabilities; policy drift risk vs `libvirtd` if one file is updated and the other is not.
- **Study notes:** Review side-by-side with `libvirtd` profile to track divergence and migration to modular daemons.

## FILE: `sources/virtualization-containers/libvirt/src/security/apparmor/usr.sbin.virtxend.in`
- **Purpose:** AppArmor profile for Xen-focused `virtxend` daemon.
- **Important symbols/config:** Moderate capability/network set; broad filesystem/process execution allowances; denies direct AppArmor policy manipulation; Xen toolstack executable permissions.
- **Dependencies:** Base/dbus abstractions, Xen userland paths, libvirt helper binaries.
- **Integration role:** Xen backend counterpart to QEMU daemon profiles, with similar “daemon lenient, guests restricted elsewhere” posture.
- **Risks:** Also broadly permissive (`/** rwmkl`), so host-level daemon compromise remains critical.
- **Study notes:** Smaller than QEMU daemon profiles but follows the same architectural pattern for policy delegation and hooks.

