# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/ssh/connection_native.go

Source group: `group-035648-ff32380e7bbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/ssh/connection_golang.go`
- **Purpose:** Implements the pure-Go SSH backend for connection creation, dialing, remote exec, SCP-like file copy (via SFTP), host-key handling, and remote Podman socket discovery.
- **Important symbols/config:**
  - `golangConnectionCreate`, `golangConnectionDial`, `golangConnectionExec`, `golangConnectionScp`
  - `ValidateAndConfigure` builds `*ssh.ClientConfig` (auth methods, known_hosts callback, timeout, host key algorithms).
  - `getUDS` runs `podman info --format=json` remotely and extracts `Host.RemoteSocket.Path`.
  - `addKnownHostsEntry` appends host key lines to `~/.ssh/known_hosts`.
  - Uses `Connection*Options` + `config.EditConnectionConfig` to persist destinations/farms.
- **Dependencies:**
  - SSH stack: `golang.org/x/crypto/ssh`, `ssh/agent`
  - Host key DB: `github.com/skeema/knownhosts` (explicitly preferred over `x/crypto/ssh/knownhosts`)
  - File transfer: `github.com/pkg/sftp`
  - Podman config/storage helpers: `go.podman.io/common/pkg/config`, `go.podman.io/storage/pkg/{fileutils,homedir}`
- **Integration role:** Backend selected by `ssh.go` when engine mode is `golang`; provides dialable client support used by higher layers.
- **Risks/edge cases:**
  - TOFU behavior: unknown host keys are auto-added; changed keys hard-fail.
  - Resource-lifecycle concerns in this file: several SSH/SFTP/local file handles are opened without consistent close paths.
  - `golangConnectionScp` opens files with create/read-write but no truncate semantics; overwriting existing files may leave stale tail bytes.
  - `getUDS` creates an SSH session object it does not use (redundant).
- **Study notes:** This is the security-critical path (auth + host-key policy). Compare behavior against native mode for parity and investigate handle/overwrite semantics.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/ssh/connection_native.go`
- **Purpose:** Implements “native” backend by shelling out to system `ssh`/`scp` binaries instead of Go SSH libraries.
- **Important symbols/config:**
  - `nativeConnectionCreate` validates target, runs remote `podman info --format json`, then writes connection config.
  - `nativeConnectionExec` and `nativeConnectionScp` construct CLI args (`-i`, optional `-F` from `conf.Engine.SSHConfig`).
- **Dependencies:**
  - `os/exec` (`exec.LookPath`, `exec.Command`)
  - Podman config package for connection persistence + SSH config path.
- **Integration role:** Used by `ssh.go` when engine mode is `native`; offers compatibility with user/system OpenSSH behavior.
- **Risks/edge cases:**
  - Error detail loss: command stderr is captured in exec path but mostly not wrapped into returned errors.
  - Host/path parsing is string-based (`Cut`, `Split`) and can be brittle for unusual host/path formats.
  - Same duplicated connection-config write block as Golang mode (explicit TODO notes duplication).
- **Study notes:** Native mode cannot return a reusable Go `*ssh.Client`; it is command-exec only.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/ssh/ssh.go`
- **Purpose:** Small dispatcher layer exposing unified `Create`, `Dial`, `Exec`, `ExecWithInput`, `Scp` APIs across engine modes.
- **Important symbols/config:**
  - `Create` routes to `nativeConnectionCreate` or `golangConnectionCreate`.
  - `Dial` explicitly rejects `NativeMode`.
  - `Exec`/`Scp` route and normalize report return values.
- **Dependencies:** Depends on both backend files and `golang.org/x/crypto/ssh` for dial return type.
- **Integration role:** Main entrypoint for callers in this package tree; hides backend-specific implementation details.
- **Risks/edge cases:** Behavior differences between backends are intentionally abstracted but still visible (e.g., native no dial support).

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/ssh/types.go`
- **Purpose:** Defines engine enums, operation option/report structs, and a large `Info` schema for decoding `podman info` JSON.
- **Important symbols/config:**
  - Engine selection: `EngineMode` with `NativeMode`, `GolangMode`, `InvalidMode`.
  - Operation DTOs: `ConnectionCreateOptions`, `ConnectionDialOptions`, `ConnectionExecOptions`, `ConnectionScpOptions` (+ reports).
  - Remote info schema: `Info`, `HostInfo`, `RemoteSocket`, `StoreInfo`, `Version`, etc.
- **Dependencies:** `go.podman.io/storage/pkg/idtools` for ID map types; SSH type for dial report client.
- **Integration role:** Shared contract layer across `connection_*` and callers; JSON schema enables `getUDS`/create logic.
- **Risks/edge cases:** Tight coupling to `podman info` JSON fields; schema drift could break remote socket discovery.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/ssh/utils.go`
- **Purpose:** Utility layer for URI validation, password/passphrase reading, key parsing, SCP argument parsing, network dialing, and mode parsing.
- **Important symbols/config:**
  - `Validate` normalizes SSH URL/port/user into `config.Destination`.
  - `ReadPassword` supports interactive TTY and piped stdin secrets.
  - `PublicKey`, `ReadPassphrase`, `ReadLogin` handle encrypted private keys and cached prompt values (`sync.Once`).
  - `ParseScpArgs` infers upload/download direction from `source`/`destination`.
  - `DialNet` dials target path through existing SSH client; `DefineMode` maps CLI flag to enum.
- **Dependencies:** `net/url`, `golang.org/x/term`, `golang.org/x/crypto/ssh`, podman config type.
- **Integration role:** Shared primitives used by both backends and dispatch layer.
- **Risks/edge cases:**
  - `ParseScpArgs` uses simple `:` splits; can mis-handle inputs containing additional colons.
  - Global cached secrets (`sync.Once`) persist for process lifetime, which can surprise multi-host/multi-key flows.
- **Study notes:** `Validate` + `ParseScpArgs` are key normalization points; most user-facing path/host parsing bugs will originate here.

