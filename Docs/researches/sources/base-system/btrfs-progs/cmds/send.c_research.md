# Research: `sources/base-system/btrfs-progs/cmds/send.c`

## Purpose
Implements `btrfs send`, generating send streams for one or more read-only subvolumes, with support for incremental parents, clone sources, protocol versioning, and compressed-data streams.

## Important symbols and control surface
- Command entry: `cmd_send(...)`, registered by `DEFINE_SIMPLE_COMMAND(send, "send")`.
- Context struct: `struct btrfs_send` stores fds, clone source root IDs, mount root, and protocol settings.
- Subvolume/root resolution:
  - `init_root_path`, `set_root_info`, `get_root_id`, `get_parent`, `find_good_parent`.
- Stream execution:
  - `do_send(...)` issues `BTRFS_IOC_SEND` and controls stream framing flags (`OMIT_STREAM_HEADER`, `OMIT_END_CMD`) for multi-subvolume mode (`-e`).
  - `read_sent_data` thread pumps kernel pipe stream to output via `splice`.
- Protocol capability handling:
  - `get_sysfs_proto_supported()` reads `features/send_stream_version`.
  - Buffer sizing adapts for v1/v2 (`BTRFS_SEND_BUF_SIZE_V1/V2`, compressed frame allowance).
- User-facing feature flags:
  - Incremental/clone: `-p`, `-c`.
  - Data shape: `--no-data`, `--compressed-data`.
  - Protocol: `--proto` (including `0` auto/highest semantics).

## Dependencies
- Btrfs ioctl UAPI (`BTRFS_IOC_SEND`, subvol flags).
- Subvolume lookup helpers (`subvol_uuid_search`) and mount/path helpers.
- Sysfs read helper for protocol version discovery.
- pthread for stream consumer thread.

## Integration role
Provides the sender side of snapshot replication workflows and metadata-diff streams, integrating kernel send ioctl mechanics with userspace parent/clone-source selection policy and stream output management.

## Risks and edge cases
- Read-only enforcement for source/parent/clone subvolumes is critical; code validates but caller workflows can still misconfigure clone-source state across sender/receiver.
- Parent auto-selection (`find_good_parent`) is heuristic by ancestry/ctransid distance; operational correctness still depends on snapshot consistency assumptions.
- Multi-subvolume framing (`-e`) depends on kernel support; code warns on `EINVAL` but interoperability requires version awareness.
- Output to TTY is rejected explicitly; output path permissions/creation behavior may surprise users in restricted environments.

## Study notes
- Follow `cmd_send` validation flow first (realpath/mount consistency/readonly checks).
- Then inspect `do_send` for the exact kernel/userspace stream transfer protocol.
- Compare protocol negotiation and `--compressed-data` constraints to understand v1/v2 differences.
