# Research: sources/base-system/systemd/src/gpt-auto-generator/gpt-auto-generator.c

Source group: `group-008643-37dd5f60149f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/gpt-auto-generator/gpt-auto-generator.c`

**Purpose**
- Implements `systemd-gpt-auto-generator`: synthesizes `.mount`, `.automount`, `.swap`, cryptsetup/verity setup units, and related drop-ins from GPT-discovered partitions and kernel cmdline policy.
- Handles two phases:
  - Early/initrd: root `/sysroot`, optional `/usr`, optional early ESP at `/sysefi`.
  - Late/host: auxiliary partitions (`/home`, `/srv`, `/var`, `/var/tmp`), swap, ESP/XBOOTLDR automounts, root flags (growfs/remount-rw).

**Important symbols/configuration**
- Global runtime args: `arg_enabled`, `arg_auto_root`, `arg_auto_usr`, `arg_swap_enabled`, `arg_root_fstype/options/rw`, `arg_usr_fstype/options`, `arg_verity_settings`, `arg_image_policy`, `arg_image_filter`.
- `MountPointFlags` controls generated behavior:
  - `MOUNT_RW`, `MOUNT_GROWFS`, `MOUNT_MEASURE`, `MOUNT_VALIDATEFS`.
- Core builders:
  - `add_mount()`, `add_automount()`, `add_partition_mount()`, `add_partition_swap()`.
  - `add_cryptsetup()` (`HAVE_LIBCRYPTSETUP` gated), `add_veritysetup()` (`ENABLE_EFI` + `HAVE_LIBCRYPTSETUP` gated).
- Root/usr orchestration:
  - `add_root_mount()`, `add_usr_mount()`, `add_root_cryptsetup()`, `add_partition_root_flags()`.
- Loader-partition logic:
  - `process_loader_partitions()` + `add_partition_esp()` / `add_partition_xbootldr()`.
- Entry point:
  - `run()` invoked via `DEFINE_MAIN_GENERATOR_FUNCTION(run)`.

**Dependencies**
- Heavy internal systemd utility stack (`generator.h`, `dissect-image.h`, `fstab-util.h`, `proc-cmdline.h`, `factory-reset.h`, `efi-loader.h`, `image-policy.h`, etc.).
- Compile-time feature gates:
  - `ENABLE_EFI` for EFI-specific behavior.
  - `HAVE_LIBCRYPTSETUP` for LUKS/verity unit generation.
- Runtime dependencies:
  - EFI var `LoaderDevicePartUUID` for some root/ESP/XBOOTLDR decisions.
  - Udev-created by-designator/by-gpt-auto links.
  - `/etc/fstab` presence/content as override guard.

**Integration role**
- This generator is one policy layer in systemd boot assembly:
  - Reads kernel cmdline (`proc_cmdline_parse`).
  - Writes generated units into generator destinations (`arg_dest_late`, with specific fsck override behavior using `arg_dest`).
  - Uses `generator_*` helpers to wire dependencies, timeouts, growfs/validatefs/pcrfs hooks, and target symlinks.
- Coexists with `systemd-fstab-generator`; intentionally suppresses auto-generation when explicit fstab entries exist.

**Risks / edge-sensitive behavior**
- Boot-path sensitivity: wrong cmdline flags (`root=`, `roothash=`, `mount.usr=*`) can disable/redirect auto-detection.
- Feature mismatch: encrypted/verity partitions with missing `libcryptsetup` support degrade behavior (error/skip paths differ).
- Mount safety checks rely on `path_is_busy()` and fstab checks; unusual pre-populated mountpoints suppress generation.
- EFI-dependent logic may no-op when loader UUID var missing.
- Filesystem auto-mount refusal for “uncommon” fs types via `dissect_fstype_ok()` can surprise custom setups.

**Study notes**
- Follow-up points for deeper tracing:
  - `parse_gpt_auto_root()`, `partition_pick_mount_options()`, `generator_write_*` helpers.
  - Udev rules that create `/dev/gpt-auto-*` and `/dev/disk/by-designator/*`.
  - `dissect_loop_device()` flags and `image_policy`/`image_filter` impact.

---

### `sources/base-system/systemd/src/gpt-auto-generator/meson.build`

**Purpose**
- Registers the `systemd-gpt-auto-generator` executable in Meson.

**Important symbols/configuration**
- Adds one generator template entry:
  - `name: systemd-gpt-auto-generator`
  - `sources: gpt-auto-generator.c`
  - `conditions: ['HAVE_BLKID']`

**Dependencies**
- Build-time condition on `HAVE_BLKID`; binary is only built when blkid support is available.
- Inherits common generator build settings through `generator_template`.

**Integration role**
- Connects this source file into systemd’s generator build pipeline, ensuring the binary is installed/enabled consistently with other generators.

**Risks / study notes**
- If `HAVE_BLKID` is false, this generator is absent entirely; behavior must then rely on other boot configuration mechanisms (fstab/manual units).

