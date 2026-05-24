# Research: sources/base-system/systemd/src/dissect/meson.build

Source group: `group-008633-05a08988ca9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/dissect/dissect.c`

**Purpose**
Implements `systemd-dissect` CLI (and `mount.ddi` helper mode) for Discoverable Disk Images (DDI): inspect metadata, mount/unmount, attach/detach loop devices, list/mtree, copy in/out, archive export, discover installed images, validate policy/verity, and UID shifting.

**Important symbols / configuration**
- Global action/state:
  - `arg_action` enum (`ACTION_DISSECT`, `ACTION_MOUNT`, `ACTION_UMOUNT`, …).
  - Core inputs: `arg_image`, `arg_root`, `arg_path`, `arg_source`, `arg_target`.
  - Behavior flags: `arg_flags` default includes fsck/growfs/discard-on-loop/pin+add partition devices/etc.
  - Security/policy: `arg_verity_settings`, `arg_image_policy`, `arg_image_filter`.
  - UX/output: `arg_json_format_flags`, `arg_pager_flags`, `arg_legend`, `arg_quiet`.
- Parsing:
  - `parse_argv()` handles full CLI and action-specific argument validation.
  - `parse_argv_as_mount_helper()` supports util-linux external helper contract for `mount.ddi`.
  - `parse_image_path_argument()` resolves `/sys/...` to devnode and distinguishes directory-root vs image file.
- Action handlers:
  - `action_dissect`, `action_mount`, `action_umount`, `action_attach`, `action_detach`,
    `action_discover`, `action_validate`, `action_with`,
    `action_list_or_mtree_or_copy_or_make_archive`.
- Entry:
  - `run()` orchestrates parse, image picking (`vpick`), local loop setup vs `mountfsd` service fallback, decryption, then action dispatch.

**Dependencies**
- Heavy internal systemd utility stack: option parser, tables/json formatting, loop/block device helpers, image dissection/mount/decrypt/verity, namespace/userns helpers, recurse/copy/tar/sha256/path/chase helpers, capability/root checks.
- External/runtime features:
  - Linux loop/blk/sysfs/device APIs.
  - `libarchive` gated path for `--make-archive` (`dlopen_libarchive`, `#if HAVE_LIBARCHIVE`).
  - Optional `systemd-mountfsd` path (`mountfsd_mount_image`) via env/config and privilege fallback.

**Integration role**
- User-facing front-end for systemd image tooling; central bridge between raw images/directories and lower-layer dissection/mount infrastructure.
- Also integrates with generic `mount(8)` as `mount.ddi` symlinked helper.
- Provides both human-readable and JSON outputs for scripting/automation.

**Risks / edge cases**
- Privilege-sensitive branches are complex (`CAP_SYS_ADMIN`, `CAP_CHOWN`, root checks, namespace transitions).
- Copy semantics vary by source type and `--copy-ownership`; potential surprises if ownership mapping differs between host and image.
- Fallback behavior to `mountfsd` disables some options (`--in-memory`, `--loop-ref*`), which can cause mode-dependent behavior.
- Verity option mixing/root-vs-usr constraints are strict; user input mistakes fail early.
- `action_with` executes shell/commands in mounted image context; environment exposure and command safety depend on caller.
- Minor code-quality note: multiple error strings say `"mage"` instead of `"image"`.

**Study notes**
- Good file for understanding systemd’s CLI option parser macros and action-dispatch style.
- `ACTION_LIST/MTREE/COPY/ARCHIVE/SHIFT` share a mount-and-operate pipeline worth tracing end-to-end.
- Verity workflow is split: CLI parse → load artifacts → partition signature load → root hash guess → optional decrypt.
- JSON vs table output paths in `action_dissect()` show systemd’s dual-format reporting patterns.

---

## `sources/base-system/systemd/src/dissect/meson.build`

**Purpose**
Build integration for `systemd-dissect` and installation of `mount.ddi` symlink.

**Important symbols / configuration**
- Guard:
  - `if conf.get('HAVE_BLKID') != 1 subdir_done() endif`
  - Entire component is skipped without blkid support.
- Executable registration:
  - Adds public executable `systemd-dissect` with source `dissect.c`.
- Symlink install:
  - Installs `mount.ddi` in `sbindir`, pointing to `systemd-dissect` in bin path (`sbin_to_bin + 'systemd-dissect'`).

**Dependencies**
- Build-time feature flag `HAVE_BLKID`.
- Shared Meson constructs (`executables`, `executable_template`, `install_symlink`).

**Integration role**
- Ensures binary is part of systemd build only when required block-id capability is present.
- Enables `mount(8)` external helper invocation path via installed `mount.ddi` name.

**Risks / study notes**
- If `HAVE_BLKID` is off, users may not realize `systemd-dissect` is intentionally omitted.
- Symlink correctness is essential for helper-mode behavior (`invoked_as(argv, "mount.ddi")` in C code).

