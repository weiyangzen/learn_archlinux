# receive-dump.h Research

## Purpose
Header for send-stream dump mode context and exported print callback table.

## Important Symbols / Config
- `struct btrfs_dump_send_args`:
  - `full_subvol_path[PATH_MAX]`
  - `root_path[PATH_MAX]`
- `extern struct btrfs_send_ops btrfs_print_send_ops`.

## Dependencies
- path limits headers + `common/send-stream.h`.

## Integration Role
- Consumed by `receive.c` dump path; provides the user-context struct required by dump callbacks.

## Risks
- Fixed-size path arrays; callers must ensure bounded copy/concat behavior.

## Study Notes
- Small interface-only file; all behavior lives in `receive-dump.c`.
