## `sources/security/gnutls/tests/test-chains.h` (chunk `00002/00002`)

### Purpose
This chunk defines later test fixtures for X.509 chain validation in GnuTLS and a large `chains[]` test matrix mapping each chain to expected verification outcomes.

### Important Symbols / Configuration
- `cross_signed[]`, `cross_signed_ca[]`:
  - Cross-signing scenario (chain vs trust anchor) used to verify alternate trust-path resolution.
- `many_icas[]`, `many_icas_ca[]`:
  - Deep chain fixture (`Server` + `ICA16..ICA1`) with explicit note: assumes `DEFAULT_MAX_VERIFY_DEPTH == 16`.
- `chains[]`:
  - Central table-driven test definition:
    - `name`
    - `chain`
    - `ca`
    - `verify_flags`
    - `expected_verify_result`
    - `purpose`
    - `expected_time`
    - `notfips`
- Compiler guards:
  - `#pragma GCC diagnostic push/pop` + `-Wunused-variable` suppression around static fixtures.
- Conditional coverage:
  - `#ifdef ENABLE_GOST` adds GOST-specific cases.
- Profile/verification policy knobs heavily used:
  - `GNUTLS_VERIFY_*` flags
  - `GNUTLS_PROFILE_TO_VFLAGS(...)`
  - `GNUTLS_CERT_*` expected result bitmasks
  - Optional key-purpose checks (`GNUTLS_KP_*`).

### Dependencies
- Depends on GnuTLS public constants/macros/types (`time_t`, verification flags/results, profiles, key purposes).
- Depends on many certificate arrays defined earlier in this header (e.g., `v1ca`, `ecc_cert`, `rsa_pss_*`, `nc_*`, etc.).

### Integration Role
- Acts as data source for certificate-chain verification tests (likely consumed by test runner C files that iterate `chains[]`).
- Encodes regression coverage for:
  - historical CVEs
  - weak/legacy algorithm handling
  - profile enforcement
  - name constraints
  - TLS feature constraints
  - unknown critical extensions
  - RSA-PSS parameter validation
  - chain depth and cross-signing behavior.

### Risks
- High brittleness: expected bitmask results are tightly coupled to verifier behavior; internal policy changes can break many cases.
- Time-sensitive semantics rely on `expected_time`; wrong test time context can produce false failures.
- Depth test relies on default max verify depth assumption; config changes can invalidate `"many intermediates - ok"`.
- Large embedded PEM blobs are hard to audit/maintain; comment/data drift is possible.

### Study Notes
- Treat this as a declarative spec for expected verifier behavior under different policy flags.
- For failures, inspect three fields first: `verify_flags`, `expected_verify_result`, `expected_time`.
- For profile-related regressions, compare paired cases (`... ok` vs `... not ok due to profile`) to isolate policy deltas quickly.
