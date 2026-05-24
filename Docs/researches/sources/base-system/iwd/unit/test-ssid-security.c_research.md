# Research: sources/base-system/iwd/unit/test-ssid-security.c

Source group: `group-003472-07600ca99c5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/unit/test-json.c`
- **Purpose:** Unit-tests `src/json.h` iterator/parser behavior across strings, unicode, escaped unicode, objects, primitives, arrays, nested arrays, missing optional keys, and key-order independence.
- **Important symbols/config:** `json_contents_new/free`, `json_iter_init`, `json_iter_parse`, `json_iter_next`, `json_iter_get_*`, `JSON_MANDATORY`, `JSON_OPTIONAL`, `JSON_UNDEFINED`; `_auto_(l_free)` cleanup usage from ELL.
- **Dependencies:** ELL (`ell/ell.h`, `ell/useful.h`) plus internal JSON implementation.
- **Integration role:** Acts as behavioral contract for config/protocol JSON parsing in iwd; validates both parsing success paths and type/accessor discipline.
- **Risks/gaps:** Mostly assert-driven happy-path checks; limited malformed/hostile JSON coverage and no fuzz/property testing.
- **Study notes:** Test suite clarifies iterator model: object parse via key-spec list, array traversal via `json_iter_next`, and primitive accessors are type-strict.

## `sources/base-system/iwd/unit/test-kdf-sha256.c`
- **Purpose:** Verifies `kdf_sha256()` output against a known test vector.
- **Important symbols/config:** `struct kdf_data`, `kdf_test`, `test_precheck`, `l_test_add_data_func_precheck`.
- **Dependencies:** `src/crypto.h`, ELL checksum capability (`l_checksum_is_supported(L_CHECKSUM_SHA256, true)`).
- **Integration role:** Regression guard for KDF correctness used by higher-level auth/key derivation code.
- **Risks/gaps:** Single vector only; no negative/boundary tests (zero lengths, max output, invalid params).

## `sources/base-system/iwd/unit/test-mpdu.c`
- **Purpose:** Tests MPDU validation/parsing for management frames and IE order/duplicate handling; also tests IE sorting logic.
- **Important symbols/config:** `mpdu_validate`, `MPDU_SEQUENCE_NUMBER`, `mpdu_sort_ies`, `IE_TYPE_*`; fixtures for good/bad/ugly IE layouts.
- **Dependencies:** `src/mpdu.h`, `src/ie.h`, ELL endian helpers.
- **Integration role:** Defines acceptance/rejection behavior for real 802.11 management frames and ensures deterministic IE sorting for transmit paths.
- **Risks/gaps:** Coverage is fixture-specific; some tolerated duplicate/ordering behavior is policy-sensitive and could mask interoperability/security edge cases if assumptions change.
- **Study notes:** Includes explicit case where “technically illegal” duplicate IE is tolerated in association response path.

## `sources/base-system/iwd/unit/test-nl80211util.c`
- **Purpose:** Validates generic and nested netlink attribute parsing helpers.
- **Important symbols/config:** `nl80211_parse_attrs`, `nl80211_parse_nested`, `l_genl_msg_*` constructors/appends.
- **Dependencies:** `src/nl80211util.h`, kernel `linux/nl80211.h`, ELL generic netlink message API.
- **Integration role:** Guards correctness of low-level nl80211 message decoding used across driver/control-plane paths.
- **Risks/gaps:** Only success-path checks; no malformed length/type mismatch or missing-attr failure assertions.

## `sources/base-system/iwd/unit/test-p2p.c`
- **Purpose:** Extensive parse/build tests for P2P attributes and frame-specific IE payloads (beacon, probe req/resp, association req/resp, provision discovery req/resp).
- **Important symbols/config:** `p2p_attr_iter_*`, `p2p_parse_*`, `p2p_build_*`, `p2p_clear_*`, `ie_tlv_extract_p2p_payload`, `p2p_payload_cmd` (order-insensitive payload comparator), NOA descriptor queue comparison.
- **Dependencies:** `src/p2putil.h`, `src/ie.h`, ELL queue/memory helpers.
- **Integration role:** Core interoperability safety net for P2P IE handling, especially with non-canonical attribute ordering and IE segmentation differences across vendors.
- **Risks/gaps:** Comparator intentionally rejects unknown/duplicate attribute-type patterns in compared payload sets; may not model all spec-legal multi-instance cases.
- **Study notes:** Good reference for expected defaults of optional parsed fields and for frame-header offsets used when extracting/decoding action-frame payload.

## `sources/base-system/iwd/unit/test-pmksa.c`
- **Purpose:** Tests PMKSA cache capacity, insertion/eviction behavior, lookup semantics, and expiration.
- **Important symbols/config:** `__pmksa_set_config`, `pmksa_cache_put/get/expire`, `__pmksa_cache_get_all`; module lifecycle via `pmksa->init()/exit()`.
- **Dependencies:** `src/pmksa.h`, `src/module.h`, `src/util.h`, ELL settings.
- **Integration role:** Verifies PMKSA cache behavior that affects roaming/fast reauth decisions.
- **Risks/gaps:** Uses internal/private APIs and assumes single compiled module (`__start___iwd_module`); could be brittle across module-link changes.
- **Study notes:** Test implies `pmksa_cache_get` removes returned entry (used count drops after successful get).

