# Research: sources/security/openssl/doc/man7/EVP_CIPHER-CAMELLIA.pod

Source group: `group-027000-b09c3199ad4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/man7/EVP_ASYM_CIPHER-RSA.pod`
- Purpose: Documents RSA asymmetric cipher support in EVP/provider APIs.
- Important symbols/configuration: `OSSL_ASYM_CIPHER_PARAM_PAD_MODE` (`none`, `oaep`, `pkcs1`, `x931` and integer forms), OAEP params (`digest`, `mgf1-digest`, label), TLS version params, FIPS params (`fips-indicator`, `key-check`, `pkcs15-pad-disabled`).
- Dependencies: `EVP_PKEY_CTX_set_rsa_padding(3)`, `provider-asym_cipher(7)`, RSA keymgmt/provider docs.
- Integration role: Central parameter contract for RSA encrypt/decrypt behavior and FIPS gating.
- Risks: PKCS#1 v1.5 padding can be disallowed in FIPS key transport/agreement; overriding checks can force non-approved status (`fips-indicator=0`).
- Study notes: Pay attention to string vs integer pad-mode mapping and provider-specific behavior differences.

### `sources/security/openssl/doc/man7/EVP_ASYM_CIPHER-SM2.pod`
- Purpose: Documents SM2 asymmetric cipher parameters.
- Important symbols/configuration: `OSSL_ASYM_CIPHER_PARAM_DIGEST`, `OSSL_ASYM_CIPHER_PARAM_DIGEST_PROPS`.
- Dependencies: `provider-asym_cipher(7)`, SM2 key docs.
- Integration role: Minimal parameter surface for SM2 encryption/decryption in EVP.
- Risks: Digest/property mismatch can break interop.
- Study notes: This page is intentionally slim; shared semantics live in `provider-asym_cipher(7)`.

### `sources/security/openssl/doc/man7/EVP_CIPHER-AES.pod`
- Purpose: Lists AES EVP cipher implementations and mode/provider availability.
- Important symbols/configuration: Broad mode set (CBC/CTS/CFB/CTR/ECB/OFB/XTS/CCM/GCM/WRAP/HMAC combos); default-only modes include OCB/SIV/GCM-SIV.
- Dependencies: `EVP_EncryptInit(3)` parameter model, provider-cipher docs.
- Integration role: Capability map for selecting AES modes under default vs FIPS providers.
- Risks: SIV/WRAP non-streaming constraints; XTS block multiple requirements; WRAP-PAD buffer sizing pitfalls.
- Study notes: GCM-SIV introduced in OpenSSL 3.2.

### `sources/security/openssl/doc/man7/EVP_CIPHER-ARIA.pod`
- Purpose: Documents ARIA EVP ciphers in default provider.
- Important symbols/configuration: ARIA CBC/CFB/CTR/ECB/OFB/CCM/GCM; includes an apparent OCB listing typo (`AES-*-OCB` shown in ARIA doc).
- Dependencies: `EVP_EncryptInit(3)` params.
- Integration role: Regional/alternative block cipher support via default provider.
- Risks: Potential doc inconsistency around OCB names can mislead implementers.
- Study notes: Validate algorithm fetch names against runtime/provider listings.

### `sources/security/openssl/doc/man7/EVP_CIPHER-BLOWFISH.pod`
- Purpose: Documents Blowfish EVP ciphers.
- Important symbols/configuration: Legacy provider algorithms `BF-ECB/CBC/OFB/CFB`.
- Dependencies: `OSSL_PROVIDER-legacy(7)`.
- Integration role: Backward-compatibility cipher support only.
- Risks: Legacy-only usage implies weaker/obsolete crypto profile.
- Study notes: Page title has typo (`BLOBFISH`), but algorithm names are clear.

### `sources/security/openssl/doc/man7/EVP_CIPHER-CAMELLIA.pod`
- Purpose: Documents Camellia EVP ciphers in default provider.
- Important symbols/configuration: CBC/CTS/CFB/CTR/ECB/OFB variants.
- Dependencies: Common EVP cipher parameters.
- Integration role: Non-AES modern block cipher option.
- Risks: No AEAD modes listed here; mode choice matters for security.
- Study notes: Similar operational semantics to AES block modes.

### `sources/security/openssl/doc/man7/EVP_CIPHER-CAST.pod`
- Purpose: Documents CAST EVP ciphers.
- Important symbols/configuration: Legacy provider CAST CBC/CFB/ECB/OFB names.
- Dependencies: Legacy provider loading.
- Integration role: Compatibility-only path.
- Risks: Uses legacy algorithms; modern deployments should avoid.
- Study notes: Treat as migration/interop support.

### `sources/security/openssl/doc/man7/EVP_CIPHER-CHACHA.pod`
- Purpose: Documents ChaCha EVP ciphers.
- Important symbols/configuration: `ChaCha20`, `ChaCha20-Poly1305` in default provider.
- Dependencies: Common EVP cipher parameter API.
- Integration role: Stream cipher + AEAD option complementary to AES.
- Risks: Must use AEAD variant correctly for integrity.
- Study notes: Simple page; most nuance is in generic EVP cipher docs.

