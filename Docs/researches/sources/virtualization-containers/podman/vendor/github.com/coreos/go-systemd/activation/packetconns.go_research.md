# Research: sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/activation/packetconns.go

Source group: `group-035184-b1fea7148380`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/activation/files.go`

**Purpose**
- Implements the core systemd socket-activation FD intake path: reads activation env vars and exposes inherited FDs as `[]*os.File`.

**Important symbols/configuration**
- `listenFdsStart = 3`: matches systemd `SD_LISTEN_FDS_START`.
- `Files(unsetEnv bool) []*os.File`:
  - Optionally unsets `LISTEN_PID`, `LISTEN_FDS`, `LISTEN_FDNAMES`.
  - Validates `LISTEN_PID` equals current process PID.
  - Reads `LISTEN_FDS` count; returns `nil` on parse failure or zero.
  - Parses `LISTEN_FDNAMES` as `:`-separated names; fallback name format `LISTEN_FD_<fd>`.
  - Calls `syscall.CloseOnExec(fd)` for each inherited FD before wrapping via `os.NewFile`.

**Dependencies**
- Stdlib only: `os`, `strconv`, `strings`, `syscall`.

**Integration role**
- Foundational helper consumed by higher-level adapters (`Listeners`, `PacketConns`, TLS variants) to convert raw inherited descriptors into Go networking abstractions.

**Risks / edge cases**
- Returns `nil` both for “no activation FDs” and parse/PID mismatch; caller cannot distinguish reasons.
- `LISTEN_FDNAMES` parsing uses simple split; malformed naming silently falls back.
- `CloseOnExec` failure is ignored (no error handling).

**Study notes**
- Behavior aligns with systemd contract: env-gated FD handoff, FD range `[3, 3+nfds)`, name indexing by offset from 3.
- `unsetEnv=true` is a safety default against descriptor/env leakage into child processes.

---

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/activation/listeners.go`

**Purpose**
- Converts activated FDs into stream listeners, with optional TLS wrapping and name-grouped variants.

**Important symbols/configuration**
- `Listeners() ([]net.Listener, error)`:
  - Uses `Files(true)`.
  - Attempts `net.FileListener` per file; non-listener FDs remain `nil` in position.
- `ListenersWithNames() (map[string][]net.Listener, error)`:
  - Groups successful listeners by `f.Name()` (systemd FD name or fallback name).
- `TLSListeners(tlsConfig *tls.Config)` / `TLSListenersWithNames(...)`:
  - Wrap only listeners where `l.Addr().Network() == "tcp"` using `tls.NewListener`.
  - No wrapping when `tlsConfig == nil`.

**Dependencies**
- Stdlib: `net`, `crypto/tls`.
- Internal dependency: `Files(true)` from same package.

**Integration role**
- Primary adaptation layer for services expecting `net.Listener` from systemd activation.
- TLS helpers let apps adopt activation + TLS without rebinding sockets.

**Risks / edge cases**
- Conversion failures are silent per FD (`err` ignored); callers get sparse slices/maps without diagnostics.
- `Listeners()` always returns `error == nil` currently, even if all conversions fail.
- TLS wrapping logic assumes `l` is non-`nil`; safe in current loops because only non-`nil` entries are accessed, but future changes should preserve this invariant.
- `f.Close()` called only on successful conversion; unsuccessful conversions leave file objects open.

**Study notes**
- Positional preservation in `Listeners()` is intentional for protocol-mixed FD lists.
- Name-grouping handles multiple sockets sharing same systemd name (`map[string][]net.Listener`).

---

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/activation/packetconns.go`

**Purpose**
- Converts activated FDs into datagram/packet-oriented connections (`net.PacketConn`), preserving original FD order.

**Important symbols/configuration**
- `PacketConns() ([]net.PacketConn, error)`:
  - Uses `Files(true)`.
  - Attempts `net.FilePacketConn` per FD.
  - Fills non-packet positions with `nil`.

**Dependencies**
- Stdlib: `net`.
- Internal dependency: `Files(true)`.

**Integration role**
- Companion to `Listeners()` for UDP/packet sockets under systemd activation; enables mixed socket units where only packet-compatible FDs are surfaced here.

**Risks / edge cases**
- Like listeners path, per-FD conversion errors are suppressed.
- Function currently returns `nil` error unconditionally.
- `f.Close()` only on successful conversion; failed conversions may keep file wrappers open.

**Study notes**
- API design mirrors `Listeners()` for consistency: sparse result preserving descriptor order across heterogeneous socket sets.

