# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/config/config.go

Source group: `group-033690-7a551128bedf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/resolver/config/config.go`

### Purpose
Defines TOML-deserializable data structures for container registry resolver settings used by BuildKit/Moby vendored code.

### Important symbols / configuration
- `RegistryConfig`
  - `Mirrors []string` (`toml:"mirrors"`): alternate registry endpoints.
  - `PlainHTTP *bool` (`toml:"http"`): tri-state toggle (unset vs true/false) for HTTP transport.
  - `Insecure *bool` (`toml:"insecure"`): tri-state toggle for insecure TLS behavior.
  - `RootCAs []string` (`toml:"ca"`): custom CA bundle paths.
  - `KeyPairs []TLSKeyPair` (`toml:"keypair"`): client cert/key entries.
  - `TLSConfigDir []string` (`toml:"tlsconfigdir"`): directories containing TLS config material.
- `TLSKeyPair`
  - `Key string` (`toml:"key"`): client private key path/content reference.
  - `Certificate string` (`toml:"cert"`): client certificate path/content reference.

### Dependencies
- No explicit imports in this file.
- Implicit dependency on a TOML decoder honoring struct tags.
- Consumed by registry resolver/auth/TLS setup logic elsewhere in BuildKit/Moby.

### Integration role
This is a schema layer: it standardizes how registry transport and trust options are expressed in config files so downstream resolver code can build HTTP/TLS behavior consistently.

### Risks / edge cases
- Pointer booleans (`*bool`) require nil checks; nil likely means “use default.”
- Multiple overlapping TLS inputs (`ca`, `keypair`, `tlsconfigdir`) can conflict if merge/precedence isn’t clear in caller code.
- `Insecure`/`http` combinations can weaken transport security if misconfigured.
- Path validation and secret handling (keys/certs) are not enforced here; must be handled by consumers.

### Study notes
- Confirm where `RegistryConfig` is parsed and how defaults are applied when `PlainHTTP`/`Insecure` are nil.
- Trace precedence between explicit `KeyPairs` and `TLSConfigDir`.
- Verify whether `RootCAs` and key paths are expected as filesystem paths vs inline material in the consuming code.