### `sources/security/openssl/doc/man7/EVP_CIPHER-DES.pod`
- Purpose: Documents DES/3DES EVP ciphers across providers.
- Important symbols/configuration: FIPS+default: `DES-EDE3-ECB/CBC`; default-only extra 2-key/CFB/OFB/WRAP; legacy single-DES family.
- Dependencies: Provider separation and cipher params including `encrypt-check`/`fips-indicator`.
- Integration role: Legacy TLS/wrap compatibility with explicit compliance controls.
- Risks: Non-FIPS and legacy modes easy to misuse; DES3-WRAP is non-streaming with extra buffer requirement (`+16` bytes).
- Study notes: FIPS posture differs sharply by mode and provider.

### `sources/security/openssl/doc/man7/EVP_CIPHER-IDEA.pod`
- Purpose: Documents IDEA EVP ciphers.
- Important symbols/configuration: Legacy-only IDEA ECB/CBC/OFB/CFB names.
- Dependencies: Legacy provider.
- Integration role: Historical compatibility.
- Risks: Obsolete algorithm profile.
- Study notes: Also exposes alias names (`OFB64`, `CFB64`).

### `sources/security/openssl/doc/man7/EVP_CIPHER-NULL.pod`
- Purpose: Documents NULL cipher (no encryption), mostly TLS null-suite behavior.
- Important symbols/configuration: Algorithm `NULL`; context params for keylen/ivlen/tls-mac/tls-mac-size.
- Dependencies: Default provider; TLS semantics from RFC 5246.
- Integration role: Protocol corner-case/testing/interop, not confidentiality.
- Risks: Provides no encryption; dangerous outside strict protocol use.
- Study notes: MAC size defaults/overrides are the only meaningful knobs.

### `sources/security/openssl/doc/man7/EVP_CIPHER-RC2.pod`
- Purpose: Documents RC2 EVP ciphers.
- Important symbols/configuration: Legacy RC2 CBC variants (`RC2-40/64/128`), ECB/CFB/OFB.
- Dependencies: Legacy provider.
- Integration role: Backward compatibility only.
- Risks: Weak/obsolete cipher family.
- Study notes: Alias names (`RC2`, `RC2-128`) matter for fetch compatibility.

### `sources/security/openssl/doc/man7/EVP_CIPHER-RC4.pod`
- Purpose: Documents RC4 EVP ciphers.
- Important symbols/configuration: Legacy `RC4`, `RC4-40`, `RC4-HMAC-MD5`.
- Dependencies: Legacy provider.
- Integration role: Old protocol support.
- Risks: RC4 is cryptographically broken for modern use.
- Study notes: `RC4-HMAC-MD5` implies additional legacy risk stack.

### `sources/security/openssl/doc/man7/EVP_CIPHER-RC5.pod`
- Purpose: Documents RC5 EVP ciphers.
- Important symbols/configuration: Legacy RC5 modes; feature disabled by default, requires `enable-rc5` at build time.
- Dependencies: Build config + legacy provider.
- Integration role: Optional legacy compatibility.
- Risks: Easy to assume availability when compiled out.
- Study notes: Availability is both compile-time and provider-time gated.

### `sources/security/openssl/doc/man7/EVP_CIPHER-SEED.pod`
- Purpose: Documents SEED EVP ciphers.
- Important symbols/configuration: Legacy SEED CBC/ECB/OFB/CFB and aliases.
- Dependencies: Legacy provider.
- Integration role: Region-specific legacy interoperability.
- Risks: Legacy provider dependency may break production by default.
- Study notes: Mostly naming/reference page.

### `sources/security/openssl/doc/man7/EVP_CIPHER-SM4.pod`
- Purpose: Documents SM4 EVP ciphers in default provider.
- Important symbols/configuration: CBC/ECB/CTR/OFB/CFB/GCM/CCM/XTS; alias `SM4-CBC:SM4`.
- Dependencies: EVP cipher params.
- Integration role: Chinese standard block cipher support, including AEAD and XTS.
- Risks: XTS streaming constraints mirror AES-XTS (block multiple until final chunk).
- Study notes: Confirm exact fetch alias parsing (`SM4-CBC:SM4`) in implementation.

### `sources/security/openssl/doc/man7/EVP_KDF-ARGON2.pod`
- Purpose: Documents Argon2 KDF (Argon2i/d/id) in EVP_KDF.
- Important symbols/configuration: `pass/salt/secret/ad/iter/lanes/threads/memcost/version/early_clean`; names `ARGON2I/D/ID`.
- Dependencies: `EVP_KDF`, optional thread support (`OSSL_set_max_threads`), RFC 9106.
- Integration role: Memory-hard password KDF for stronger password-derived keys.
- Risks: Mis-sizing memory/cost degrades security; thread parameter only works with thread support.
- Study notes: `Argon2ds` unsupported; recommended salt/output sizes explicitly noted.

### `sources/security/openssl/doc/man7/EVP_KDF-HKDF.pod`
- Purpose: Documents HKDF and fixed-digest HKDF variants.
- Important symbols/configuration: identities `HKDF`, `HKDF-SHA256/384/512` + OIDs; params `digest/key/salt/info/mode`; FIPS `key-check/fips-indicator`.
- Dependencies: RFC 5869/8619, EVP_KDF APIs.
- Integration role: General-purpose extract/expand key schedule primitive across protocols.
- Risks: Mode-specific required inputs; fixed-digest variants reject digest override; FIPS key length enforcement.
- Study notes: Fixed-digest context reset keeps digest pinned.

