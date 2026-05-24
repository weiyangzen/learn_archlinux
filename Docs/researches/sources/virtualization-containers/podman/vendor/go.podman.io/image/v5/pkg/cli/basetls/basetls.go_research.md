# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/cli/basetls/basetls.go

Source group: `group-035707-2664bdc0e23e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/cli/basetls/basetls.go`

**Purpose**
- Defines a compact, transportable representation of baseline TLS policy (`Config` / `TLSDetailsFile`) for Podman’s vendored `go.podman.io/image` CLI stack.
- Converts user-facing YAML-style settings (min version, cipher suites, named groups) into Go `*tls.Config`.
- Supports RPC-safe serialization via `MarshalText`/`UnmarshalText` (JSON envelope), so callers can pass policy without depending directly on file parsing logic.

**Important symbols / configuration**
- `type TLSDetailsFile`: schema matching `containers-tls-details.yaml(5)` fields:
  - `MinVersion string`
  - `CipherSuites []string`
  - `NamedGroups []string`
- `type Config`:
  - `text TLSDetailsFile` stores canonical textual choices.
  - `config *tls.Config` stores parsed runtime config; may be `nil` when no settings were provided.
- `NewFromTLSDetails(details *TLSDetailsFile)`: orchestrates parsing of all fields; returns `config=nil` if nothing set.
- Version/name mappings:
  - `tlsVersions map[string]uint16` (`"1.0"`..`"1.3"`).
  - `groupsByName map[string]tls.CurveID` including `x25519` and `X25519MLKEM768`.
  - `cipherSuitesByName()` builds lookup from `tls.CipherSuites()` and `tls.InsecureCipherSuites()`.
- Access/serialization APIs:
  - `TLSConfig() *tls.Config` returns cloned config.
  - `MarshalText`/`UnmarshalText` use `marshaledSerialization{Version, Data}` with `Version=1`.

**Dependencies**
- Standard library only: `crypto/tls`, `encoding/json`, `bytes`, `errors`, `fmt`, `slices`.
- No YAML parser here; YAML tags are for external config layer compatibility.

**Integration role**
- Sits between CLI-config ingestion and TLS consumers.
- Intended to be used indirectly through `pkg/cli/basetls/tlsdetails` for CLI integration.
- Provides a stable-enough internal wire format for version-matched components (explicitly not guaranteed for older consumers).

**Risks / edge cases**
- Strict value matching for versions/cipher/group names; unknown names hard-fail.
- `CipherSuites == nil` means “unset”, but empty slice means “explicitly set empty” (may lead to restrictive/invalid runtime behavior depending on TLS defaults and consumer expectations).
- Named group mapping is curated, not exhaustive of all potential Go/registry groups.
- JSON parser is partially strict (`DisallowUnknownFields`, rejects trailing objects) but comments note future hardening still needed (e.g., duplicate-field rejection, stricter case handling).
- Compatibility is one-way cautious: consumer must not be older than producer.

**Study notes**
- `configChanged` sentinel is important: distinguishes “no TLS policy provided” from “policy provided but minimal”.
- `TLSConfig()` cloning protects internal state from caller mutation.
- Serialized form intentionally uses JSON (backend-friendly) while external operator-facing format remains YAML.

