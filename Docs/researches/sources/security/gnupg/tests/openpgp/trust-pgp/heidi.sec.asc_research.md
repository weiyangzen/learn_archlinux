# Research: sources/security/gnupg/tests/openpgp/trust-pgp/heidi.sec.asc

Source group: `group-026506-9a9ff8329ec9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/alice.sec.asc`
- **Purpose:** Secret-key fixture for Alice, matching the trust-root identity used across trust-pgp tests.
- **Important symbols/config:** OpenPGP v4 ECC key (`algo 19`, NIST P-256), UID `Alice <alice@example.org>`, keyid `1BA41538D2E656B5`, fingerprint matches `ALICE` in `common.scm`.
- **Dependencies:** Parsed/imported by `gpg`; paired with Alice public key packets embedded in `scenario*.asc`.
- **Integration role:** Anchor identity for trust calculations; `common.scm` assigns Alice ultimate ownertrust.
- **Risks:** Contains private key material (test-only); accidental reuse outside fixtures would be unsafe.
- **Study notes:** Self-signature is standard certification (`sigclass 0x13`) with normal preference subpackets.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/bobby.sec.asc`
- **Purpose:** Secret-key fixture for Bobby test identity.
- **Important symbols/config:** ECC P-256, UID `Bobby <bobby@example.com>`, keyid `A5BAC3ED125CCAE5`, fingerprint matches `BOBBY`.
- **Dependencies:** Consumed by `gpg` packet import/list operations; corresponds to Bobby pubkey in scenarios.
- **Integration role:** Used as introducer key in scenario chains (especially tsig paths).
- **Risks:** Opaque armored blob is hard to audit manually; trust behavior depends on external scenario signatures, not this file alone.
- **Study notes:** Same key template style as other actors, making scenario deltas attributable to signatures in `scenario*.asc`.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/carol.sec.asc`
- **Purpose:** Secret-key fixture for Carol.
- **Important symbols/config:** ECC P-256, UID `Carol <carol@example.net>`, keyid `1079113AEC1282FD`, fingerprint matches `CAROL`.
- **Dependencies:** GnuPG OpenPGP parser and test harness environment.
- **Integration role:** Mid-chain certifier in scenario 1/3 behavior.
- **Risks:** Private test key in repo; should never be operationally trusted.
- **Study notes:** `.net` UID domain is intentionally useful for scenario4 domain-restricted trust checks.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/common.scm`
- **Purpose:** Shared setup/utilities for trust-pgp tests.
- **Important symbols/config:**  
  - `GPG` redefined without `--always-trust`.  
  - Ownertrust constants: `MARGINALTRUST="4"`, `FULLTRUST="5"`, `ULTIMATETRUST="6"`.  
  - Helpers: `setownertrust`, `updatetrustdb`, `initscenario`.  
  - Key fingerprint constants: `ALICE`, `BOBBY`, `CAROL`, `DAVID`, `FRANK`, `GRACE`, `HEIDI`.
- **Dependencies:** Loads `tests/openpgp/defs.scm`; uses `setup-environment`, `gpg-config`, `call-check`, and `pipe:*` helpers.
- **Integration role:** Standardizes all scenarios: forces trust model to `pgp`, imports selected `scenario*.asc`, sets Alice as ultimate trust root, rebuilds trustdb.
- **Risks:** If trust-model/config semantics change in GnuPG, this setup is the compatibility pressure point.
- **Study notes:** This file is the control plane; scenario files mostly provide data (keys + signature graph).

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/david.sec.asc`
- **Purpose:** Secret-key fixture for David.
- **Important symbols/config:** ECC P-256, UID `David <david@example.org>`, keyid `4CE5BB42E3984000`, fingerprint matches `DAVID`.
- **Dependencies:** GnuPG packet/key import mechanics.
- **Integration role:** Used to model trust-signature delegation behavior in scenario2/3/4.
- **Risks:** Test private key disclosure is expected here but still sensitive by format.
- **Study notes:** `.org` UID is relevant to scenario4 regex-constrained trust signatures.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/frank.sec.asc`
- **Purpose:** Secret-key fixture for Frank.
- **Important symbols/config:** ECC P-256, UID `Frank <frank@example.com>`, keyid `DB9017DBAE6CD0EF`, fingerprint matches `FRANK`.
- **Dependencies:** Parsed by GnuPG; tied to public cert graph in scenarios.
- **Integration role:** Terminal/near-terminal node for testing whether delegated trust propagates.
- **Risks:** Behavior can be misread if one conflates key validity with ownertrust delegation.
- **Study notes:** Frank’s `.com` domain is used in scenario4 mismatch cases.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/grace.sec.asc`
- **Purpose:** Secret-key fixture for Grace.
- **Important symbols/config:** ECC P-256, UID `Grace <grace@example.net>`, keyid `6653A183007F8345`, fingerprint matches `GRACE`.
- **Dependencies:** GnuPG import/list-packets tooling.
- **Integration role:** Endpoint key whose validity changes across scenario1/2/4 as trust propagation changes.
- **Risks:** Regression hotspot: Grace validity often encodes multi-hop policy outcomes.
- **Study notes:** Multiple scenarios assert Grace trust to validate chain depth, marginal thresholds, and domain constraints.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/heidi.sec.asc`
- **Purpose:** Secret-key fixture for Heidi.
- **Important symbols/config:** ECC P-256, UID `Heidi <heidi@example.org>`, keyid `756F1571EDA9184B`, fingerprint matches `HEIDI`.
- **Dependencies:** Used with scenario4 public graph.
- **Integration role:** Additional hop in scenario4 to verify allowed-domain delegated trust path (`David -> Heidi -> Grace`).
- **Risks:** Only appears in scenario4; easy to miss when debugging global trust fixture changes.
- **Study notes:** Introduced specifically for constrained trust-signature domain tests.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/scenario1.asc`
- **Purpose:** Baseline classic Web-of-Trust graph (no trust-signature subpacket 5).
- **Important symbols/config:** Public keys for Alice/Bobby/Carol/David/Frank/Grace plus certification signatures:
  - `Alice -> Bobby`
  - `Bobby -> Carol, David, Frank`
  - `Carol, David, Frank -> Grace`