## `sources/base-system/iwd/unit/test-prf-sha1.c`
- **Purpose:** Verifies `prf_sha1()` against three known vectors.
- **Important symbols/config:** `struct prf_data`, `prf_test`, SHA1 capability precheck.
- **Dependencies:** `src/crypto.h`, ELL checksum backend.
- **Integration role:** Regression protection for legacy PRF paths still required by protocol logic.
- **Risks/gaps:** No adversarial input coverage; SHA1 availability is runtime-gated.

## `sources/base-system/iwd/unit/test-sae.c`
- **Purpose:** Validates SAE state-machine behavior and crypto derivation logic (anti-clogging, reflection defense, malformed frames, bad group/confirm, confirm-after-accept, end-to-end exchange, PT/PWE derivation vectors).
- **Important symbols/config:** `sae_sm_new`, `auth_proto_*`, synthetic auth/assoc frame builders, wrapped `__wrap_l_ecc_supported_ike_groups` (forces group 19), `crypto_derive_sae_*`, HKDF and ECC checks.
- **Dependencies:** `src/sae.h`, `src/auth-proto.h`, `src/handshake.h`, `src/mpdu.h`, `src/crypto.h`, ELL ECC/checksum/random support.
- **Integration role:** High-value correctness/security regression suite for WPA3-SAE handshake robustness and cryptographic consistency.
- **Risks/gaps:** Group coverage limited by wrapper to IKE group 19; vector-driven tests are deterministic but narrow versus full interoperability matrix.
- **Study notes:** Useful map of expected SAE TX frame lengths/fields for commit/confirm and error handling (`-EAGAIN`, `-EPROTO` paths).

## `sources/base-system/iwd/unit/test-ssid-security.c`
- **Purpose:** Tests mapping from BSS capability + RSNE content to iwd `enum security`.
- **Important symbols/config:** `ie_parse_rsne_from_data`, `security_determine`, fixtures for open/WEP/WPA(PSK)/WPA2(PSK)/802.1X.
- **Dependencies:** `src/iwd.h`, `src/common.h`, `src/ie.h`.
- **Integration role:** Ensures network security classification shown/used by scanning/connection logic is consistent.
- **Risks/gaps:** Narrow matrix; newer modes not covered in this file.

## `sources/base-system/iwd/unit/test-storage.c`
- **Purpose:** Negative test for profile decryption input validation (too-short encrypted bytes/salt).
- **Important symbols/config:** `storage_init/exit`, `__storage_decrypt`, AES-CTR precheck.
- **Dependencies:** `src/storage.h`, ELL settings/cipher support.
- **Integration role:** Guards against malformed on-disk profile data being treated as valid.
- **Risks/gaps:** Single failure scenario only; no successful decrypt path or broader corruption patterns.

## `sources/base-system/iwd/unit/test-util.c`
- **Purpose:** Unit tests for utility helpers: SSID UTF-8 conversion, domain/username parsing, IPv4 prefix parsing, linear mapping.
- **Important symbols/config:** `util_ssid_to_utf8`, `util_get_domain`, `util_get_username`, `util_ip_prefix_tohl`, `util_linear_map`.
- **Dependencies:** `src/util.h`, `src/defs.h`, libc networking (`inet_ntop`, `htonl`), ELL test harness.
- **Integration role:** Stabilizes shared helper behavior reused by config, identity, and networking codepaths.
- **Risks/gaps:** Focuses deterministic examples; does not stress locale/encoding edge cases beyond sample bytes.

## `sources/base-system/iwd/unit/test-wsc.c`
- **Purpose:** Comprehensive WSC/WSC-R protocol test suite: attribute iterators, beacon/probe parsing, PIN validation, UUID derivation, DH pubkey derivation, M1–M8 and encrypted-settings parse/build, EAP-WSC handshake flows, retransmission behavior, and AP↔STA integrated WSC-R exchange.
- **Important symbols/config:** `wsc_parse_*`/`wsc_build_*` families, `wsc_pin_*`, `wsc_uuid_from_addr`, `wsc_kdf`, EAPOL harness hooks (`__eapol_set_tx_packet_func`, `__eapol_rx_packet`), handshake event callbacks, precheck macros (`getrandom`, AES-CBC, DH+crypto).
- **Dependencies:** `src/wscutil.h`, `src/eapol.h`, `src/eap.h`, `src/eap-wsc.h`, `src/crypto.h`, `src/handshake.h`, `src/mpdu.h`, `src/ie.h`, ELL key/cipher/checksum/random/settings.
- **Integration role:** Major interoperability and regression backbone for WPS enrollment/registrar behavior, including credential exchange and EAP state progression.
- **Risks/gaps:** Heavily fixture-based and long-message exact-match dependent (brittle to intentional wire-format changes); retransmission test explicitly “no fragmentation,” so fragmented-flow coverage is limited.
- **Study notes:** Good reference corpus for exact on-wire WSC message layouts and for deriving/validating authenticators from M1/M2 material.