### `sources/security/openssl/doc/man7/EVP_KDF-HMAC-DRBG.pod`
- Purpose: Deterministic HMAC-DRBG exposed as KDF for RFC6979-style nonce derivation.
- Important symbols/configuration: name `HMAC-DRBG-KDF`; params `digest/properties/entropy/nonce`.
- Dependencies: Conceptually tied to `EVP_RAND-HMAC-DRBG(7)`.
- Integration role: Deterministic DSA/ECDSA nonce generation path.
- Risks: Determinism inputs must be correct; entropy/nonce handling directly impacts signatures.
- Study notes: Added in OpenSSL 3.2.

### `sources/security/openssl/doc/man7/EVP_KDF-IKEV2KDF.pod`
- Purpose: Documents IKEv2 KDF for SKEYSEED and DKM/rekey derivations.
- Important symbols/configuration: params `digest/secret/ni/nr/spii/spir/seedkey/key/mode`; modes `GEN/DKM/REKEY`.
- Dependencies: RFC 7296 (+ RFC 4753 references), EVP_KDF.
- Integration role: Protocol-specific key schedule for IKEv2 state transitions.
- Risks: Input set differs by stage; wrong mode/inputs yields invalid keying material.
- Study notes: Doc indicates OpenSSL 4.1 addition and includes extensive staged examples.

### `sources/security/openssl/doc/man7/EVP_KDF-KB.pod`
- Purpose: Documents KBKDF (SP800-108) via keyed MAC iterations.
- Important symbols/configuration: params `mode/mac/digest/cipher/key/salt/info/seed/use-l/use-separator/r`; FIPS checks.
- Dependencies: MAC backends (CMAC/HMAC/KMAC), EVP_KDF.
- Integration role: Standardized KDF for protocol/application key expansion.
- Risks: Mode/mac-dependent required params are easy to misconfigure; doc has minor quoting typo around `info`.
- Study notes: Only `counter` and `feedback` implemented currently.

### `sources/security/openssl/doc/man7/EVP_KDF-KRB5KDF.pod`
- Purpose: Documents RFC3961 Kerberos KDF.
- Important symbols/configuration: params `cipher/key/constant/properties`; output length must match cipher key length.
- Dependencies: Cipher selection determines KDF size semantics.
- Integration role: Kerberos session key derivation compatibility.
- Risks: Mismatch between `keylen` and cipher key size causes errors; constant length limited by block size.
- Study notes: `EVP_KDF_CTX_get_kdf_size()` meaningful only after cipher is set.

### `sources/security/openssl/doc/man7/EVP_KDF-PBKDF1.pod`
- Purpose: Documents PBKDF1 in EVP_KDF.
- Important symbols/configuration: `pass/salt/iter/digest/properties`; `iter` defaults to 0 and should be set.
- Dependencies: Legacy provider required.
- Integration role: Legacy password KDF compatibility.
- Risks: Weak/obsolete construction and easy misconfiguration with default `iter=0`.
- Study notes: Use only for compatibility with old formats.

### `sources/security/openssl/doc/man7/EVP_KDF-PBKDF2.pod`
- Purpose: Documents PBKDF2 with SP800-132 compliance controls.
- Important symbols/configuration: `pass/salt/iter/digest/pkcs5/fips-indicator`; default iter `2048`; XOF digests unsupported.
- Dependencies: EVP_KDF + provider-specific policy.
- Integration role: Common password KDF baseline in many systems.
- Risks: Low iteration/salt/password sizes; toggling `pkcs5` can disable checks and break FIPS approval.
- Study notes: Minimum password length differs by provider/version/build option.

### `sources/security/openssl/doc/man7/EVP_KDF-PKCS12KDF.pod`
- Purpose: Documents PKCS#12 password KDF.
- Important symbols/configuration: params include `id` usage selector.
- Dependencies: EVP_KDF; not in FIPS provider.
- Integration role: PKCS#12 file/keying compatibility.
- Risks: Non-FIPS-approvable; usage mostly legacy.
- Study notes: Iteration hardening guidance mirrors other password KDF docs.

### `sources/security/openssl/doc/man7/EVP_KDF-PVKKDF.pod`
- Purpose: Documents PVK PIN-based KDF.
- Important symbols/configuration: `pass/salt/digest/properties`.
- Dependencies: Legacy provider required.
- Integration role: PVK ecosystem compatibility.
- Risks: Legacy-only and weak by modern standards.
- Study notes: Added in OpenSSL 3.2.

### `sources/security/openssl/doc/man7/EVP_KDF-SCRYPT.pod`
- Purpose: Documents memory-hard scrypt KDF.
- Important symbols/configuration: `n/r/p/maxmem_bytes/pass/salt`; defaults `N=1048576,r=8,p=1,maxmem~1025MiB`.
- Dependencies: EVP_KDF, RFC 7914.
- Integration role: Password KDF with stronger GPU/ASIC resistance than PBKDF2.
- Risks: Too-low parameters reduce security; too-high parameters can exhaust memory/DoS.
- Study notes: `N` must be power of two.

