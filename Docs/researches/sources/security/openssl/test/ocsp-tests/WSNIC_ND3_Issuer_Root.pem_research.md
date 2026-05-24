# Research: sources/security/openssl/test/ocsp-tests/WSNIC_ND3_Issuer_Root.pem

Source group: `group-027117-fbc9a18a24fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/ocsp-tests/D1.ors`
Purpose: baseline **valid delegated** OCSP response for “Intermediate CA -> EE” case.  
Important symbols/config: contains OCSP `BasicResponse` with delegated responder cert chain embedded, issuer hashes, serial, `thisUpdate/nextUpdate`, and response signature.  
Dependencies/integration/risk/study: decoded by `openssl base64 -d` then verified in `80-test_ocsp.t`; anchors delegated-responder success path, so any byte drift can break multiple negative/positive comparisons.

### `sources/security/openssl/test/ocsp-tests/D1_Cert_EE.pem`
Purpose: end-entity certificate used by D1 scenario (GlobalSign EV leaf).  
Important symbols/config: leaf subject/SANs, issuer points to GlobalSign EV G2 intermediate.  
Dependencies/integration/risk/study: fixture for delegated response content consistency; useful for mapping serial/hash values inside `D1.ors`.

### `sources/security/openssl/test/ocsp-tests/D1_Issuer_ICA.pem`
Purpose: issuer (intermediate CA) for D1 delegated test.  
Important symbols/config: CA cert with signing/keyCertSign usage and OCSP/AIA metadata.  
Dependencies/integration/risk/study: passed as `-CAfile`/`-verify_other` input in `80-test_ocsp.t`; trust anchor choice drives responder cert chain validation behavior.

### `sources/security/openssl/test/ocsp-tests/D2.ors`
Purpose: baseline **valid delegated** OCSP response for “Root CA -> Intermediate CA”.  
Important symbols/config: delegated responder cert for GlobalSign root responder path; OCSP response over intermediate serial.  
Dependencies/integration/risk/study: validates delegated status checks where target cert is itself a CA cert.

### `sources/security/openssl/test/ocsp-tests/D2_Cert_ICA.pem`
Purpose: intermediate CA certificate being status-checked in D2 flows.  
Important symbols/config: GlobalSign Root R2-signed intermediate with CA extensions.  
Dependencies/integration/risk/study: bridges root-issued OCSP checks; helps verify issuer-name/hash linkage in `D2.ors`.

### `sources/security/openssl/test/ocsp-tests/D2_Issuer_Root.pem`
Purpose: root issuer certificate for D2 scenario.  
Important symbols/config: self-signed GlobalSign root with CA constraints.  
Dependencies/integration/risk/study: core trust material for D2 and many mutation variants; mutation tests compare behavior when this role is tampered.

### `sources/security/openssl/test/ocsp-tests/D3.ors`
Purpose: baseline **valid delegated** OCSP response for “Root CA -> EE” path (CAcert family).  
Important symbols/config: delegated responder certificate embedded; OCSP response for end-entity serial.  
Dependencies/integration/risk/study: anchors delegated success path in a different PKI corpus than D1/D2 (CAcert instead of GlobalSign/Comodo).

### `sources/security/openssl/test/ocsp-tests/D3_Cert_EE.pem`
Purpose: EE certificate for D3 (CAcert-issued leaf).  
Important symbols/config: SAN-rich leaf, issuer CAcert root chain.  
Dependencies/integration/risk/study: used to correlate D3 serial and issuer hashes during response analysis.

### `sources/security/openssl/test/ocsp-tests/D3_Issuer_Root.pem`
Purpose: issuer/root fixture for D3 family.  
Important symbols/config: file contains multiple certificates (CAcert root + class 3 root material).  
Dependencies/integration/risk/study: multi-cert PEM can affect verification path-building expectations; good study point for chain selection edge cases.

