# Research: sources/base-system/systemd/presets/99-default-initrd.preset

Source group: `group-008569-83e1500ee45c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/presets/90-systemd-initrd.preset`

- **Purpose**: Defines default enable/disable policy for systemd units in the **initrd** environment.
- **Important symbols/config**:
  - `enable ...` for initrd-relevant services: `systemd-networkd*`, `systemd-resolved.service`, `systemd-pstore.service`, `systemd-confext-sysroot.service`, `systemd-sysext-sysroot.service`, `systemd-tpm2-clear.service`.
  - `disable ...` for non-initrd or unsafe/unneeded paths: `console-getty.service`, `debug-shell.service`, shutdown targets (`halt/poweroff/...`), `syslog.socket`, journal remote/upload/gateway units, `systemd-time-wait-sync.service`.
  - Uses wildcard disables: `systemd-journal-remote.*`, etc.
- **Dependencies**:
  - Relies on systemd preset processing and presence of listed unit files in initrd image.
  - Networking-related enables assume initrd flow may need network (e.g., remote root unlock/mount workflows).
- **Integration role**:
  - Works with initrd default policy files to keep initrd lean while explicitly opting in required units.
- **Risks**:
  - If this preset is not applied (or overridden), required initrd network/resolve services may not start.
  - Enabling `systemd-networkd-wait-online.service` can increase boot latency when network is unavailable.
- **Study notes**:
  - Compare with normal system preset (`90-systemd.preset`) to track initrd-vs-host deltas.
  - Verify precedence behavior with `99-default-initrd.preset` in your target build.

---

## `sources/base-system/systemd/presets/90-systemd-user.preset`

- **Purpose**: User-unit preset policy for systemd’s own user services, even under distro “default-off” strategies.
- **Important symbols/config**:
  - Enables `systemd-tmpfiles-setup.service` and `systemd-tmpfiles-clean.timer`.
- **Dependencies**:
  - Depends on user manager (`systemd --user`) and tmpfiles components being installed.
- **Integration role**:
  - Ensures per-user temporary file setup/cleanup behavior is active by default.
- **Risks**:
  - Minimal; mainly impacts cleanup/setup cadence and user-session tmp state.
- **Study notes**:
  - This file is installed as `90-systemd.preset` in the user preset directory (see `meson.build`), so naming is normalized per preset domain.

---

## `sources/base-system/systemd/presets/90-systemd.preset`

- **Purpose**: Main host-system preset policy for systemd-distributed units.
- **Important symbols/config**:
  - Enables foundational targets/services: remote fs/crypto targets, `getty@.service`, network stack (`systemd-networkd*`, generator), resolver, timesync, homed, sysext/confext, reporting sockets, userdbd, boot maintenance.
  - Disables debug/console helpers, selected shutdown/rescue targets, `syslog.socket`, optional journal remote/upload/gateway units, sync-wait and sysroot-only ext units.
- **Dependencies**:
  - Broad dependency on optional systemd feature units being present in build/package.
  - Interaction with other preset files and distro overrides determines final state.
- **Integration role**:
  - Provides a “systemd opinionated default-on set” for core capabilities, while turning off niche/legacy/special-path units.
- **Risks**:
  - Boot/runtime behavior may diverge from distro expectations if local preset layering differs.
  - Enabling wait-online can delay boot in degraded network conditions.
  - Disabling `rescue.target`/power targets at preset level may surprise operators expecting manual enable defaults.
- **Study notes**:
  - Good anchor file for mapping which systemd subsystems are considered baseline in this tree.
  - Track wildcard disables carefully; they can suppress future unit variants matching the pattern.

---

## `sources/base-system/systemd/presets/99-default-initrd.preset`

- **Purpose**: Initrd catch-all policy to disable everything by default for performance/minimalism.
- **Important symbols/config**:
  - Single directive: `disable *`.
- **Dependencies**:
  - Depends on preset rule ordering and match semantics to avoid overriding explicitly required enables unintentionally.
- **Integration role**:
  - Acts as broad baseline; selective allowlist is expected to come from earlier/more-specific preset entries.
- **Risks**:
  - Misordered or misunderstood precedence can disable critical initrd units and break boot.
- **Study notes**:
  - Key file to validate with real `systemctl preset` behavior in initrd context; precedence assumptions are critical.

---

## `sources/base-system/systemd/presets/meson.build`

- **Purpose**: Build/install mapping for preset files into system, user, and initrd preset directories.
- **Important symbols/config**:
  - `install_data('90-systemd.preset', install_dir : systempresetdir)`
  - User preset install renames `90-systemd-user.preset` to `90-systemd.preset` under `userpresetdir`.
  - Initrd preset install renames:
    - `90-systemd-initrd.preset` -> `90-systemd.preset`
    - `99-default-initrd.preset` -> `99-default.preset`
- **Dependencies**:
  - Depends on Meson variables (`systempresetdir`, `userpresetdir`, `initrdpresetdir`) defined elsewhere in build configuration.
- **Integration role**:
  - Normalizes file names per preset domain and ensures correct on-disk discovery locations for systemd preset loader.
- **Risks**:
  - Wrong directory variables or missing install step would silently break default unit policy application.
- **Study notes**:
  - Rename strategy indicates one logical preset namespace per domain; source filenames are repo-facing, installed names are runtime-facing.

