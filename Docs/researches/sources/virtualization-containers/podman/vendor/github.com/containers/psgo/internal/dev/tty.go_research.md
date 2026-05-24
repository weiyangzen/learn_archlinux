# Research: sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/dev/tty.go

Source group: `group-035174-27bd35c54ea3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/dev/tty.go`

**Purpose**
- Maps Linux `tty_nr` values (from `/proc`, per `man 5 proc`) to concrete device paths under `/dev` and `/dev/pts`.
- Provides a lightweight in-memory model (`TTY`) and discovery routine (`TTYs`) for terminal device lookup.

**Important symbols / logic**
- `type TTY { Minor, Major, Path }`: normalized device identity + filesystem path.
- `FindTTY(ttyNr uint64, devices *[]TTY) (*TTY, error)`:
  - Decodes `ttyNr` into major/minor using proc bit layout.
  - Uses caller-provided device cache when available; otherwise calls `TTYs()`.
  - Returns matching tty or `nil, nil` if not found.
- `majDevNum(rdev uint64)` / `minDevNum(rdev uint64)`:
  - Decode major/minor from `stat.Rdev` (device inode metadata), including extended minor bits.
- `TTYs() (*[]TTY, error)`:
  - Scans `/dev` entries prefixed `tty`.
  - Scans all `/dev/pts/*` entries.
  - `os.Stat` each candidate, reads `syscall.Stat_t.Rdev`, computes major/minor, returns slice.

**Dependencies**
- Standard library only: `os`, `strings`, `syscall`.
- Linux-specific assumptions:
  - `/dev`, `/dev/pts` layout.
  - `syscall.Stat_t` + `Rdev` semantics.
  - `/proc` tty bit encoding.

**Integration role**
- Internal support module for psgo process reporting: converts kernel tty identifiers into human-usable terminal paths (useful for `ps`-like output fields such as TTY).

**Risks / edge cases**
- `FindTTY` returns `&t` where `t` is range variable copy, not slice element address; safe for read-only return value but surprising if caller expects aliasing/mutation behavior.
- Full directory scan + per-entry `stat` can be expensive if called repeatedly without passing cached `devices`.
- Dynamic `/dev/pts` race is partially handled (`os.IsNotExist` ignored), but other transient errors still fail hard.
- Assumes device naming patterns (`tty*`, all `pts` children) and may include non-tty-like entries if present.

**Study notes**
- Useful example of Linux device-number decoding from both `/proc` tty fields and inode `Rdev`.
- The optional `devices` parameter is effectively a cache hook; callers doing bulk lookups should precompute once with `TTYs()`.