### `sources/security/openssl/test/ocsp-tests/ISDOSC_D1.ors`
Purpose: negative fixture: invalid signature on delegated OCSP signing cert (D1 family).  
Important symbols/config: OCSP response structurally similar to D1 but delegated signer cert signature is corrupted.  
Dependencies/integration/risk/study: expected failure in `80-test_ocsp.t` (with and without `-no_cert_checks`), exercising strict delegated-signer cert validation.

### `sources/security/openssl/test/ocsp-tests/ISDOSC_D2.ors`
Purpose: same fault class as above for D2 delegated scenario.  
Important symbols/config: corrupted delegated signer cert signature with root->intermediate status context.  
Dependencies/integration/risk/study: ensures failure is invariant across certificate depth/type.

### `sources/security/openssl/test/ocsp-tests/ISDOSC_D3.ors`
Purpose: same fault class for D3 delegated scenario.  
Important symbols/config: delegated signer cert signature mismatch in CAcert-based corpus.  
Dependencies/integration/risk/study: cross-PKI robustness check for delegated cert-signature validation logic.

### `sources/security/openssl/test/ocsp-tests/ISIC_D1_Issuer_ICA.pem`
Purpose: issuer cert fixture with **invalid signature** for D1 issuer role.  
Important symbols/config: structurally looks like normal issuer cert but signature intentionally bad.  
Dependencies/integration/risk/study: in tests this still passes because cert is explicitly trusted as `-CAfile`; demonstrates trust-anchor bypass of issuer signature verification.

### `sources/security/openssl/test/ocsp-tests/ISIC_D2_Issuer_Root.pem`
Purpose: invalid-signature issuer root for D2.  
Important symbols/config: root cert bytes altered to break signature validity.  
Dependencies/integration/risk/study: proves explicit trust file can override chain signature integrity checks for this command mode.

### `sources/security/openssl/test/ocsp-tests/ISIC_D3_Issuer_Root.pem`
Purpose: invalid-signature issuer root for D3.  
Important symbols/config: CAcert-root style cert with signature tampering.  
Dependencies/integration/risk/study: same semantic as ISIC_D1/D2 across alternative PKI dataset.

### `sources/security/openssl/test/ocsp-tests/ISIC_ND1_Issuer_ICA.pem`
Purpose: invalid-signature issuer cert for non-delegated ND1 path.  
Important symbols/config: Comodo EV intermediate with altered signature bytes.  
Dependencies/integration/risk/study: expected success in tests due direct trust; key teaching case for “trust source vs signature validity” behavior.

### `sources/security/openssl/test/ocsp-tests/ISIC_ND2_Issuer_Root.pem`
Purpose: invalid-signature issuer root for ND2 non-delegated chain.  
Important symbols/config: Comodo root with signature corruption.  
Dependencies/integration/risk/study: validates same trust behavior on root-level status checks.

### `sources/security/openssl/test/ocsp-tests/ISIC_ND3_Issuer_Root.pem`
Purpose: invalid-signature issuer root for ND3 dataset.  
Important symbols/config: AddTrust root-form cert with altered signature.  
Dependencies/integration/risk/study: catches differences in parser/path logic across older root formats.

### `sources/security/openssl/test/ocsp-tests/ISOP_D1.ors`
Purpose: negative fixture: invalid OCSP response signature (delegated D1).  
Important symbols/config: response body mostly valid; outer signature is intentionally wrong.  
Dependencies/integration/risk/study: must fail before deeper semantic checks; good boundary for signature-first validation ordering.

### `sources/security/openssl/test/ocsp-tests/ISOP_D2.ors`
Purpose: invalid OCSP response signature for D2 delegated case.  
Important symbols/config: same mutation family as ISOP_D1 in root->intermediate context.  
Dependencies/integration/risk/study: ensures consistent rejection regardless target cert type.

### `sources/security/openssl/test/ocsp-tests/ISOP_D3.ors`
Purpose: invalid OCSP response signature for D3 delegated case.  
Important symbols/config: signature corruption in CAcert corpus.  
Dependencies/integration/risk/study: regression guard for responder signature verification.

