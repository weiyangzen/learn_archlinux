# Research: sources/base-system/iwd/unit/test-eap-mschapv2.c

Source group: `group-003471-03fc05f29992`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/unit/gencerts.cnf`
- **Purpose:** OpenSSL config used by unit flows to generate a simple CA/intermediate/server certificate chain with fixed X.509 extensions.
- **Important symbols/config:** `ca_ext`, `int_ext`, `cert_ext`, `server_ext`; `basicConstraints` controls CA vs end-entity; `authorityKeyIdentifier`/`subjectKeyIdentifier` enabled; `server_ext` hardcodes `subjectAltName = DNS:foo.example.org`.
- **Dependencies:** OpenSSL `req`/cert tooling that consumes `.cnf` extension sections.
- **Integration role:** Test fixture config for TLS/cert-related unit tests (likely EAP-TLS test assets in this tree).
- **Risks:** Hardcoded SAN/domain can hide hostname-validation edge cases; minimal DN config may not represent real-world cert profiles.
- **Study notes:** Cross-check how this file is invoked in build/scripts and which test certs were generated from each section.

### `sources/base-system/iwd/unit/test-arc4.c`
- **Purpose:** Validates `arc4_skip()` behavior against known keystream vectors and stream progression semantics.
- **Important symbols/config:** `struct arc4_skip_data`; vectors for offsets `0,16,240,256,2032,2048`; `arc4_skip_test()` reuses output buffer as input and expects second call to zero output (`l_memeqzero`).
- **Dependencies:** `src/crypto.h` (`arc4_skip`), ELL test framework (`l_test_*`), libc `assert/memcmp`.
- **Integration role:** Regression guard for ARC4 implementation used by legacy protocol paths.
- **Risks:** ARC4 is legacy/weak; test only covers fixed key length (16) and specific offsets.
- **Study notes:** Inspect `arc4_skip` implementation for why second call is expected to produce zeros with current call pattern.

### `sources/base-system/iwd/unit/test-band.c`
- **Purpose:** Tests PHY rate estimation and channel/operating-class conversion logic across non-HT/HT/VHT/HE and OCI handling.
- **Important symbols/config:** `new_band()` fixture with HT+VHT caps; rate APIs `band_estimate_nonht_rate`, `band_estimate_ht_rx_rate`, `band_estimate_vht_rx_rate`, `band_estimate_he_rx_rate`; HE macros (`HE_MCS_SET`, `HE_PHY_CAPA`); OCI functions `oci_to_frequency`, `oci_verify`, `oci_from_chandef`; 6GHz conversion tests.
- **Dependencies:** `src/band.h`, `src/netdev.h`, `src/ie.h`, ELL queue/test helpers, errno codes for expected failures.
- **Integration role:** Validates radio capability negotiation math and regulatory/channel mapping used by scan/association decisions.
- **Risks:** Very vector-heavy with hardcoded rates; can become brittle if algorithms or standards interpretations evolve; partial coverage of regional edge cases.
- **Study notes:** Pair with `src/band.c` thresholds/tables (RSSI cutoffs, oper class mapping, 5GHz gaps, 6GHz logic).

### `sources/base-system/iwd/unit/test-client.c`
- **Purpose:** Tests command-line token detection for client shell behavior.
- **Important symbols/config:** `command_line_find_token(token, tokens_to_compare)` tested across spacing and token-count cases; uses readline state (`rl_replace_line`, `rl_point`).
- **Dependencies:** `client/command.h`, GNU Readline, ELL test framework.
- **Integration role:** Guards CLI parsing behavior for interactive client commands/completion logic.
- **Risks:** Depends on readline global state; limited cases (no quoting/escaping tests).
- **Study notes:** Review tokenizer implementation for quoted args and multibyte input handling.

### `sources/base-system/iwd/unit/test-cmac-aes.c`
- **Purpose:** Verifies AES-CMAC against standard known-answer vectors (NIST-style examples).
- **Important symbols/config:** `cmac_test()` checks computed tag for 0/16/40/64-byte messages; `test_precheck()` gates on `l_checksum_cmac_aes_supported()`.
- **Dependencies:** `src/crypto.h` (`cmac_aes`), ELL checksum capability detection.
- **Integration role:** Cryptographic correctness check used by protocols relying on CMAC.
- **Risks:** Vector coverage is narrow (single key, fixed tag len); runtime skipped when backend unsupported.
- **Study notes:** Confirm where CMAC is used (e.g., FT/EAPOL CMAC modes) and whether truncation variants are tested elsewhere.

### `sources/base-system/iwd/unit/test-crypto.c`
- **Purpose:** Broad crypto regression suite: PSK derivation, PTK derivation, AES key-wrap (RFC3394), AES-SIV (RFC5297).
- **Important symbols/config:** `crypto_psk_from_passphrase`; `crypto_derive_pairwise_ptk` with cipher-dependent key lengths; `aes_wrap`/`aes_unwrap`; `aes_siv_encrypt`/`aes_siv_decrypt`; precheck requires AES + SHA1 support.
- **Dependencies:** `src/crypto.h`, ELL cipher/checksum backends.
- **Integration role:** Core validation for WPA/WPA2 key schedule and protected key-data primitives used by handshake code.
- **Risks:** Mostly fixed vectors; little negative testing beyond unwrap tamper case.
- **Study notes:** Map each tested primitive to its callsites in handshake/EAPOL paths.

### `sources/base-system/iwd/unit/test-dpp.c`
- **Purpose:** Validates DPP URI parsing plus DPP authentication/PKEX key derivation vectors.
- **Important symbols/config:** `dpp_parse_uri` tests valid/invalid/duplicate fields; ECC derivation tests (`dpp_derive_k1/k2/ke/*_auth`, `dpp_derive_qi/qr/z/u/v`); ASN.1 point round-trips via `dpp_point_to_asn1`/`dpp_point_from_asn1`.
- **Dependencies:** `src/dpp-util.h`, ELL ECC primitives (`l_ecc_*`), SHA256/getrandom precheck.
- **Integration role:** Regression coverage for DPP onboarding/authentication math and URI intake hardening.
- **Risks:** Heavy reliance on static vectors; parser tests may miss Unicode/encoding oddities.
- **Study notes:** Compare URI constraints with DPP spec and inspect parser rejection paths for memory/overflow safety.

### `sources/base-system/iwd/unit/test-eap-mschapv2.c`
- **Purpose:** Confirms MSCHAPv2 helper functions against RFC/draft test vectors.
- **Important symbols/config:** tests for `mschap_nt_password_hash`, `mschapv2_generate_nt_response`, `mschapv2_generate_authenticator_response`, `mschapv2_get_master_key`, `mschapv2_get_asymmetric_start_key`.
- **Dependencies:** `src/eap-mschapv2.h`, `src/mschaputil.h`, MD4 capability precheck.
- **Integration role:** Supports EAP inner methods relying on MSCHAPv2 correctness.
- **Risks:** Legacy crypto (MD4/MSCHAPv2); minimal failure-path coverage.
- **Study notes:** Trace into EAP-TTLS/PEAP usage paths and ensure downgrade/legacy-mode handling is explicit.

### `sources/base-system/iwd/unit/test-eap-sim.c`
- **Purpose:** Tests EAP-SIM TLV parsing/building, MAC derivation, PRF, and EAP-AKA’ prime derivation vectors.
- **Important symbols/config:** `eap_sim_tlv_iter_*`, `eap_sim_add_attribute` padding modes, `eap_sim_derive_mac`, `eap_sim_fips_prf`; AKA’ checks with `eap_aka_derive_primes` and `eap_aka_prf_prime` against RFC 5448 data.
- **Dependencies:** `src/eap.h`, `src/eap-private.h`, `src/simutil.h`, ELL utilities.
- **Integration role:** Validates SIM/AKA key schedule and packet encoding logic for cellular-auth EAP methods.
- **Risks:** Mostly happy-path vectors; attribute parser fuzz/invalid-length robustness not deeply exercised here.
- **Study notes:** Review how TLV iterator handles malformed nested attributes in production parsing paths.

### `sources/base-system/iwd/unit/test-eapol.c`
- **Purpose:** Comprehensive EAPOL testbed: frame parsing, MIC calculation, WPA/WPA2/FT 4-way + GTK handshakes, retransmit/KRACK protections, integrated supplicant/authenticator SM, and 802.1X EAP-TLS/TTLS flows.
- **Important symbols/config:** large `eapol_key_test_*` frame vectors; `eapol_key_validate` field checks; MIC tests (`hmac_md5`, `hmac_sha1`, `eapol_calculate_mic`); handshake constructors (`eapol_create_ptk_*`, `eapol_create_gtk_*`); SM hook overrides (`__eapol_set_tx_packet_func`, `__handshake_set_get_nonce_func`, install callbacks); retransmit counter update helper `UPDATED_REPLAY_COUNTER`; prechecks `hash_precheck`, `aes_precheck`, `pkcs8_precheck`.
- **Dependencies:** `src/eapol.h`, `src/handshake.h`, `src/crypto.h`, `src/eap*`, `src/ie.h`, Linux ETH_P_PAE, ELL TLS/cert/key/checksum/cipher facilities, local test certs (`CERTDIR`).
- **Integration role:** Central protocol regression suite tying crypto, frame codec, and state-machine behavior together, including security-critical replay/install logic.
- **Risks:** Extremely fixture-heavy and brittle to intentional protocol behavior changes; complex global hook state can hide ordering issues; coverage is deep but mostly vector/scripted, not fuzz-driven.
- **Study notes:** Prioritize reading `src/eapol.c` and `src/handshake.c` alongside retransmit tests to understand anti-reinstallation guarantees.

### `sources/base-system/iwd/unit/test-hmac-md5.c`
- **Purpose:** Validates `hmac_md5` output for empty and canonical “quick brown fox” vectors.
- **Important symbols/config:** `struct hmac_data`; dynamic output truncation based on expected hex length.
- **Dependencies:** `src/crypto.h`; MD5 checksum capability precheck.
- **Integration role:** Baseline correctness for legacy MIC paths (notably WPA descriptor v1 usage).
- **Risks:** MD5 legacy algorithm; tiny vector set.
- **Study notes:** Confirm all MD5 users are legacy-only and appropriately constrained.

### `sources/base-system/iwd/unit/test-hmac-sha1.c`
- **Purpose:** Validates `hmac_sha1` against known vectors.
- **Important symbols/config:** Same structure as MD5 test; two core vectors.
- **Dependencies:** `src/crypto.h`; SHA1 capability precheck.
- **Integration role:** Supports MIC and key-derivation checks in WPA/WPA2-related code.
- **Risks:** Limited case diversity; SHA1 legacy considerations.
- **Study notes:** Cross-reference with EAPOL MIC tests where SHA1 truncation behavior matters.

### `sources/base-system/iwd/unit/test-hmac-sha256.c`
- **Purpose:** Validates `hmac_sha256` for empty and canonical vectors.
- **Important symbols/config:** Same harness pattern as other HMAC tests.
- **Dependencies:** `src/crypto.h`; SHA256 capability precheck.
- **Integration role:** Ensures modern hash primitive correctness used in newer auth/key flows.
- **Risks:** Minimal vector breadth.
- **Study notes:** Check whether SHA256-based AKM-specific MIC/KDF paths have higher-level integration tests elsewhere.

### `sources/base-system/iwd/unit/test-ie.c`
- **Purpose:** Tests IE TLV reader/writer, extended IE handling, RSNE/WPA parse+build compact round-trips, and WSC payload concatenation/encapsulation.
- **Important symbols/config:** `ie_tlv_iter_*`, `ie_tlv_builder_*`; realistic beacon IE blob fixture; RSN/WPA suites via `ie_parse_rsne_from_data`, `ie_build_rsne`, `ie_parse_wpa_from_data`, `ie_build_wpa`; WSC helpers `ie_tlv_extract_wsc_payload`, `ie_tlv_encapsulate_wsc_payload`.
- **Dependencies:** `src/ie.h`, ELL hex/string helpers.
- **Integration role:** Core parser/serializer regression coverage for management frame IE processing.
- **Risks:** Assertions assume strict canonical byte layouts; may fail on equivalent-but-differently-ordered encodings if implementation changes policy.
- **Study notes:** Inspect `src/ie.c` for bounds checks and vendor-IE handling nuances, especially split WSC reassembly logic.

