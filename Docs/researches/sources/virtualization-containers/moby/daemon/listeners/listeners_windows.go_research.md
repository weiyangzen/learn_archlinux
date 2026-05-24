# Research: sources/virtualization-containers/moby/daemon/listeners/listeners_windows.go

Source group: `group-032604-08b0a59d4a88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/listeners/group_unix.go`
- **Purpose:** Unix-only helper for resolving daemon socket group into a numeric GID.
- **Key symbols/config:** `defaultSocketGroup = "docker"`; `lookupGID(name string) (int, error)`.
- **Behavior:** Tries `usergroup.LookupGroup(name)` first; if lookup fails, falls back to parsing `name` as numeric GID via `strconv.Atoi`; returns `-1` + error when neither works.
- **Dependencies:** `daemon/internal/usergroup` for group DB lookup; stdlib `strconv`, `fmt`.
- **Integration role:** Used by Linux listener initialization to apply group ownership on Unix sockets.
- **Risks/edge cases:** Error message is generic (`group %s not found`), losing root cause detail; numeric strings bypass name lookup rules by design.
- **Study notes:** This file centralizes name-or-id resolution, so listener setup code can apply policy around fallback/default group behavior.

### `sources/virtualization-containers/moby/daemon/listeners/listeners_linux.go`
- **Purpose:** Linux listener factory for daemon endpoints (`fd`, `tcp`, `unix`) plus systemd socket activation handling.
- **Key symbols/config:** `Init(proto, addr, socketGroup, tlsConfig)`; `listenFD(addr, tlsConfig)`; implicit systemd FD base offset `3`.
- **Behavior highlights:**  
  - `fd`: pulls pre-opened listeners from systemd (`activation.Listeners` / `TLSListeners`).  
  - `tcp`: creates socket via `sockets.NewTCPSocket(addr, tlsConfig)`.  
  - `unix`: resolves GID via `lookupGID`; on lookup failure for default/empty group, warns and falls back to `os.Getgid`; creates socket with `sockets.NewUnixSocket(addr, gid)`; attempts `homedir.StickRuntimeDirContents` for runtime-dir sticky-bit hardening.
- **Dependencies:** `coreos/go-systemd/activation`, `docker/go-connections/sockets`, `moby/pkg/homedir`, `containerd/log`, `pkg/errors`, stdlib networking/TLS/os/strconv.
- **Integration role:** Main platform listener entrypoint for Linux daemon startup; bridges daemon config to concrete `net.Listener` objects and startup-time socket security posture.
- **Risks/edge cases:**  
  - `socketGroup` misconfiguration can downgrade to process GID (with warning) instead of hard-fail in some paths.  
  - `listenFD` closes non-selected activated FDs when a specific FD is requested; wrong index can drop usable sockets.  
  - systemd assumptions: no sockets => explicit startup error.
- **Study notes:** `addr == "" || "*"` means “use all activated FDs”; numeric `addr` is interpreted as raw FD number (not index), then converted with `fd-3`.

### `sources/virtualization-containers/moby/daemon/listeners/listeners_windows.go`
- **Purpose:** Windows listener factory for daemon endpoints (`tcp`, `npipe`, `unix`) with Windows ACL control for local IPC.
- **Key symbols/config:** `Init(...)`; `defaultPermissions = "D:P(A;;GA;;;BA)(A;;GA;;;SY)"`; `getSecurityDescriptor(additionalUsersAndGroups)`.
- **Behavior highlights:**  
  - Parses `socketGroup` as comma-separated users/groups.  
  - `tcp`: `sockets.NewTCPSocket`.  
  - `npipe`: builds SDDL, then `winio.ListenPipe` with message mode and 64KB buffers.  
  - `unix`: `sockets.NewUnixSocket(addr, additionalUsersAndGroups)`.
- **Dependencies:** `Microsoft/go-winio` (named pipes + SID lookup), `docker/go-connections/sockets`, stdlib `strings`, `net`, `tls`, `fmt`.
- **Integration role:** Windows counterpart to Linux listener init; enforces access control for named pipes and supports Windows-specific endpoint types.
- **Risks/edge cases:** SID lookup failure for any additional principal aborts listener creation; malformed/unknown user/group names directly break startup for `npipe` path.
- **Study notes:** Default DACL grants full access only to Administrators and LocalSystem; additional principals get `GRGW` (read/write), not full control.