### `sources/security/openssl/test/ocsp-tests/ISOP_ND1.ors`
Purpose: invalid OCSP response signature for ND1 non-delegated case.  
Important symbols/config: responder is issuer (non-delegated), but response signature broken.  
Dependencies/integration/risk/study: isolates response-signature logic independent of delegated cert path rules.

### `sources/security/openssl/test/ocsp-tests/ISOP_ND2.ors`
Purpose: invalid OCSP response signature for ND2 non-delegated case.  
Important symbols/config: same mutation on root->intermediate status record.  
Dependencies/integration/risk/study: catches inconsistencies in non-delegated CA-level responses.

### `sources/security/openssl/test/ocsp-tests/ISOP_ND3.ors`
Purpose: invalid OCSP response signature for ND3 non-delegated case.  
Important symbols/config: signature broken over AddTrust/Comodo-like corpus.  
Dependencies/integration/risk/study: broadens negative coverage to alternate issuer formats.

### `sources/security/openssl/test/ocsp-tests/ND1.ors`
Purpose: baseline **valid non-delegated** OCSP response for “Intermediate CA -> EE”.  
Important symbols/config: responderID corresponds to issuer; contains issuerNameHash/issuerKeyHash and status interval.  
Dependencies/integration/risk/study: canonical positive fixture for many mutation families (`WINH/WIKH/WRID` etc).

### `sources/security/openssl/test/ocsp-tests/ND1_Cert_EE.pem`
Purpose: EE certificate under Comodo EV intermediate for ND1 tests.  
Important symbols/config: leaf `secure.comodo.com` cert with EV subject fields and AIA/CRL extensions.  
Dependencies/integration/risk/study: serial/issuer relation ties directly to ND1 response entry.

### `sources/security/openssl/test/ocsp-tests/ND1_Cross_Root.pem`
Purpose: cross-root trust input for 3-level hierarchy test variant.  
Important symbols/config: AddTrust External CA Root certificate.  
Dependencies/integration/risk/study: used with `ND1_Issuer_ICA-Cross.pem` to test alternate path-building and issuer-hint behavior.

### `sources/security/openssl/test/ocsp-tests/ND1_Issuer_ICA-Cross.pem`
Purpose: untrusted chain file for ND1 cross-signing scenario.  
Important symbols/config: includes Comodo EV intermediate plus additional cross-signed Comodo CA cert.  
Dependencies/integration/risk/study: drives `-verify_other` chain construction; ordering/content can change selected path.

### `sources/security/openssl/test/ocsp-tests/ND1_Issuer_ICA.pem`
Purpose: default issuer cert for ND1.  
Important symbols/config: Comodo EV intermediate CA cert.  
Dependencies/integration/risk/study: primary trust material for ND1 and many mutant response tests.

### `sources/security/openssl/test/ocsp-tests/ND2.ors`
Purpose: baseline valid non-delegated response for “Root CA -> Intermediate CA”.  
Important symbols/config: responderID aligns to root issuer; status entry targets intermediate serial.  
Dependencies/integration/risk/study: canonical CA-cert status verification path for non-delegated mode.

### `sources/security/openssl/test/ocsp-tests/ND2_Cert_ICA.pem`
Purpose: target intermediate CA cert for ND2 dataset.  
Important symbols/config: Comodo certificate authority cert with CA extensions.  
Dependencies/integration/risk/study: used to verify OCSP status for subordinate CAs (not leaf only).

### `sources/security/openssl/test/ocsp-tests/ND2_Issuer_Root.pem`
Purpose: root issuer for ND2.  
Important symbols/config: Comodo Certification Authority root cert.  
Dependencies/integration/risk/study: also reused by many ND2 mutation tests (`ISOP/WINH/WIKH/WRID/...`).

### `sources/security/openssl/test/ocsp-tests/ND3.ors`
Purpose: baseline valid non-delegated response for “Root CA -> EE”.  
Important symbols/config: responderID = issuer root; status for EE serial in AddTrust/Comodo lineage.  
Dependencies/integration/risk/study: positive control for ND3 mutation families.