### `sources/security/openssl/doc/man7/EVP_KDF-SNMPKDF.pod`
- Purpose: Documents SNMP key derivation per RFC 3414.
- Important symbols/configuration: `digest/pass/eid/properties`; output length equals digest size.
- Dependencies: EVP_KDF, SNMP engine ID semantics.
- Integration role: SNMPv3 key localization.
- Risks: Buffer sizing must track digest choice.
- Study notes: Doc example text has minor copy wording artifacts but parameters are clear.

### `sources/security/openssl/doc/man7/EVP_KDF-SRTPKDF.pod`
- Purpose: Documents SRTP key derivation from master key/salt.
- Important symbols/configuration: name `SRTP`; params `cipher/key/salt/kdr/index/label`; label controls output size/type.
- Dependencies: AES-CTR ciphers, RFC 3711.
- Integration role: SRTP/SRTCP session key material derivation.
- Risks: Wrong label/index/KDR semantics can break media security/interoperability.
- Study notes: Added in OpenSSL 4.0.0.

### `sources/security/openssl/doc/man7/EVP_KDF-SS.pod`
- Purpose: Documents Single-Step/Concat-like KDF (`SSKDF`).
- Important symbols/configuration: auxiliary function via `digest` or `mac` (`HMAC/KMAC`), plus `key(secret)/salt/info/maclen`.
- Dependencies: Digest/MAC providers; SP800-56C.
- Integration role: Flexible KDF primitive for key-establishment outputs.
- Risks: Confusion between `key` vs `secret` naming in examples/params; FIPS key length checks apply.
- Study notes: Contrasts with X963KDF counter placement.

### `sources/security/openssl/doc/man7/EVP_KDF-SSHKDF.pod`
- Purpose: Documents SSH transport KDF.
- Important symbols/configuration: params `digest/key/xcghash/session_id/type`; type maps to A-F derivation constants; FIPS checks.
- Dependencies: RFC 4253, EVP_KDF.
- Integration role: Derives SSH IV/encryption/integrity keys.
- Risks: Wrong direction/type constant leads to key mismatch.
- Study notes: Output length is caller-chosen; `get_kdf_size` not meaningful.

### `sources/security/openssl/doc/man7/EVP_KDF-TLS13_KDF.pod`
- Purpose: Documents TLS 1.3-specific HKDF wrapper.
- Important symbols/configuration: `digest/key/salt/prefix/label/data/mode`; strict full-parameter submission requirement; FIPS checks.
- Dependencies: RFC 8446 and HKDF behavior.
- Integration role: Internal TLS 1.3 key schedule integration in libssl/provider.
- Risks: Piecemeal param setting unsupported; mode-specific required params strict.
- Study notes: Designed narrower than generic HKDF.

### `sources/security/openssl/doc/man7/EVP_KDF-TLS1_PRF.pod`
- Purpose: Documents TLS<=1.2 PRF KDF.
- Important symbols/configuration: `digest/secret/seed`; special-case `EVP_md5_sha1`; FIPS `ems_check/digest-check/key-check`.
- Dependencies: RFC 2246/5246, SP800-135r1.
- Integration role: Legacy TLS key schedule support.
- Risks: EMS check failures can drop FIPS approval if bypassed.
- Study notes: Seed max length 1024 bytes.

### `sources/security/openssl/doc/man7/EVP_KDF-X942-ASN1.pod`
- Purpose: Documents ANSI X9.42 ASN.1 KDF for DH/CMS.
- Important symbols/configuration: `secret`, partyU/V info, supp pub/priv info, `use-keybits`, `cekalg`, optional ACVP blob.
- Dependencies: CMS/DH workflows, EVP_KDF.
- Integration role: Standards-based KEK derivation with DER-encoded OtherInfo.
- Risks: ACVP test parameter misuse in production; several example typos in doc (duplicate vars/misspellings/quote).
- Study notes: `supp-pubinfo` can be auto-derived from KEK length unless overridden.

### `sources/security/openssl/doc/man7/EVP_KDF-X942-CONCAT.pod`
- Purpose: Alias documentation for X9.42 concat KDF.
- Important symbols/configuration: identity `X942KDF_CONCAT` aliases `X963KDF`.
- Dependencies: `EVP_KDF-X963(7)`.
- Integration role: Naming compatibility bridge.
- Risks: Minimal; main risk is assuming behavior differs from X963.
- Study notes: Use X963 page for actual params/examples.

### `sources/security/openssl/doc/man7/EVP_KDF-X963.pod`
- Purpose: Documents X9.63 KDF.
- Important symbols/configuration: `digest/key/info` plus FIPS digest/key checks.
- Dependencies: CMS EC key agreement, SM2 usage, EVP_KDF.
- Integration role: EC shared-secret post-processing KDF.
- Risks: Digest approval/profile mismatches in FIPS contexts.
- Study notes: Compared to SSKDF, counter is appended rather than prepended.

### `sources/security/openssl/doc/man7/EVP_KEM-EC.pod`
- Purpose: Documents EC KEM support.
- Important symbols/configuration: `operation=DHKEM` (default since 3.5), optional encapsulation seed `ikme`.
- Dependencies: EC keymgmt, RFC 9180, encapsulate/decapsulate APIs.
- Integration role: HPKE-like DHKEM over NIST curves.
- Risks: `ikme` intended for controlled use/testing; reuse is unsafe.
- Study notes: `ikme` supported only for P-256/384/521 with minimum lengths.

