# Research: sources/security/openssl/test/ct/log_list.cnf

Source group: `group-027112-96cf9a1b17b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/ct/log_list.cnf`

**Purpose**  
Test fixture defining a CT log set for OpenSSL `test/ct` cases: log names, human-readable descriptions, and base64-encoded public keys.

**Important symbols/configuration**  
- `enabled_logs=...`: ordered allowlist of log sections that should be loaded.  
- `config_diagnostics = 1`: fail-fast parsing/validation in config handling.  
- Per-log sections (`[test]`, `[pilot]`, etc.): each provides `description` and `key`.  
- Key types vary (mostly ECDSA keys; `venafi` is RSA), which exercises algorithm diversity.

**Dependencies**  
- OpenSSL config parser (`NCONF`-style `.cnf` semantics).  
- CT log-store logic that loads log metadata and computes log IDs from keys.  
- Test harnesses under `test/ct` that consume this file as static input.

**Integration role**  
Acts as the canonical in-repo CT log source for unit/integration tests validating log loading, key parsing, and SCT-to-log matching behavior.

**Risks**  
- Real-world logs here are historical; if treated as “current trust” outside tests, results would be misleading.  
- Editing `enabled_logs` without matching sections breaks deterministic test coverage.  
- `config_diagnostics = 1` makes minor format errors hard-fail, which is good for correctness but brittle for manual edits.

**Study notes**  
- Trace where this file is opened in `test/ct` to see exact mapping path from `key` -> computed Log ID.  
- Compare with SCT fixtures (like `tls1.sct`) to confirm which configured log key matches each SCT Log ID.

---

## `sources/security/openssl/test/ct/tls1.sct`

**Purpose**  
Serialized/pretty-printed SCT fixture used to validate SCT parsing and signature metadata handling in CT tests.

**Important symbols/configuration**  
- `Version: v1 (0x0)`: RFC6962 v1 SCT format.  
- `Log ID`: 32-byte identifier (hash-derived from a CT log public key).  
- `Timestamp: Apr 5, 2013 GMT`: fixed historical issuance time for deterministic assertions.  
- `Extensions: none`: baseline/no-extension case.  
- `Signature: ecdsa-with-SHA256` plus DER-encoded signature bytes.

**Dependencies**  
- OpenSSL CT SCT parser/decoder and ASN.1/DER handling for signatures.  
- CT verification paths that resolve `Log ID` against loaded log keys (e.g., from `log_list.cnf`).

**Integration role**  
Provides a stable known-good SCT sample for regression tests around field decoding, formatting, and cryptographic metadata interpretation.

**Risks**  
- If the paired log list/key material changes, Log ID resolution tests can fail even if parsing is correct.  
- Text fixture format is sensitive to spacing/line breaks if tests assert exact output.

**Study notes**  
- Verify whether tests assert structural fields only or exact textual rendering.  
- Cross-check this SCT’s `Log ID` against computed IDs from `log_list.cnf` keys to identify intended log pairing.