### `sources/security/openssl/test/ocsp-tests/ND3_Cert_EE.pem`
Purpose: EE certificate used by ND3 tests (AddTrust external root-hostname style).  
Important symbols/config: leaf subject CN includes `addtrustexternalcaroot.comodoca.com`.  
Dependencies/integration/risk/study: long/legacy chain style helps test compatibility of older PKI artifacts.

### `sources/security/openssl/test/ocsp-tests/ND3_Issuer_Root.pem`
Purpose: issuer root for ND3.  
Important symbols/config: AddTrust External CA Root certificate.  
Dependencies/integration/risk/study: historically expired in real world, but tests use fixed `-attime` to avoid date-related flakiness.

### `sources/security/openssl/test/ocsp-tests/WIKH_D1.ors`
Purpose: negative fixture with wrong `issuerKeyHash` in delegated D1 response.  
Important symbols/config: OCSP CertID key-hash byte(s) intentionally altered.  
Dependencies/integration/risk/study: validates strict CertID matching against issuer key hash.

### `sources/security/openssl/test/ocsp-tests/WIKH_D2.ors`
Purpose: wrong issuer key hash for D2 delegated case.  
Important symbols/config: CertID key hash mismatch.  
Dependencies/integration/risk/study: expected fail; regression guard for CA-cert status checks.

### `sources/security/openssl/test/ocsp-tests/WIKH_D3.ors`
Purpose: wrong issuer key hash for D3 delegated case.  
Important symbols/config: key-hash mismatch within OCSP request/response linkage.  
Dependencies/integration/risk/study: confirms failures across alternate PKI dataset.

### `sources/security/openssl/test/ocsp-tests/WIKH_ND1.ors`
Purpose: wrong issuer key hash in ND1 non-delegated response.  
Important symbols/config: CertID field tampering only; rest mostly valid.  
Dependencies/integration/risk/study: isolates issuer-key-hash validation independent of delegated path logic.

### `sources/security/openssl/test/ocsp-tests/WIKH_ND2.ors`
Purpose: wrong issuer key hash for ND2 non-delegated case.  
Important symbols/config: mutated hash field.  
Dependencies/integration/risk/study: expected fail in `80-test_ocsp.t`.

### `sources/security/openssl/test/ocsp-tests/WIKH_ND3.ors`
Purpose: wrong issuer key hash for ND3 non-delegated case.  
Important symbols/config: key hash mismatch in CertID.  
Dependencies/integration/risk/study: expands negative coverage to ND3 corpus.

### `sources/security/openssl/test/ocsp-tests/WINH_D1.ors`
Purpose: negative fixture with wrong `issuerNameHash` in delegated D1 response.  
Important symbols/config: CertID name-hash bytes altered.  
Dependencies/integration/risk/study: validates strict issuer DN hash matching.

### `sources/security/openssl/test/ocsp-tests/WINH_D2.ors`
Purpose: wrong issuer name hash for D2 delegated case.  
Important symbols/config: CertID name hash mismatch.  
Dependencies/integration/risk/study: failure expected; protects name-hash verification path.

### `sources/security/openssl/test/ocsp-tests/WINH_D3.ors`
Purpose: wrong issuer name hash for D3 delegated case.  
Important symbols/config: mutated name-hash with otherwise plausible OCSP structure.  
Dependencies/integration/risk/study: ensures parser doesn’t accept near-miss CertID.

### `sources/security/openssl/test/ocsp-tests/WINH_ND1.ors`
Purpose: wrong issuer name hash for ND1 non-delegated response.  
Important symbols/config: CertID DN hash mismatch.  
Dependencies/integration/risk/study: isolates DN-hash check independent of delegated signer cert logic.

### `sources/security/openssl/test/ocsp-tests/WINH_ND2.ors`
Purpose: wrong issuer name hash for ND2 non-delegated response.  
Important symbols/config: name-hash tamper.  
Dependencies/integration/risk/study: expected hard-fail in invalid-suite.