### `sources/security/openssl/doc/man7/EVP_KEM-ML-KEM.pod`
- Purpose: Documents ML-KEM encapsulation parameters.
- Important symbols/configuration: only settable `ikme` randomness override for encapsulation testing.
- Dependencies: FIPS 203, ML-KEM keymgmt, KEM APIs.
- Integration role: PQ KEM operation control mainly for test determinism.
- Risks: Explicit warning not to use `ikme` outside testing.
- Study notes: Added in OpenSSL 3.5.

### `sources/security/openssl/doc/man7/EVP_KEM-RSA.pod`
- Purpose: Documents RSA KEM (`RSASVE`) support.
- Important symbols/configuration: `operation=RSASVE` (default since 3.5), `fips-indicator`, `key-check`.
- Dependencies: SP800-56B r2 mapping, RSA keymgmt.
- Integration role: RSA-based secret encapsulation/recovery path.
- Risks: Uses raw RSA no-padding in RSASVE context; must follow spec exactly.
- Study notes: Operation parameter no longer mandatory after 3.5.

### `sources/security/openssl/doc/man7/EVP_KEM-X25519.pod`
- Purpose: Documents X25519/X448 DHKEM support.
- Important symbols/configuration: `operation=DHKEM` default since 3.5, optional `ikme`.
- Dependencies: RFC 9180, X25519/X448 keymgmt.
- Integration role: Modern curve-based KEM for HPKE-like workflows.
- Risks: `ikme` reuse unsafe; length requirements differ (32/56).
- Study notes: Same conceptual flow as EC DHKEM page.

### `sources/security/openssl/doc/man7/EVP_KEYEXCH-DH.pod`
- Purpose: Documents DH/DHX key exchange params and derivation workflow.
- Important symbols/configuration: `pad`, KDF params (`kdf-type/digest/outlen/ukm`), FIPS checks, `cekalg`.
- Dependencies: DH/DHX key types, provider-keyexch and KDF provider semantics.
- Integration role: Core FFC shared-secret derivation and optional KDF integration.
- Risks: DH and DHX key types are not interchangeable; padding and KDF choices impact output format.
- Study notes: Includes DER pubkey transport examples for peer exchange.

### `sources/security/openssl/doc/man7/EVP_KEYEXCH-ECDH.pod`
- Purpose: Documents ECDH exchange including cofactor mode and SM2-over-ECDH variant.
- Important symbols/configuration: `ecdh-cofactor-mode`, KDF params, FIPS checks including `ecdh-cofactor-check`.
- Dependencies: EC keymgmt, RFC 8998 (`curveSM2` TLS behavior), provider-keyexch.
- Integration role: Main EC key agreement path for TLS/protocol stacks.
- Risks: Cofactor handling can affect approval and correctness; curveSM2 usage is protocol-specific.
- Study notes: Mentions hybrid `curveSM2MLKEM768` classical component linkage.

### `sources/security/openssl/doc/man7/EVP_KEYEXCH-X25519.pod`
- Purpose: Documents X25519/X448 key exchange params.
- Important symbols/configuration: `pad`; `fips-indicator` always 0 under FIPS 140-3.
- Dependencies: X25519/X448 keymgmt and common keyexch docs.
- Integration role: Lightweight modern ECDH exchange path.
- Risks: Non-FIPS approved status may surprise compliance-sensitive users.
- Study notes: Derivation code path is same pattern as DH examples.

### `sources/security/openssl/doc/man7/EVP_MAC-BLAKE2.pod`
- Purpose: Documents keyed BLAKE2 MAC implementations.
- Important symbols/configuration: identities `BLAKE2BMAC/BLAKE2SMAC`; params `key/custom/salt/size/block-size`.
- Dependencies: Default provider, EVP_MAC APIs.
- Integration role: Fast keyed MAC option with tunable output size.
- Risks: Strict key/custom/salt max lengths by variant.
- Study notes: `size`/`block-size` retrievable via both params and helper APIs.

### `sources/security/openssl/doc/man7/EVP_MAC-CMAC.pod`
- Purpose: Documents CMAC via EVP_MAC.
- Important symbols/configuration: `key/cipher/properties`, FIPS `encrypt-check`, gettable `size/block-size/fips-indicator`.
- Dependencies: Underlying CBC cipher fetch.
- Integration role: Block-cipher-based MAC for protocol/standard compatibility.
- Risks: Requires CBC-mode cipher; disabling encrypt-check can force non-approved status.
- Study notes: FIPS indicator evaluated post-finalization.

### `sources/security/openssl/doc/man7/EVP_MAC-GMAC.pod`
- Purpose: Documents GMAC via EVP_MAC.
- Important symbols/configuration: `key/iv/cipher/properties`, gettable `size`.
- Dependencies: Underlying GCM-capable cipher.
- Integration role: Authentication-only mode tied to GCM primitive.
- Risks: IV management correctness is critical.
- Study notes: Simple surface; most behavior inherited from cipher backend.

