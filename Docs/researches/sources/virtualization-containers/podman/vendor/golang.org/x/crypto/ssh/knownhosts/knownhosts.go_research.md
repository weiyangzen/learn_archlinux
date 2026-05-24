# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/knownhosts/knownhosts.go

Source group: `group-035816-a9c6d1518b92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/knownhosts/knownhosts.go`

**Purpose**
- Implements OpenSSH `known_hosts` parsing, matching, and line generation for Go SSH clients.
- Produces `ssh.HostKeyCallback` via `New(...)` so client connections can enforce host-key trust, detect mismatch, and honor revocations/host cert authorities.

**Important symbols / configuration**
- `hostKeyDB`: in-memory DB with `lines []keyDBLine` and `revoked map[string]*KnownKey`.
- `KnownKey`: captures `Key`, `Filename`, `Line` for diagnostics.
- `KeyError`: `Want` empty => unknown host; non-empty => mismatch (possible MITM).
- `RevokedError`: returned when remote key is explicitly revoked.
- `New(files ...string)`: reads known_hosts files and wires callbacks into `ssh.CertChecker`:
  - `IsHostAuthority`
  - `IsRevoked`
  - `HostKeyFallback` (`db.check`)
- Markers:
  - `@cert-authority`
  - `@revoked`
- Matching:
  - Plain patterns: `newHostnameMatcher`, `hostPatterns.match`, optional negation with `!`.
  - Wildcards: `wildcardMatch` supports `*` and `?` (not filesystem-separator aware).
  - Hashed hosts: `newHashedHost`, `hashedHost.match` with OpenSSH-style `|1|salt|hash`.
- Address normalization:
  - `Normalize(address)` defaults missing port to `22`, strips IPv6 brackets, emits bare host for port `22`, `"[host]:port"` otherwise.
  - `Line(addresses, key)` serializes output line for appending to known_hosts.

**Dependencies**
- Standard lib: parsing/scanning (`bufio`, `bytes`, `strings`, `net`, `io`, `os`), encoding (`base64`), crypto (`hmac`, `sha1`, `rand`), errors/format.
- External: `golang.org/x/crypto/ssh` (`PublicKey`, `Certificate`, `CertChecker`, parsing/serialization).

**Integration role**
- Sits on SSH connection trust path: called during host key verification in `ssh.ClientConfig.HostKeyCallback`.
- Supports both direct host keys and certificate authority host keys.
- Maintains OpenSSH compatibility for file format, wildcard semantics, and hashed-host representation.

**Risks / edge cases**
- `wildcardMatch` is recursive/backtracking; hostile long patterns/inputs may cause high CPU.
- `bufio.Scanner` default token limit can fail on unusually long known_hosts lines.
- Hashed-host support is fixed to hash type `"1"` (HMAC-SHA1), matching OpenSSH behavior but not algorithm-agile.
- `HashHostname` panics if `crypto/rand` fails.
- `check` prefers explicit `address` over `remote.String()`; caller correctness affects matching behavior.
- `Normalize` behavior affects hashed match input; non-standard address forms may transform minimally.

**Study notes**
- Trust outcome in `checkAddr` is “match any accepted key for matched host pattern”; otherwise returns `KeyError` with all candidate keys.
- Revocation check is by serialized key bytes map lookup (`string(key.Marshal())`), done before host matching.
- Cert verification path is split: authority/revocation through `CertChecker` callbacks, fallback to plain host-key DB check.