### `sources/security/openssl/test/ocsp-tests/WINH_ND3.ors`
Purpose: wrong issuer name hash for ND3 non-delegated response.  
Important symbols/config: DN hash mismatch with valid-looking envelope.  
Dependencies/integration/risk/study: guards against overly permissive CertID matching.

### `sources/security/openssl/test/ocsp-tests/WKDOSC_D1.ors`
Purpose: delegated D1 negative case with wrong key in delegated OCSP signing cert.  
Important symbols/config: embedded responder cert public key does not match expected trust relation/signature constraints.  
Dependencies/integration/risk/study: exercises delegated responder authorization path, not just response signature.

### `sources/security/openssl/test/ocsp-tests/WKDOSC_D2.ors`
Purpose: same wrong-delegated-key fault for D2.  
Important symbols/config: delegated OCSP signer key mismatch.  
Dependencies/integration/risk/study: expected fail across root->intermediate flow.

### `sources/security/openssl/test/ocsp-tests/WKDOSC_D3.ors`
Purpose: same wrong-delegated-key fault for D3.  
Important symbols/config: embedded delegated signer cert altered key material.  
Dependencies/integration/risk/study: ensures delegated signer EKU/key checks are enforced across datasets.

### `sources/security/openssl/test/ocsp-tests/WKIC_D1_Issuer_ICA.pem`
Purpose: issuer cert with wrong key (D1 issuer role).  
Important symbols/config: subject mostly same as valid issuer, public key intentionally mutated.  
Dependencies/integration/risk/study: used to force OCSP verification failure due issuer key mismatch.

### `sources/security/openssl/test/ocsp-tests/WKIC_D2_Issuer_Root.pem`
Purpose: wrong-key issuer root for D2.  
Important symbols/config: root key bytes altered while metadata remains close to valid fixture.  
Dependencies/integration/risk/study: validates trust-path cryptographic binding, not just name matching.

### `sources/security/openssl/test/ocsp-tests/WKIC_D3_Issuer_Root.pem`
Purpose: wrong-key issuer root for D3.  
Important symbols/config: CAcert root with mutated key field.  
Dependencies/integration/risk/study: ensures key-substitution attacks are rejected.

### `sources/security/openssl/test/ocsp-tests/WKIC_ND1_Issuer_ICA.pem`
Purpose: wrong-key issuer for ND1 non-delegated test.  
Important symbols/config: Comodo intermediate key changed.  
Dependencies/integration/risk/study: expected fail when validating non-delegated responder signatures.

### `sources/security/openssl/test/ocsp-tests/WKIC_ND2_Issuer_Root.pem`
Purpose: wrong-key issuer root for ND2 non-delegated test.  
Important symbols/config: root key mutation.  
Dependencies/integration/risk/study: catches failures in root-level key binding validation.

### `sources/security/openssl/test/ocsp-tests/WKIC_ND3_Issuer_Root.pem`
Purpose: wrong-key issuer root for ND3 non-delegated test.  
Important symbols/config: AddTrust root key mutation.  
Dependencies/integration/risk/study: legacy-root variant of same key-mismatch failure case.

### `sources/security/openssl/test/ocsp-tests/WRID_D1.ors`
Purpose: delegated D1 negative with wrong responderID.  
Important symbols/config: responderID (name or key hash) intentionally inconsistent with signer.  
Dependencies/integration/risk/study: verifies responderID/signature identity binding checks.

### `sources/security/openssl/test/ocsp-tests/WRID_D2.ors`
Purpose: wrong responderID for delegated D2.  
Important symbols/config: responder identifier mismatch.  
Dependencies/integration/risk/study: expected fail; guards against forged responder identity fields.

### `sources/security/openssl/test/ocsp-tests/WRID_D3.ors`
Purpose: wrong responderID for delegated D3.  
Important symbols/config: responderID mismatch in CAcert corpus.  
Dependencies/integration/risk/study: ensures consistency of responder identity validation across chains.