### `sources/security/openssl/doc/man7/EVP_MAC-HMAC.pod`
- Purpose: Documents HMAC via EVP_MAC.
- Important symbols/configuration: `key/digest/properties`, deprecated ignored `digest-noinit/digest-oneshot`, plus `tls-data-size`, FIPS key check and indicator.
- Dependencies: EVP_MD backend fetch.
- Integration role: General-purpose MAC foundation used widely by KDFs/protocols.
- Risks: Deprecated knobs may mislead; digest/property pairing required.
- Study notes: Uses provider-mac parameter semantics for FIPS details.

### `sources/security/openssl/doc/man7/EVP_MAC-KMAC.pod`
- Purpose: Documents KMAC-128/256 via EVP_MAC.
- Important symbols/configuration: `key/custom/size/xof/no-short-mac/key-check/fips-indicator`; block sizes 168/136.
- Dependencies: Default/FIPS providers, SP800-185 semantics.
- Integration role: Keccak-based MAC/XOF with customizable output.
- Risks: `custom`/`no-short-mac` timing requirements (set before or at init); output length policy in FIPS.
- Study notes: Supports runtime `xof` and `size` changes before final.

### `sources/security/openssl/doc/man7/EVP_MAC-Poly1305.pod`
- Purpose: Documents Poly1305 MAC.
- Important symbols/configuration: identity `POLY1305`; settable `key`; gettable `size`.
- Dependencies: Default provider, RFC 7539 semantics.
- Integration role: High-speed one-time-key MAC used in AEAD constructions.
- Risks: Key reuse is catastrophic.
- Study notes: Doc explicitly highlights RFC 8439 key-reuse warning.

### `sources/security/openssl/doc/man7/EVP_MAC-Siphash.pod`
- Purpose: Documents SipHash MAC.
- Important symbols/configuration: `key/size/c-rounds/d-rounds`.
- Dependencies: Default provider.
- Integration role: Short-input MAC/hash-table hardening style primitive.
- Risks: Non-default round tuning can alter security/performance.
- Study notes: Defaults are SipHash-2-4 (`c=2`, `d=4`).

### `sources/security/openssl/doc/man7/EVP_MD-BLAKE2.pod`
- Purpose: Documents BLAKE2 digest variants.
- Important symbols/configuration: `BLAKE2S-256`, `BLAKE2B-512`, settable `size` context param.
- Dependencies: Default provider.
- Integration role: Fast modern digest option with variable-length output support.
- Risks: `size` takes effect immediately only when set during `EVP_DigestInit_ex2`.
- Study notes: Variable-size support arrived later (3.2/3.3).

### `sources/security/openssl/doc/man7/EVP_MD-KECCAK.pod`
- Purpose: Documents KECCAK fixed-length digests.
- Important symbols/configuration: `KECCAK-224/256/384/512`.
- Dependencies: Default provider and common digest params.
- Integration role: Non-SHA3 Keccak digest family support.
- Risks: Name confusion with SHA3/SHAKE variants.
- Study notes: No custom settable params beyond common ones.

### `sources/security/openssl/doc/man7/EVP_MD-MD2.pod`
- Purpose: Documents MD2 digest.
- Important symbols/configuration: identity `MD2` in legacy provider.
- Dependencies: Legacy provider.
- Integration role: Historical compatibility only.
- Risks: Obsolete and insecure hash.
- Study notes: See-also line points to default provider doc, but algorithm is legacy-only.

### `sources/security/openssl/doc/man7/EVP_MD-MD4.pod`
- Purpose: Documents MD4 digest.
- Important symbols/configuration: identity `MD4` in legacy provider.
- Dependencies: Legacy provider.
- Integration role: Compatibility only.
- Risks: Broken hash algorithm.
- Study notes: Same caveat pattern as MD2.

### `sources/security/openssl/doc/man7/EVP_MD-MD5-SHA1.pod`
- Purpose: Documents combined MD5-SHA1 digest used in SSLv3 contexts.
- Important symbols/configuration: identity `MD5-SHA1`; settable `ssl3-ms` param.
- Dependencies: Default provider; SSLv3 legacy handshake logic.
- Integration role: Special-case digest for old protocol signature hashes.
- Risks: Legacy protocol dependency; very limited modern applicability.
- Study notes: `ssl3-ms` must be set after transcript updates and before final.

### `sources/security/openssl/doc/man7/EVP_MD-MD5.pod`
- Purpose: Documents MD5 digest.
- Important symbols/configuration: identity `MD5` in default provider.
- Dependencies: Common digest framework.
- Integration role: Legacy checksum/signature compatibility.
- Risks: Collision-broken hash.
- Study notes: Default provider availability does not imply recommended use.

### `sources/security/openssl/doc/man7/EVP_MD-MDC2.pod`
- Purpose: Documents MDC2 digest.
- Important symbols/configuration: identity `MDC2` legacy provider; settable `pad-type`.
- Dependencies: Legacy provider.
- Integration role: Niche legacy digest support.
- Risks: Obsolete and uncommon; padding-mode mismatch can break compatibility.
- Study notes: `pad-type=2` changes final block padding scheme.

### `sources/security/openssl/doc/man7/EVP_MD-ML-DSA-MU.pod`
- Purpose: Documents pseudo-digest to compute external `mu` for ML-DSA workflows.
- Important symbols/configuration: required `pub`; optional `context-string`, `digest`, `properties`; output via XOF final.
- Dependencies: ML-DSA keymgmt/signature APIs, FIPS 204.
- Integration role: Enables prehash/external message handling before ML-DSA sign/verify.
- Risks: Digest security-strength responsibility is on caller; hashed message length must match digest output.
- Study notes: Supports pure ML-DSA and HASH-ML-DSA style flows; added in 4.0.0.

