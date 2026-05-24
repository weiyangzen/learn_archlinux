### `sources/security/gnutls/doc/credentials/dhparams/rfc2409-group-1-768.pem`
- **Purpose**: PKCS#3 DH parameters for RFC 2409 Oakley Group 1 (768-bit MODP).
- **Important symbols/config**: Prime `p` (768-bit), generator `g=2` (`...AgEC` tail).
- **Dependencies**: Parsed by DH-parameter import code (e.g., PKCS#3 PEM readers in TLS/crypto tooling).
- **Integration role**: Legacy interoperability sample in GnuTLS credential docs.
- **Risks**: 768-bit DH is obsolete/insecure against modern attackers.
- **Study notes**: Keep only for historical testing; should be disabled in production profiles.

### `sources/security/gnutls/doc/credentials/dhparams/rfc2409-group-2-1024.pem`
- **Purpose**: RFC 2409 Oakley Group 2 (1024-bit MODP) DH parameters.
- **Important symbols/config**: `p` 1024-bit, `g=2`.
- **Dependencies**: Same PEM/ASN.1 DH parameter loaders.
- **Integration role**: Compatibility fixture for older IPsec/TLS-era groups.
- **Risks**: 1024-bit DH is below current security recommendations.
- **Study notes**: Useful for regression/interoperability tests only.

### `sources/security/gnutls/doc/credentials/dhparams/rfc3526-group-14-2048.pem`
- **Purpose**: RFC 3526 Group 14 (2048-bit MODP).
- **Important symbols/config**: Safe-prime MODP set, `g=2`.
- **Dependencies**: DH parameter import + finite-field DH key exchange paths.
- **Integration role**: Baseline stronger MODP group example.
- **Risks**: Still heavier than ECDHE; policy may prefer RFC 7919 FFDHE for TLS.
- **Study notes**: Common legacy “acceptable minimum” DH size.

### `sources/security/gnutls/doc/credentials/dhparams/rfc3526-group-15-3072.pem`
- **Purpose**: RFC 3526 Group 15 (3072-bit MODP).
- **Important symbols/config**: `p` 3072-bit, `g=2`.
- **Dependencies**: Same DH finite-field stack.
- **Integration role**: Higher-security static-known MODP option.
- **Risks**: CPU cost increases substantially vs 2048.
- **Study notes**: Good for policy tiers needing >112-bit security margin.

### `sources/security/gnutls/doc/credentials/dhparams/rfc3526-group-16-4096.pem`
- **Purpose**: RFC 3526 Group 16 (4096-bit MODP).
- **Important symbols/config**: `p` 4096-bit, `g=2`.
- **Dependencies**: Big-number exponentiation performance becomes important.
- **Integration role**: Very strong classic MODP profile.
- **Risks**: Handshake latency/DoS surface from expensive FFDHE operations.
- **Study notes**: Usually overkill unless strict policy requires it.

### `sources/security/gnutls/doc/credentials/dhparams/rfc3526-group-17-6144.pem`
- **Purpose**: RFC 3526 Group 17 (6144-bit MODP).
- **Important symbols/config**: `p` 6144-bit, `g=2`.
- **Dependencies**: High-cost big-int operations and parameter validation paths.
- **Integration role**: Ultra-large MODP example.
- **Risks**: Major performance and compatibility penalties.
- **Study notes**: Primarily policy/compliance edge case, not common default.

### `sources/security/gnutls/doc/credentials/dhparams/rfc3526-group-18-8192.pem`
- **Purpose**: RFC 3526 Group 18 (8192-bit MODP).
- **Important symbols/config**: `p` 8192-bit, `g=2`.
- **Dependencies**: Maximal finite-field DH support and limits handling.
- **Integration role**: Stress/high-security fixture.
- **Risks**: Very high CPU cost; potential handshake timeout issues.
- **Study notes**: Best treated as test/extreme profile artifact.

### `sources/security/gnutls/doc/credentials/dhparams/rfc3526-group-5-1536.pem`
- **Purpose**: RFC 3526 Group 5 (1536-bit MODP).
- **Important symbols/config**: `p` 1536-bit, `g=2`.
- **Dependencies**: Standard DH param loader.
- **Integration role**: Transitional legacy group between 1024 and 2048 eras.
- **Risks**: Generally considered weak by modern standards.
- **Study notes**: Keep for backward compatibility testing, not deployment.

### `sources/security/gnutls/doc/credentials/dhparams/rfc5054-1024.pem`
- **Purpose**: RFC 5054 SRP-related 1024-bit group parameters.
- **Important symbols/config**: Non-RFC3526 prime set; `g=2`.
- **Dependencies**: SRP-DH or generic DH parameter consumers.
- **Integration role**: Supports SRP standardized groups in docs/tests.
- **Risks**: 1024-bit security is insufficient today.
- **Study notes**: Legacy SRP interoperability fixture.

### `sources/security/gnutls/doc/credentials/dhparams/rfc5054-1536.pem`
- **Purpose**: RFC 5054 SRP 1536-bit group.
- **Important symbols/config**: 1536-bit `p`, `g=2`.
- **Dependencies**: Same SRP/DH parsing and usage paths.
- **Integration role**: Mid-tier SRP legacy parameter example.
- **Risks**: Below current recommended strength.
- **Study notes**: Historical compatibility only.

### `sources/security/gnutls/doc/credentials/dhparams/rfc5054-2048.pem`
- **Purpose**: RFC 5054 SRP 2048-bit group.
- **Important symbols/config**: 2048-bit `p`, `g=2`.
- **Dependencies**: SRP group selection and DH math.
- **Integration role**: Stronger SRP preset for compatibility.
- **Risks**: SRP itself is uncommon in modern TLS deployments.
- **Study notes**: Relevant when maintaining SRP support legacy.

### `sources/security/gnutls/doc/credentials/dhparams/rfc5054-3072.pem`
- **Purpose**: RFC 5054 3072-bit SRP/DH group.
- **Important symbols/config**: Large MODP prime, **`g=5`** (`...AgEF` tail).
- **Dependencies**: Must correctly handle generator values beyond `2`.
- **Integration role**: Validates non-default generator handling in stack.
- **Risks**: Misassumptions in code/tests if `g` is hardcoded to `2`.
- **Study notes**: Important edge case for parser/validation logic.

### `sources/security/gnutls/doc/credentials/dhparams/rfc5054-4096.pem`
- **Purpose**: RFC 5054 4096-bit SRP/DH group.
- **Important symbols/config**: `p` 4096-bit, `g=5`.
- **Dependencies**: Same as above plus high-cost math path.
- **Integration role**: Large SRP group with non-2 generator.
- **Risks**: Performance + generator-handling correctness.
- **Study notes**: Good for robustness testing of DH param import/use.

### `sources/security/gnutls/doc/credentials/dhparams/rfc5054-6144.pem`
- **Purpose**: RFC 5054 6144-bit SRP/DH group.
- **Important symbols/config**: `p` 6144-bit, `g=5`.
- **Dependencies**: Big-number limits and timeout-sensitive operations.
- **Integration role**: Extreme-size SRP parameter fixture.
- **Risks**: Significant CPU overhead; potential operational impracticality.
- **Study notes**: Mostly stress/compatibility scenario.

### `sources/security/gnutls/doc/credentials/dhparams/rfc5054-8192.pem`
- **Purpose**: RFC 5054 8192-bit SRP/DH group.
- **Important symbols/config**: `p` 8192-bit, **`g=19`** (`...wIBEw==` tail).
- **Dependencies**: Correct ASN.1 integer parsing for multi-byte generator values.
- **Integration role**: Strongest SRP preset; broad generator-value coverage.
- **Risks**: Extreme performance cost; rare real-world use.
- **Study notes**: Valuable parser/validation edge case (`g` not 2/5).

### `sources/security/gnutls/doc/credentials/dhparams/rfc5114-group-22-1024.pem`
- **Purpose**: RFC 5114 Group 22 (1024-bit `p`, 160-bit subgroup order context in spec).
- **Important symbols/config**: Includes explicit large generator value (not small `2/5` style).
- **Dependencies**: Consumer must trust standardized fixed parameters.
- **Integration role**: Alternative standardized DH groups beyond RFC2409/3526.
- **Risks**: 1024-bit size is weak; RFC5114 groups have historical trust/interoperability debate.
- **Study notes**: Useful to test support for non-safe-prime-style conventional groups.

### `sources/security/gnutls/doc/credentials/dhparams/rfc5114-group-23-2048.pem`
- **Purpose**: RFC 5114 Group 23 (2048-bit family).
- **Important symbols/config**: Fixed `p` + large explicit `g`.
- **Dependencies**: Same fixed-group parsing/validation route.
- **Integration role**: Broader DH group catalog support.
- **Risks**: Less commonly deployed than FFDHE; policy mismatch possible.
- **Study notes**: Important interoperability artifact, especially with legacy standards implementations.

### `sources/security/gnutls/doc/credentials/dhparams/rfc5114-group-24-2048.pem`
- **Purpose**: RFC 5114 Group 24 (2048-bit variant).
- **Important symbols/config**: Distinct RFC5114 parameter set with explicit generator.
- **Dependencies**: Same as Group 23.
- **Integration role**: Completes RFC5114 trio coverage.
- **Risks**: Operational rarity and possible admin confusion vs FFDHE/RFC3526 naming.
- **Study notes**: Keep clearly labeled to avoid accidental production selection.

### `sources/security/gnutls/doc/credentials/dhparams/rfc7919-ffdhe2048.pem`
- **Purpose**: RFC 7919 FFDHE2048 standardized TLS finite-field group.
- **Important symbols/config**: `p` from FFDHE registry, `g=2`.
- **Dependencies**: TLS named-group negotiation and FFDHE parameter mapping.
- **Integration role**: Modern preferred finite-field baseline for TLS if FFDHE is used.
- **Risks**: Still slower than ECDHE; must enforce strong ciphersuite policy.
- **Study notes**: Prefer over ad-hoc custom DH params in TLS deployments.

### `sources/security/gnutls/doc/credentials/dhparams/rfc7919-ffdhe3072.pem`
- **Purpose**: RFC 7919 FFDHE3072.
- **Important symbols/config**: Standardized 3072-bit `p`, `g=2`.
- **Dependencies**: Named-group compatibility between client/server.
- **Integration role**: Stronger modern FFDHE option.
- **Risks**: Higher handshake cost than 2048.
- **Study notes**: Good security/performance tradeoff for high-assurance FFDHE use.

### `sources/security/gnutls/doc/credentials/dhparams/rfc7919-ffdhe4096.pem`
- **Purpose**: RFC 7919 FFDHE4096.
- **Important symbols/config**: 4096-bit standardized group, `g=2`.
- **Dependencies**: Big-int performance and TLS group support checks.
- **Integration role**: High-strength standardized FFDHE profile.
- **Risks**: CPU-heavy under high connection rates.
- **Study notes**: Usually niche compared with ffdhe2048/3072.

### `sources/security/gnutls/doc/credentials/dhparams/rfc7919-ffdhe6144.pem`
- **Purpose**: RFC 7919 FFDHE6144.
- **Important symbols/config**: Very large named FFDHE group, `g=2`.
- **Dependencies**: Limits/timeouts/handshake tuning become relevant.
- **Integration role**: Extreme-strength standards-based option.
- **Risks**: Potential operational instability from expensive key exchange.
- **Study notes**: Primarily policy-driven or test-only in most environments.

### `sources/security/gnutls/doc/credentials/dhparams/rfc7919-ffdhe8192.pem`
- **Purpose**: RFC 7919 FFDHE8192.
- **Important symbols/config**: Largest standard FFDHE named group, `g=2`.
- **Dependencies**: Max-size bignum handling and TLS capability negotiation.
- **Integration role**: Completeness/stress artifact for FFDHE support matrix.
- **Risks**: Very high computational cost; rarely practical at scale.
- **Study notes**: Treat as conformance/stress parameter set, not typical default.

### Cross-file study synthesis
- **Purpose pattern**: Repository ships canonical DH parameter PEMs from multiple RFC families for documentation, compatibility, and test coverage.
- **Key config pattern**: Most groups use `g=2`; RFC5054 has `g=2/5/19`; RFC5114 uses large explicit generators.
- **Dependency pattern**: All rely on correct PEM + ASN.1 PKCS#3 DHParameter parsing, big-int validation, and TLS/SRP integration points.
- **Main integration risk**: Accidental use of weak legacy groups (768/1024/1536) or costly huge groups (6144/8192) in production policy.
- **Practical note**: For modern TLS finite-field DH, RFC7919 FFDHE groups are typically the safest interoperability baseline.