### `sources/security/openssl/test/ocsp-tests/WRID_ND1.ors`
Purpose: wrong responderID for ND1 non-delegated response.  
Important symbols/config: responderID tampered while issuer-signed semantics expected.  
Dependencies/integration/risk/study: catches acceptance of responses signed by unexpected identity.

### `sources/security/openssl/test/ocsp-tests/WRID_ND2.ors`
Purpose: wrong responderID for ND2 non-delegated response.  
Important symbols/config: responderID mismatch field mutation.  
Dependencies/integration/risk/study: expected fail in invalid-suite.

### `sources/security/openssl/test/ocsp-tests/WRID_ND3.ors`
Purpose: wrong responderID for ND3 non-delegated response.  
Important symbols/config: identity mismatch in response header/body linkage.  
Dependencies/integration/risk/study: validates strict identity checks in non-delegated mode.

### `sources/security/openssl/test/ocsp-tests/WSNIC_D1_Issuer_ICA.pem`
Purpose: issuer certificate with wrong subject name (D1 delegated case).  
Important symbols/config: DN attributes differ from valid issuer while key/signature may remain plausible.  
Dependencies/integration/risk/study: used with valid response to ensure issuer DN mismatch breaks CertID/chain verification.

### `sources/security/openssl/test/ocsp-tests/WSNIC_D2_Issuer_Root.pem`
Purpose: wrong-subject issuer root for D2.  
Important symbols/config: subject country/name fields changed versus baseline root fixture.  
Dependencies/integration/risk/study: tests sensitivity to issuer-name identity, not just key/signature.

### `sources/security/openssl/test/ocsp-tests/WSNIC_D3_Issuer_Root.pem`
Purpose: wrong-subject issuer root for D3.  
Important symbols/config: altered subject fields (e.g., “Test CA” variants) in root cert.  
Dependencies/integration/risk/study: ensures response is rejected when issuer subject mismatch exists.

### `sources/security/openssl/test/ocsp-tests/WSNIC_ND1_Issuer_ICA.pem`
Purpose: wrong-subject issuer for ND1 non-delegated path.  
Important symbols/config: DN differences from expected Comodo intermediate.  
Dependencies/integration/risk/study: expected fail; checks issuer-name anchoring in non-delegated validation.

### `sources/security/openssl/test/ocsp-tests/WSNIC_ND2_Issuer_Root.pem`
Purpose: wrong-subject issuer root for ND2 non-delegated path.  
Important symbols/config: subject mismatch vs valid root baseline.  
Dependencies/integration/risk/study: catches issuers swapped by name-only tampering.

### `sources/security/openssl/test/ocsp-tests/WSNIC_ND3_Issuer_Root.pem`
Purpose: wrong-subject issuer root for ND3 non-delegated path.  
Important symbols/config: AddTrust-root-like cert with modified DN values.  
Dependencies/integration/risk/study: legacy-root variant of issuer-subject mismatch tests.

### `sources/security/openssl/test/ocsp-tests/ca.cnf`
Purpose: minimal OpenSSL CA config used by chain-generation script and CRL/index operations.  
Important symbols/config: sections `[usr_cert]`, `[v3_ca]`, `[ca]`; `default_md=sha256`, `database=index.txt`, `crlnumber=crlnum.txt`, no AIA in issued certs by design.  
Dependencies/integration/risk/study: consumed by `mk-ocsp-cert-chain.sh`; config intentionally sparse, so adding defaults can unintentionally alter deterministic test fixtures.

### `sources/security/openssl/test/ocsp-tests/index.txt`
Purpose: CA database entry for generated server certificate status.  
Important symbols/config: single valid (`V`) record with expiry and serial for `/CN=TestServerCA`.  
Dependencies/integration/risk/study: required by OCSP responder in `82-test_ocsp_cert_chain.t`; stale/missing entry breaks live responder behavior.

### `sources/security/openssl/test/ocsp-tests/index.txt.attr`
Purpose: index DB attribute settings.  
Important symbols/config: `unique_subject = yes`.  
Dependencies/integration/risk/study: affects CA database constraints during fixture creation.

