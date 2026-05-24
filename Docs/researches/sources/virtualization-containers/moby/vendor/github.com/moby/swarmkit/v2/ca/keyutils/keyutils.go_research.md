# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/keyutils/keyutils.go

Source group: `group-033786-c05c595c8750`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/keyutils/keyutils.go`

**Purpose**
Utility layer for private-key parsing/encryption/decryption that switches behavior based on FIPS mode:
- Always supports PKCS#8 (encrypted or unencrypted).
- Rejects PKCS#1 operations when FIPS is enabled.

**Important symbols / configuration**
- `Formatter` interface: abstraction for key operations:
  - `ParsePrivateKeyPEMWithPassword`
  - `DecryptPEMBlock`
  - `EncryptPEMBlock`
- `ErrFIPSUnsupportedKeyFormat`: returned when PKCS#1 is used under FIPS.
- `Default` (`fips: false`) and `FIPS` (`fips: true`): prebuilt strategy instances.
- `utils{fips bool}`: concrete implementation controlling policy.
- `IsPKCS8(derBytes []byte)`: classifies DER bytes as PKCS#8 (plain parse or encrypted PKCS#8 probe).
- `IsEncryptedPEMBlock`: union check across PKCS#8 and legacy x509 PEM encryption detection.

**Dependencies**
- Stdlib: `crypto`, `crypto/x509`, `encoding/pem`, `crypto/rand`, `errors`.
- External:
  - `github.com/moby/swarmkit/v2/ca/pkcs8` for PKCS#8 parse/encrypt/decrypt + encrypted-block detection.
  - `github.com/cloudflare/cfssl/helpers` for non-FIPS PKCS#1-compatible key parsing.

**Integration role**
- Acts as a policy gate between caller code and concrete key-format handlers.
- Centralizes FIPS compliance logic so upstream CA/key-management paths can use one interface (`Formatter`) rather than branching on format/mode themselves.

**Risks / edge cases**
- `IsPKCS8` heuristic uses DER bytes only; wrong/malformed input classification can route to wrong parser path.
- `pem.Decode` failure gives generic `"Could not parse PEM"`; limited diagnostics.
- FIPS rejection is format-based, not algorithm-strength based.
- `EncryptPEMBlock` non-FIPS path hardcodes PEM type `"EC PRIVATE KEY"` and AES-256 for PKCS#1-style encryption; assumes EC key material compatibility.

**Study notes**
- Key design pattern: “detect format first, then enforce policy.”
- FIPS mode in this file means “PKCS#8-only” behavior.
- `Formatter` abstraction suggests easy injection/mocking and clean separation of compliance policy from call sites.

