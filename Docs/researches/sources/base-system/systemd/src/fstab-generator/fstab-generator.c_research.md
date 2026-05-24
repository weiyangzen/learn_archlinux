# Research: sources/base-system/systemd/src/fstab-generator/fstab-generator.c

Source group: `group-008639-82684c7aa3c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/fstab-generator/fstab-generator.c`

### Purpose
Generates systemd unit files (`.mount`, `.swap`, optional `.automount`) from:
- kernel cmdline (`root=`, `mount.usr=`, `systemd.mount-extra=`, etc.),
- `/etc/fstab` (including host `/sysroot/etc/fstab` in initrd),
- credentials (`fstab.extra`, `fstab.extra.initrd`).

Also supports a second mode (`systemd-sysroot-fstab-check`) that scans sysroot fstab in initrd and triggers `daemon-reload` + restarts initrd/swap targets when new relevant mounts are detected.

### Important symbols / configuration
- Global switches/state:
  - `arg_fstab_enabled`, `arg_swap_enabled`, `arg_verity`, `arg_volatile_mode`
  - root/usr cmdline state: `arg_root_*`, `arg_usr_*`, `arg_root_rw`
  - extra mount list: `arg_mounts`, `arg_n_mounts`
- Core types:
  - `MountPointFlags` (`MOUNT_NOAUTO`, `MOUNT_NOFAIL`, `MOUNT_AUTOMOUNT`, `MOUNT_MAKEFS`, `MOUNT_GROWFS`, `MOUNT_PCRFS`, `MOUNT_QUOTA`, `MOUNT_VALIDATEFS`, `MOUNT_RW_ONLY`)
  - `Mount` struct for parsed `systemd.mount-extra`/`swap-extra`
- Main pipeline:
  - `run()` selects mode by invocation name.
  - `run_generator()` orchestrates cmdline parse, root/usr determination, fstab parse, creds parse, volatile handling, and unit generation.
- Key behaviors:
  - `parse_fstab_one()` canonicalizes paths, computes target (`local-fs`, `remote-fs`, initrd targets), filters unsupported semantics for mandatory mounts.
  - `add_mount()` writes mount unit, dependency metadata, hooks (`mkfs`, `growfs`, `pcrfs`, `validatefs`, quota), automount unit, and target symlinks.
  - `add_swap()` writes swap unit and related hooks/deps.
  - `determine_device()` auto-selects `/dev/mapper/{root,usr}` for verity when hash provided and device omitted.
  - `add_sysroot_usr_mount()` uses two-step initrd `/usr` flow (`/sysusr/usr` then bind to `/sysroot/usr`).

### Dependencies
- Heavy internal systemd utility layer (`generator.h`, `fstab-util.h`, `proc-cmdline.h`, `libmount-util.h`, bus helpers, path/unit helpers, volatile/verity helpers).
- libmount iteration/parsing (`libmount_parse_full`, `mnt_table_next_fs` wrapper symbols).
- sd-bus for reload/start actions in sysroot-check mode.

### Integration role
This file is the translation bridge from declarative mount intents (fstab/cmdline/credentials) into concrete systemd dependency graph artifacts during early boot and normal boot generator phases.

### Risks / edge cases
- Option interaction complexity: `noauto`/`nofail`/`automount`/`x-systemd.*-by` semantics can surprise users; code has explicit override paths.
- Initrd dual-fstab logic (`prefix_sysroot`) is subtle; regression risk around which entries are considered initrd-relevant.
- Canonicalization fallback (`chase()` failure path) may preserve problematic paths but logs only at debug.
- Some flags are accepted but intentionally unsupported for swap (`growfs`, `pcrfs`, `validatefs`) and only warn.
- Sysroot-check mode does live bus operations; failure there may delay adoption of new initrd-relevant mounts.

### Study notes
- Trace in order: `run_generator()` → `parse_fstab()`/`parse_fstab_one()` → `add_mount()`/`add_swap()`.
- For behavior debugging, focus on:
  - `fstab_options_to_flags()`,
  - `mandatory_mount_drop_unapplicable_options()`,
  - target-unit selection in `parse_fstab_one()`.
- For initrd `/usr` logic, study `add_sysroot_usr_mount()` + `add_sysusr_sysroot_usr_bind_mount()` together.

---

## FILE: `sources/base-system/systemd/src/fstab-generator/meson.build`

### Purpose
Builds and installs the fstab generator executable and a compatibility/alternate invocation symlink.

### Important symbols / configuration
- Guard:
  - skips subdir when `HAVE_LIBMOUNT != 1`.
- Executable registration:
  - adds `systemd-fstab-generator` using `fstab-generator.c`
  - links with `libmount_cflags` dependency bundle.
- Install symlink:
  - installs `systemd-sysroot-fstab-check` pointing to `systemd-fstab-generator` in generator dir.
- Path assertion:
  - `assert(libexecdir / fs.name(systemgeneratordir) == systemgeneratordir)` enforces expected install layout.

### Dependencies
- Meson config key `HAVE_LIBMOUNT`.
- Shared build template `generator_template`.
- `systemgeneratordir` and `libexecdir` install path variables.

### Integration role
Ensures one binary supports two runtime modes via invocation name (generator vs sysroot-check) and is only built where libmount support exists.

### Risks / edge cases
- If libmount unavailable, entire generator is omitted silently via `subdir_done()` (feature absence may be unexpected).
- Symlink/path assumptions rely on directory layout invariant enforced by assert; packaging changes could break builds.

### Study notes
- Confirm where `generator_template` defines install/run defaults.
- Verify packaging preserves the symlink name, since runtime mode detection depends on `invoked_as(argv, "systemd-sysroot-fstab-check")`.

