# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/cli/basetls/basetls.go

Source group: `group-037516-898f83385dd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/cli/basetls/basetls.go`

### Purpose
Provides a small, serializable abstraction (`Config`) for “base TLS policy” settings (min TLS version, cipher suites, named groups) that originate from `containers-tls-details.yaml(5)`, and converts them into a runtime `*tls.Config`.

### Important symbols and configuration
- `type TLSDetailsFile`
  - User-facing/config-facing fields:
    - `MinVersion string`
    - `CipherSuites []string`
    - `NamedGroups []string`
  - YAML tags indicate this mirrors config file schema.
- `type Config`
  - Internal dual representation:
    - `text TLSDetailsFile` (original normalized text values)
    - `config *tls.Config` (parsed runtime form)
  - `TLSConfig()` returns cloned config or `nil` when no settings were provided.
- `NewFromTLSDetails(details *TLSDetailsFile)`
  - Parses in sequence: `parseMinVersion`, `parseCipherSuites`, `parseNamedGroups`.
  - Tracks whether any field changed; keeps `config=nil` if no settings are set.
- Version/name maps:
  - `tlsVersions` string→`tls` version constants (`"1.0"`..`"1.3"`).
  - `groupsByName` IANA-style group name→`tls.CurveID` (includes `X25519MLKEM768`).
- Serialization for RPC/transport:
  - `MarshalText` / `UnmarshalText` use JSON wrapper `marshaledSerialization{Version, Data}` (versioned with `marshaledSerializationVersion1`).
  - Decoder is strict on unknown fields and rejects trailing data.

### Dependencies
- Stdlib only: `crypto/tls`, `encoding/json`, `bytes`, `errors`, `fmt`, `slices`.
- `tls.CipherSuites()` + `tls.InsecureCipherSuites()` are used to resolve suite names dynamically from Go runtime.
- No direct YAML parsing here; assumes upstream parsing into `TLSDetailsFile`.

### Integration role
- Acts as boundary between CLI/config-layer TLS policy and backend/runtime TLS setup.
- Designed for version-matched internal RPC transport (via text marshal/unmarshal), while encouraging consumers to use resulting `*tls.Config` instead of coupling to this package type.
- Returned clone from `TLSConfig()` prevents accidental mutation of stored baseline settings.

### Risks / edge cases
- **Version coupling:** Explicit note that consumer must not be older than producer; serialized format is only semi-stable.
- **Strict validation failures:** Unknown TLS version/cipher/group names fail fast (`unrecognized ...` errors).
- **Go-version sensitivity:** Available cipher suites/groups (notably post-quantum group constant presence/behavior) depend on Go’s `crypto/tls` support.
- **Nil vs empty semantics:** Parsing logic treats `nil` slices as “unset”; empty-but-present slices still mark config as changed and may intentionally set empty preferences.
- **JSON parser strictness is partial:** Unknown fields are blocked, but comment suggests future hardening (duplicate field/case strictness not fully enforced yet).

### Study notes
- Good example of maintaining both human-config and runtime representations to support deterministic re-serialization without reverse-formatting logic.
- The `configChanged` pattern is important: it preserves a meaningful “no policy override” state via `nil`.
- Mapping by IANA names improves config ergonomics but requires careful compatibility tracking with Go TLS constants over time.