### `sources/security/openssl/doc/man7/EVP_MD-NULL.pod`
- Purpose: Documents NULL digest that performs no hashing.
- Important symbols/configuration: identity `NULL`; methods return success without transformation.
- Dependencies: Default provider.
- Integration role: Testing/protocol corner-case utility.
- Risks: No integrity protection.
- Study notes: Behavior mirrors no-op primitive.

### `sources/security/openssl/doc/man7/EVP_MD-RIPEMD160.pod`
- Purpose: Documents RIPEMD160 digest availability.
- Important symbols/configuration: names `RIPEMD-160/RIPEMD160/RIPEMD/RMD160`; default+legacy.
- Dependencies: Common digest APIs.
- Integration role: Legacy blockchain/protocol compatibility.
- Risks: Older hash family with reduced modern preference.
- Study notes: Added to default provider in 3.0.7.

### `sources/security/openssl/doc/man7/EVP_MD-SHA1.pod`
- Purpose: Documents SHA-1 digest and SSLv3 special parameter.
- Important symbols/configuration: names `SHA1/SHA-1`; settable `ssl3-ms`.
- Dependencies: Default+FIPS providers.
- Integration role: Legacy digest still needed in some protocols/certs.
- Risks: SHA-1 cryptographic weakness for signatures.
- Study notes: `ssl3-ms` semantics parallel MD5-SHA1 page.

### `sources/security/openssl/doc/man7/EVP_MD-SHA2.pod`
- Purpose: Documents SHA-2 digest variants and provider split.
- Important symbols/configuration: FIPS+default: SHA-224/256/384/512; default-only: SHA-256/192, SHA-512/224, SHA-512/256.
- Dependencies: Common digest APIs/provider selection.
- Integration role: Primary modern digest baseline.
- Risks: Using default-only variants may reduce portability to strict FIPS environments.
- Study notes: Alias names matter for fetch interoperability.

### `sources/security/openssl/doc/man7/EVP_MD-SHA3.pod`
- Purpose: Documents SHA3 fixed-length digests.
- Important symbols/configuration: `SHA3-224/256/384/512`; FIPS+default.
- Dependencies: FIPS 202.
- Integration role: Modern sponge-based hash family.
- Risks: Distinguish from SHAKE XOF usage.
- Study notes: See SHAKE page for extensible-output behavior.

### `sources/security/openssl/doc/man7/EVP_MD-SHAKE.pod`
- Purpose: Documents SHAKE/CSHAKE/CSHAKE-KECCAK XOF digests.
- Important symbols/configuration: params `xoflen(size)/function-name/customization/properties`; identities include KMAC-linked KECCAK names.
- Dependencies: FIPS 202 + SP800-185.
- Integration role: Variable-length hashing/XOF core and KMAC internal primitive source.
- Risks: Must set output length intentionally; security strength tied to output size.
- Study notes: SHAKE no default length since 3.4; CSHAKE has defaults.

### `sources/security/openssl/doc/man7/EVP_MD-SM3.pod`
- Purpose: Documents SM3 digest.
- Important symbols/configuration: identity `SM3` in default provider.
- Dependencies: Common digest APIs.
- Integration role: Chinese standard digest interoperability.
- Risks: Default-provider-only availability in this doc context.
- Study notes: No special params beyond common digest gettables.

### `sources/security/openssl/doc/man7/EVP_MD-WHIRLPOOL.pod`
- Purpose: Documents WHIRLPOOL digest.
- Important symbols/configuration: identity `WHIRLPOOL` in legacy provider.
- Dependencies: Legacy provider.
- Integration role: Historical compatibility.
- Risks: Legacy-only and uncommon.
- Study notes: Same migration posture as MD2/MD4/MDC2.

### `sources/security/openssl/doc/man7/EVP_MD-common.pod`
- Purpose: Defines common gettable digest parameters across EVP_MD implementations.
- Important symbols/configuration: `blocksize`, `size`, `flags` with flag meanings (`ONESHOT`, `XOF`, `DIGALGID_*`, etc.).
- Dependencies: `EVP_MD_get_params`, provider-digest framework.
- Integration role: Shared contract for algorithm-agnostic digest inspection.
- Risks: Flag interpretation mistakes (e.g., DigestAlgorithmIdentifier behavior) can break encoding/interoperability.
- Study notes: Some flags marked currently unused.

### `sources/security/openssl/doc/man7/EVP_PKEY-DH.pod`
- Purpose: Documents DH/DHX keymgmt, generation, parameters, and validation nuances.
- Important symbols/configuration: safe-prime `group` names, `safeprime-generator`, generation `type/pbits/priv_len`, encoded pub key, validation behaviors.
- Dependencies: FFC shared model, DH keyexch docs, FIPS/default provider differences.
- Integration role: Foundation for FFC key lifecycle and compliant parameter handling.
- Risks: DH vs DHX format mismatch (`q` preservation), FIPS186 validation data requirements, expensive prime checks.
- Study notes: Named groups strongly preferred for validation/compliance simplicity.

