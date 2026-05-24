# Research: sources/base-system/systemd/src/growfs/meson.build

Source group: `group-008644-b674a170df2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/growfs/growfs.c`

**Purpose**
Implements `systemd-growfs`, a mountpoint-targeted helper that expands a mounted filesystem to the current backing device size, with optional dry-run behavior. It can also attempt to grow an underlying encrypted layer first (LUKS) when the mount’s direct block device differs from the “main” one.

**Important symbols / configuration**
- `arg_target`, `arg_dry_run`: global CLI state.
- `parse_argv()`: enforces exactly one positional arg (mountpoint), supports `--dry-run`, common help/version.
- `run()`: main flow:
  1. Validate mountpoint.
  2. Resolve filesystem block device (`get_block_device_fd`).
  3. Optionally resize underlying layer (`maybe_resize_underlying_device`).
  4. Read device size and call `resize_fs`.
- `maybe_resize_underlying_device()`: detects underlying block device (`get_block_device_harder_fd`), probes FS type, dispatches to LUKS resize when applicable.
- `resize_crypt_luks_device()` (`#if HAVE_LIBCRYPTSETUP`): uses dynamically loaded cryptsetup (`dlopen_cryptsetup`, `sym_crypt_*`) and `crypt_resize`.
- `DEFINE_MAIN_FUNCTION(run)`: systemd’s main wrapper macro.

**Dependencies**
- Internal systemd libs: device probing/open, mountpoint checks, blockdev sizing, FS resize, logging, options parser, formatting.
- Optional `libcryptsetup` at build/runtime via `HAVE_LIBCRYPTSETUP`.
- Kernel/ioctl-facing behavior through block device and mount metadata APIs.

**Integration role**
Likely used by `systemd-growfs@.service` at boot/provisioning time to auto-expand filesystems after partition/device growth. It is a low-level, idempotent-ish utility in system setup pipelines.

**Risks**
- If underlying non-LUKS mapper stacks exist, they are ignored (“don’t know how to resize”), so upper resize may still fail or underutilize space.
- `probe_filesystem()` ambiguity (`-EUCLEAN`) blocks action for safety.
- Race/ordering with external device management tools is partially mitigated but not fully visible here.
- Dry-run skips both crypt and FS resize; useful for validation only, not state change.

**Study notes**
- Pay attention to distinction between `get_block_device_fd` and `get_block_device_harder_fd` (important for layered devices).
- Error policy is conservative for uncertain probing, permissive for “underlying resize failed” (warn + proceed).
- Logging includes byte-accurate before/after sizes, useful for debugging growth paths.

---

## `sources/base-system/systemd/src/growfs/makefs.c`

**Purpose**
Implements `systemd-makefs`, a small helper to create a filesystem on a given target only if it is currently empty (no detected FS signature).

**Important symbols / configuration**
- `run(argc, argv)`: expects exactly two arguments: `<fstype> <device>`.
- Copies `argv[1..2]` via `strdup` because downstream `makefs` path may `safe_fork` and clear `argv`.
- If target is a block device:
  - acquires whole-device exclusive lock (`lock_whole_block_device`) to avoid udev interference.
- Probes existing filesystem (`probe_filesystem`):
  - refuses on ambiguous probe (`-EUCLEAN`),
  - exits success/no-op if already formatted.
- Generates random UUID (`sd_id128_randomize`) and derives label from basename (`path_extract_filename`).
- Calls `make_filesystem(...)` with flags `MKFS_DISCARD | MKFS_QUIET`.

**Dependencies**
- Internal systemd helpers: probing, locking, mkfs wrapper, UUID utilities, logging/path helpers.
- Underlying mkfs toolchain behavior abstracted by `make_filesystem`.

**Integration role**
Supports first-boot or image-prep workflows where filesystems should be created automatically but safely (no overwrite when signature exists).

**Risks**
- Label derived from filename may be suboptimal/long depending on mkfs backend limits (handling likely in `make_filesystem`, not shown here).
- Probe accuracy is critical; ambiguous results intentionally fail closed.
- Non-block-device targets skip lock; correctness then depends on file image usage context.

**Study notes**
- Safety model is “do nothing if content exists,” not force-format.
- Argument copy before fork-related mutation is a subtle but important defensive detail.

---

## `sources/base-system/systemd/src/growfs/meson.build`

**Purpose**
Build wiring for growfs-related executables.

**Important symbols / configuration**
- Adds two libexec targets via `libexec_template`:
  - `systemd-growfs` from `growfs.c`
  - `systemd-makefs` from `makefs.c`

**Dependencies**
- Meson build environment and the shared `libexec_template` defined elsewhere in systemd build scripts.

**Integration role**
Registers both helpers as installed libexec binaries, making them available to unit files or internal orchestration.

**Risks**
- No local feature toggles shown; cryptsetup conditional behavior is handled in C via compile-time macro, not in this snippet.

**Study notes**
- Minimal build file; most compile/link behavior inherited from project-wide templates/options.

