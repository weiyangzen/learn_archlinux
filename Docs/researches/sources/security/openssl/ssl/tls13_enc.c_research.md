# Research: sources/security/openssl/ssl/tls13_enc.c

Source group: `group-027066-1521797f8c41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/ssl/tls13_enc.c`

- **Purpose:** Implements TLS 1.3 key schedule and record-layer key transitions: HKDF label expansion, traffic secret derivation, Finished MAC, exporter secrets, key updates, and record-layer rekey/setup.
- **Important symbols/configuration:** `tls13_hkdf_expand_ex`, `tls13_generate_secret`, `tls13_change_cipher_state`, `tls13_update_key`, `tls13_final_finish_mac`, `tls13_export_keying_material(_early)`, `TLS13_MAX_LABEL_LEN`, fixed TLS labels (`"c hs traffic"`, `"s ap traffic"`, `"traffic upd"`, etc.), and `label_prefix` (`"tls13 "`).
- **Dependencies:** Heavy EVP/KDF stack (`EVP_KDF_fetch` with `OSSL_KDF_NAME_TLS1_3_KDF`, `EVP_Q_mac`, digest/cipher metadata), SSL internals (`ssl_handshake_md`, `ssl_handshake_hash`, `ssl_set_new_record_layer`, `ssl_log_secret`), record-layer direction/protection enums, and optional ECH path logic.
- **Integration role:** Central bridge between handshake transcript state and concrete record protection keys/IVs/tags. It writes secrets into `SSL_CONNECTION` state (`*_traffic_secret`, finished secrets, exporter/resumption secrets), then activates them through `ssl_set_new_record_layer`.
- **Risks / sharp edges:**  
  - Many branches keyed by `which` flags; wrong flag combinations can produce subtle transcript/hash mismatches.  
  - Early data path has special cipher/hash source selection and ECH transcript handling; correctness depends on handshake buffer/inner CH availability.  
  - Memory hygiene is careful but fragile: temporary secret buffers/IV allocations must always hit cleanup paths.  
  - Label length guard (`TLS13_MAX_LABEL_LEN`) and `raise_error` behavior differ between fatal/nonfatal callers (e.g., exporter APIs).
- **Study notes:**  
  - Read `tls13_change_cipher_state` as the main control plane; most helpers feed into it.  
  - Track transcript hash source per phase (`handshake_traffic_hash`, `server_finished_hash`, live `ssl_handshake_hash`).  
  - Map each derived label to RFC 8446 key-schedule stages; this file encodes those transitions directly.

---

### `sources/security/openssl/ssl/tls_depr.c`

- **Purpose:** Compatibility shim for deprecated TLS APIs, mainly old HMAC-context callback shape and legacy DH/EC entry points.
- **Important symbols/configuration:** `OPENSSL_SUPPRESS_DEPRECATED`, `ssl_hmac_old_*` wrappers, `ssl_hmac_get0_HMAC_CTX`, `ssl_dh_to_pkey`, `ssl_set_tmp_ecdh_groups`, `SSL_CTX_set_tmp_dh_callback`, `SSL_set_tmp_dh_callback`.
- **Dependencies:** Deprecated OpenSSL primitives (`HMAC_CTX_*`, `EVP_PKEY_set1_DH`, `EC_KEY_get0_group`), SSL ctrl callback plumbing (`SSL_CTX_callback_ctrl`, `SSL_callback_ctrl`), and group mapping via `tls1_set_groups`.
- **Integration role:** Keeps older public API contracts functioning while core code uses newer EVP-style paths elsewhere.
- **Risks / sharp edges:**  
  - Intentionally relies on deprecated interfaces; long-term maintenance/removal risk.  
  - Callback-based APIs can expose app-side misuse (bad digest names, invalid DH/EC objects).  
  - Feature-guarded behavior (`OPENSSL_NO_DEPRECATED_3_0`, `OPENSSL_NO_DH`, `OPENSSL_NO_EC`) changes compiled surface.
- **Study notes:**  
  - Treat this as adaptation layer, not cryptographic core logic.  
  - Useful for understanding ABI/backward-compat obligations in SSL API evolution.

---

### `sources/security/openssl/ssl/tls_srp.c`

- **Purpose:** Implements deprecated SSL-SRP support: SRP context lifecycle, server/client parameter setup, SRP key agreement, and master-secret generation hooks.
- **Important symbols/configuration:** `ssl_ctx_srp_ctx_*_intern`, `ssl_srp_ctx_*_intern`, `ssl_srp_server_param_with_username_intern`, `srp_generate_server_master_secret`, `srp_generate_client_master_secret`, `srp_verify_server_param`, `ssl_srp_calc_a_param_intern`, public `SSL_CTX_set_srp_*` controls.
- **Dependencies:** Deprecated SRP APIs (`SRP_Calc_*`, `SRP_Verify_*`, `SRP_check_known_gN_param`, `SRP_create_verifier_BN_ex`), BIGNUM lifecycle, RNG (`RAND_priv_bytes_ex`), SSL callback/ctrl framework, and `ssl_generate_master_secret`.
- **Integration role:** Plugs SRP-derived premaster/master secret material into normal SSL handshake flow while exposing legacy SRP configuration callbacks and getters.
- **Risks / sharp edges:**  
  - Uses deprecated SRP stack by design; future removal risk is explicit.  
  - Complex ownership/copy/free paths for many BIGNUM/string fields; leak/dangling risks if altered.  
  - Security checks depend on both built-in validation and optional app callbacks; misconfigured callbacks can weaken posture.  
  - Password handling is sensitive; code clears secrets on exit paths, but caller callback quality matters.
- **Study notes:**  
  - Separate server path (`B = kv + g^b mod N`) vs client path (`x`, `u`, client key calc) when reading.  
  - Track where SRP context is copied from `SSL_CTX` to `SSL_CONNECTION`; many bugs historically live in init/free symmetry.