- **Dependencies:** Imported by `initscenario "scenario1"` and exercised by `trust-pgp-1.scm`.
- **Integration role:** Validates ownertrust thresholds (`marginals-needed`, `completes-needed`) and `max-cert-depth` effects.
- **Risks:** Dense armored bundle; graph changes are difficult to review without packet dumps.
- **Study notes:** Good reference for separating “key validity” from “ownertrust assigned via setownertrust”.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/scenario2.asc`
- **Purpose:** Trust-signature behavior with authorized vs unauthorized delegation.
- **Important symbols/config:** Contains tsigs (`hashed subpkt 5`) and normal certs:
  - `Alice -tsig(depth=1,value=120)-> Bobby`
  - `Bobby -> Carol` (normal cert)
  - `Alice -> David` (normal cert)
  - `David -tsig(depth=1,value=120)-> Frank`
  - `Frank -> Grace` (normal cert)
- **Dependencies:** Imported by `initscenario "scenario2"`, assertions in `trust-pgp-2.scm`.
- **Integration role:** Checks that trust-signature emission authority matters; delegated ownertrust should not propagate from unauthorized emitters.
- **Risks:** Subtle semantics; easy to mistake tsig presence for guaranteed ownertrust delegation.
- **Study notes:** Scenario intentionally mixes tsig and non-tsig edges to isolate delegation rules.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/scenario3.asc`
- **Purpose:** Tests maximum effective depth of trust-signature chains.
- **Important symbols/config:** Tsig chain with depth 2/value 120 on each hop:
  - `Alice -> Bobby -> Carol -> David -> Frank` (all via tsig)
- **Dependencies:** Driven by `trust-pgp-3.scm`.
- **Integration role:** Verifies that deeper hops stop conferring introducer trust even if signatures continue to exist.
- **Risks:** Counterintuitive outcomes (a key may be valid but not trusted as introducer) can hide regressions.
- **Study notes:** Useful minimal case for debugging depth accounting in trustdb evaluation.

## FILE: `sources/security/gnupg/tests/openpgp/trust-pgp/scenario4.asc`
- **Purpose:** Trust signatures with domain-restriction regex constraints.
- **Important symbols/config:** Critical regex subpacket 6 on Alice’s tsigs:
  - `Alice -tsig(depth=2,value=120,regex example\.com)-> Bobby`
  - `Alice -tsig(depth=2,value=120,regex example\.org)-> David`
  - `Bobby -> Carol` (normal cert, expected domain mismatch path)
  - `David -> Frank` (normal cert, expected domain mismatch path)
  - `David -tsig(depth=2,value=120)-> Heidi`
  - `Heidi -> Grace` (normal cert)
- **Dependencies:** Imported by `initscenario "scenario4"`; checked by `trust-pgp-4.scm`.
- **Integration role:** Confirms constrained introducer trust by UID/email-domain matching and allowed-path propagation.
- **Risks:** Regex strings are escaped and embedded as critical subpackets; portability/parser differences can break behavior.
- **Study notes:** Best scenario for studying interaction of trust depth + domain scoping + ordinary cert signatures.