### `sources/security/openssl/doc/man7/EVP_PKEY-DSA.pod`
- Purpose: Documents DSA keymgmt params, generation, and validation policy.
- Important symbols/configuration: FFC parameters + `sign-check`, `fips-indicator`; generation constraints on `pbits`.
- Dependencies: FFC keymgmt/signature docs and provider rules.
- Integration role: Maintains DSA verify/sign compatibility with evolving FIPS constraints.
- Risks: DSA keygen/sign are no longer FIPS-approved (from 3.4), verification-only approval context.
- Study notes: Validation of generated params may require external seed/counter/gindex tracking.

### `sources/security/openssl/doc/man7/EVP_PKEY-EC.pod`
- Purpose: Documents EC keymgmt parameters, generation/import/export, and validation.
- Important symbols/configuration: named `group` vs explicit params, point format/encoding, cofactor flags, `dhkem-ikm`, FIPS `key-check/fips-indicator`.
- Dependencies: EC keyexch/signature docs, provider-keymgmt semantics.
- Integration role: Central EC key representation contract across ECDH/ECDSA/KEM.
- Risks: Explicit params hurt standards compatibility; point-format behavior changed after 3.0.8; cofactor mode compliance implications.
- Study notes: `group-check` differs by provider (`default` maps to stricter behavior in FIPS).

### `sources/security/openssl/doc/man7/EVP_PKEY-FFC.pod`
- Purpose: Defines shared FFC parameter model used by DSA and DH/DHX.
- Important symbols/configuration: core `p/q/g/pub/priv`, optional `seed/gindex/pcounter/hindex/j`, validation toggles, generation `type/pbits/qbits/digest`.
- Dependencies: Provider keymgmt common params and FFC standards.
- Integration role: Cross-algorithm schema underpinning FFC key generation/validation.
- Risks: Missing generation metadata can block strict validation later.
- Study notes: DHX needed when preserving `q` for FIPS186-style workflows.

### `sources/security/openssl/doc/man7/EVP_PKEY-HMAC.pod`
- Purpose: Documents legacy EVP_PKEY MAC key types (HMAC/CMAC/Siphash/Poly1305).
- Important symbols/configuration: common `priv` key material and `properties`; CMAC-specific `cipher`.
- Dependencies: Legacy EVP_PKEY MAC signature-style interfaces and provider keymgmt.
- Integration role: Backward-compat bridge; recommends EVP_MAC as preferred modern API.
- Risks: Using legacy interfaces can limit features and future compatibility.
- Study notes: CMAC `engine` parameter removed in OpenSSL 4.0.

### `sources/security/openssl/doc/man7/EVP_PKEY-LMS.pod`
- Purpose: Documents LMS key type (verification-focused).
- Important symbols/configuration: XDR public key via `pub`; gettable `mandatory-digest` empty string.
- Dependencies: Default/FIPS providers, LMS signature docs, compile option `enable-lms`.
- Integration role: Stateful hash-based signature verification support per SP800-208/CNSA.
- Risks: Feature may be unavailable unless compiled with LMS enabled.
- Study notes: Sign/verify scope is constrained; provider support emphasizes verification.

### `sources/security/openssl/doc/man7/EVP_PKEY-ML-DSA.pod`
- Purpose: Documents ML-DSA key types, seed handling, formats, and provider config.
- Important symbols/configuration: variants 44/65/87; keygen `seed/properties`; key params `pub/priv`; provider knobs `retain_seed/prefer_seed/input_formats/output_formats`.
- Dependencies: Default/FIPS providers, encoder/decoder behavior, ML-DSA signature APIs.
- Integration role: PQ signature key lifecycle including interoperability with multiple PKCS#8 format variants.
- Risks: Seed retention/preference and format selection materially affect import/export semantics and key reproducibility.
- Study notes: Output format can be controlled globally (`provparam`) or per-encoder via `output_formats`.

### `sources/security/openssl/doc/man7/EVP_PKEY-ML-KEM.pod`
- Purpose: Documents ML-KEM key types and seed/key format management.
- Important symbols/configuration: keygen `seed/properties`; key params `pub/priv/encoded-pub-key`; provider knobs for import PCT and seed/format policies.
- Dependencies: Default/FIPS providers, PKCS#8 encoder/decoder, ML-KEM KEM APIs.
- Integration role: PQ KEM key lifecycle with explicit controls for deterministic regeneration and compatibility formats.
- Risks: Format-policy misconfiguration can break interoperability; skipping/altering import PCT can affect assurance.
- Study notes: Rich format compatibility includes legacy OQS-style encodings.

### `sources/security/openssl/doc/man7/EVP_PKEY-MLX-KEM.pod`
- Purpose: Documents hybrid classical+ML-KEM TLS 1.3 key types.
- Important symbols/configuration: algorithm names (`X25519MLKEM768`, `SecP256r1MLKEM768`, etc.), combined `pub/priv/encoded-pub-key` formats, `properties`.
- Dependencies: Underlying EC/X25519/SM2 + ML-KEM keymgmt; TLS-oriented usage.
- Integration role: Transitional/post-quantum hybrid key exchange for TLS 1.3 contexts.
- Risks: Explicitly not suitable outside TLS 1.3; some combinations include non-FIPS classical components.
- Study notes: Shared-secret concatenation order is algorithm-specific and documented.