### `sources/security/openssl/test/ocsp-tests/intermediate-cert.pem`
Purpose: generated intermediate CA cert for live OCSP cert-chain test (`82-test_ocsp_cert_chain.t`).  
Important symbols/config: ECDSA cert (P-384 key), CA=true, issuer `TestRootCA`, subject `TestIntermediateCA`.  
Dependencies/integration/risk/study: used both as cert-chain element and OCSP responder CA context.

### `sources/security/openssl/test/ocsp-tests/intermediate-csr.pem`
Purpose: CSR used to create `intermediate-cert.pem`.  
Important symbols/config: subject `TestIntermediateCA`, EC public key and CSR signature.  
Dependencies/integration/risk/study: input artifact for reproducible fixture regeneration via script.

### `sources/security/openssl/test/ocsp-tests/intermediate-key.pem`
Purpose: private key for intermediate CA.  
Important symbols/config: EC private key (secp384r1).  
Dependencies/integration/risk/study: intentionally test-only secret committed to repo; must never be reused outside tests.

### `sources/security/openssl/test/ocsp-tests/mk-ocsp-cert-chain.sh`
Purpose: deterministic generator for local OCSP chain fixtures (`root/intermediate/server`, `index.txt`, bundles).  
Important symbols/config: uses in-tree `../../apps/openssl` with `LD_LIBRARY_PATH`, generates EC keys on secp521r1/secp384r1/prime256v1, builds `server.pem` and `ocsp.pem`.  
Dependencies/integration/risk/study: tightly coupled to repo layout and OpenSSL CLI behavior; script comments explain why AIA omitted and `-status_url` used in test harness.

### `sources/security/openssl/test/ocsp-tests/ocsp.pem`
Purpose: OCSP responder identity bundle for live test.  
Important symbols/config: concatenates `intermediate-cert.pem` + `intermediate-key.pem`.  
Dependencies/integration/risk/study: passed as `-rsigner` material in OCSP responder start command; combined cert+key format is convenient but sensitive.

### `sources/security/openssl/test/ocsp-tests/root-cert.pem`
Purpose: generated root CA cert for live cert-chain OCSP test.  
Important symbols/config: self-signed EC root (`TestRootCA`, CA=true).  
Dependencies/integration/risk/study: trust anchor for generated intermediate; date and key algorithm fixed for deterministic behavior.

### `sources/security/openssl/test/ocsp-tests/root-key.pem`
Purpose: private key for generated root CA.  
Important symbols/config: EC private key (secp521r1).  
Dependencies/integration/risk/study: test-only secret; required to regenerate intermediate signing chain.

### `sources/security/openssl/test/ocsp-tests/server-cert.pem`
Purpose: generated leaf server cert for live stapling/OCSP-response delivery test.  
Important symbols/config: EC P-256 leaf `CN=TestServerCA`, issued by `TestIntermediateCA`.  
Dependencies/integration/risk/study: fed to `s_server` alongside chain; status lookup hinges on this cert being present in `index.txt`.

### `sources/security/openssl/test/ocsp-tests/server-csr.pem`
Purpose: CSR used to produce server leaf cert.  
Important symbols/config: subject `TestServerCA`, EC public key, requested extensions copied by script.  
Dependencies/integration/risk/study: regeneration input; useful to verify script extension-copy behavior.

### `sources/security/openssl/test/ocsp-tests/server-key.pem`
Purpose: private key for server leaf cert.  
Important symbols/config: EC private key (prime256v1).  
Dependencies/integration/risk/study: used by `s_server` in `82-test_ocsp_cert_chain.t`; committed only for test reproducibility.

### `sources/security/openssl/test/ocsp-tests/server.pem`
Purpose: combined server runtime bundle: leaf cert + leaf key + intermediate cert chain.  
Important symbols/config: PEM concatenation order is important for `s_server` command in test recipe.  
Dependencies/integration/risk/study: integration hinge for live stapling test; malformed ordering or mismatch causes handshake/stapling failure even if individual files are valid.

