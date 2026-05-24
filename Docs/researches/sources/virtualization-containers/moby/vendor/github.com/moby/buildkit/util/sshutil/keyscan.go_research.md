# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/sshutil/keyscan.go

Source group: `group-033695-6d4a95e1ac98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/sshutil/keyscan.go`

### Purpose
Implements a lightweight SSH host key scan helper by initiating an SSH handshake and extracting the server public key via `HostKeyCallback`, without needing full session auth.

### Important symbols / configuration
- `const defaultPort = 22`: fallback SSH port.
- `var errCallbackDone`: sentinel error used to intentionally abort handshake once key is captured.
- `addDefaultPort(hostport string, defaultPort int) string`:
  - Uses `net.SplitHostPort`; if no port, applies `net.JoinHostPort(..., defaultPort)`.
- `SSHKeyScan(server string) (string, error)`:
  - Accepts `hostname` or `hostname:port`.
  - Defines `KeyScanCallback` (`ssh.HostKeyCallback`) to format key as:
    - `"<hostname> <authorized_key_blob>"`
  - Sets `ssh.ClientConfig{HostKeyCallback: KeyScanCallback}` and calls `ssh.Dial("tcp", ...)`.
  - If `key` was captured, forces `err=nil` regardless of dial error.
  - Closes connection if created.

### Dependencies
- Stdlib: `net`, `strconv`, `strings`, `fmt`, `errors`.
- Crypto SSH: `golang.org/x/crypto/ssh`.

### Integration role
Used as a utility for trust bootstrapping (known_hosts-like key acquisition) in BuildKit/Moby SSH flows where remote endpoints must be contacted and keyed before further authenticated operations.

### Risks / edge cases
- `ssh.ClientConfig` omits auth and timeout fields; behavior depends on defaults and can block/fail based on network conditions.
- Error swallowing: any dial error is ignored if `key != ""`; this is intentional but may hide partial-failure diagnostics.
- Returned host field comes from callback `hostport` split; formatting can differ from input (notably with bracketed IPv6 handling via `JoinHostPort` path).
- No key algorithm filtering; first callback-provided key is accepted.

### Study notes
- Pattern here is “extract host key by triggering callback and aborting fast” via sentinel error.
- Good spot to inspect callers for how returned key string is stored/validated (known_hosts formatting expectations).

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/sshutil/scpurl.go`

### Purpose
Parses and re-serializes implicit Git SSH/scp-style URLs (`user@host:path[?query][#fragment]`) that are not standard RFC URL forms.

### Important symbols / configuration
- `gitSSHRegex`:
  - `^([a-zA-Z0-9-_]+)@([a-zA-Z0-9-.]+):(.*?)(?:\?(.*?))?(?:#(.*))?$`
  - Captures user, host, path, optional query, optional fragment.
- `IsImplicitSSHTransport(s string) bool`:
  - Regex-based detector for scp-style transport.
- `type SCPStyleURL`:
  - Fields: `User`, `Host`, `Path`, `Query`, `Fragment`.
- `ParseSCPStyleURL(raw string) (*SCPStyleURL, error)`:
  - Validates via regex; parses query using `url.ParseQuery`.
  - Wraps query parse errors with context.
- `(u *SCPStyleURL) String() string`:
  - Reconstructs canonical scp-style string with encoded query and optional fragment.

### Dependencies
- Stdlib: `fmt`, `net/url`, `regexp`.
- External errors helper: `github.com/pkg/errors`.

### Integration role
Acts as normalization/parsing glue for Git/SSH source references in BuildKit paths where users may provide implicit SSH URLs instead of explicit `ssh://...` URLs.

### Risks / edge cases
- Regex is strict:
  - Username limited to `[a-zA-Z0-9-_]+`.
  - Host limited to `[a-zA-Z0-9-.]+` (no IPv6 literals, no unusual host chars).
- Path capture is permissive but simplistic; unusual scp syntaxes may parse unexpectedly.
- `Query.Encode()` in `String()` may reorder parameters compared with original raw input.
- Does not support password/userinfo variants beyond username.

### Study notes
- This is a compatibility parser, not a full SSH URL parser.
- Useful to compare with caller expectations for accepted Git remote forms before widening regex constraints.

