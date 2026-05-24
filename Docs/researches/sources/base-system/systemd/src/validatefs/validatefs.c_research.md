# Research: sources/base-system/systemd/src/validatefs/validatefs.c

Source group: `group-008886-3c4576a787b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/validatefs/meson.build`

- **Purpose**: Registers `systemd-validatefs` as a libexec binary in systemd’s Meson build graph.
- **Key configuration**:
  - `name: systemd-validatefs`
  - `sources: validatefs.c`
  - Build gated by `conditions: [ 'HAVE_BLKID' ]`
  - Pulls `libblkid_cflags` in `dependencies`
- **Dependencies**: Hard build-time dependency on blkid availability; binary is omitted when blkid support is not enabled.
- **Integration role**: Makes the validator available as an installable internal executable (referenced in help text as `systemd-validatefs@.service` companion tooling).
- **Risks / notes**:
  - Feature silently unavailable on builds without blkid; downstream behavior depends on whether callers tolerate missing binary.
  - Only cflags are listed here; linking is likely handled via template/global build plumbing, worth checking if porting.

---

## `sources/base-system/systemd/src/validatefs/validatefs.c`

- **Purpose**: Validates a mounted filesystem against policy encoded in mountpoint xattrs (`user.validatefs.*`), then allows or refuses continuation.
- **Important symbols / flow**:
  - `parse_argv()`:
    - Requires exactly one positional mountpoint argument.
    - Supports `--root=PATH|auto` (`auto` resolves to `/sysroot` in initrd).
    - Enforces target path starts with root when root is set.
  - `ValidateFields`:
    - `gpt_type_uuid[]`, `gpt_label[]`, `mount_point[]`.
  - `validate_fields_read(fd, &f)`:
    - Reads xattrs on the mountpoint directory FD:
      - `user.validatefs.gpt_type_uuid` (UUID list)
      - `user.validatefs.gpt_label` (partition label list)
      - `user.validatefs.mount_point` (absolute normalized path list)
    - Strict parsing/character checks; invalid values fail hard.
    - Missing xattrs (`ENODATA`) and unsupported xattrs are treated as absent constraints.
  - `validate_mount_point()`:
    - Ensures current mount path matches allowed `mount_point` list (root-adjusted if `--root` is used).
  - `validate_gpt_metadata()` / `_one()`:
    - Resolves backing block device (`block_device_new_from_fd`).
    - If device has `slaves/*`, validates each subordinate; otherwise validates the device itself.
    - Uses dynamic `libblkid` probing:
      - Requires GPT scheme (`PART_ENTRY_SCHEME == gpt`)
      - Optional checks: `PART_ENTRY_NAME` vs `gpt_label`, `PART_ENTRY_TYPE` vs UUID allowlist.
  - `run()`:
    - Opens/chases target directory, verifies it is a mountpoint, reads constraints, validates, logs pass/fail.
- **Dependencies**:
  - systemd internals: path chasing, mountpoint detection, device tree walking, logging, option parsing, xattr helpers.
  - `sd-device` for block device access.
  - `libblkid` loaded at runtime for partition metadata probing.
- **Integration role**:
  - Acts as a policy gate for mountpoints with `user.validatefs.*` constraints.
  - Designed for service-driven invocation (`systemd-validatefs@.service` mention in help).
- **Risks / edge cases**:
  - If xattrs are unsupported, constraints may effectively be skipped (treated as “none set”).
  - GPT checks depend on blkid probe results; ambiguous/not-found probe states hard-fail.
  - Requires normalized absolute paths in `mount_point` xattr; operationally strict and may reject sloppy policy data.
  - Multi-layer storage: validates all `slaves`; unexpected subordinate topology could trigger denials.
- **Study notes**:
  - This file is policy-enforcement logic, not policy-discovery; policy source is strictly xattrs.
  - Error messaging is explicit and user-facing, useful for tracing operational denials.
  - Good follow-up area: where/when `user.validatefs.*` xattrs are authored in the wider systemd stack.

