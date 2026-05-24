# Research: sources/security/gnutls/lib/auth/psk_passwd.c

Source group: `group-026651-409bd28331a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/lib/auth/Makefile.am`
- **Purpose:** Builds the internal `libgnutls_auth.la` authentication module sources.
- **Important symbols/config:** `noinst_LTLIBRARIES`, `libgnutls_auth_la_SOURCES`, `AM_CPPFLAGS`; conditional include path for `ENABLE_MINITASN1`.
- **Dependencies:** Pulls shared build settings from `lib/common.mk`; includes generated and source include dirs (`gl`, `includes`, `minitasn1`).
- **Integration role:** Central build manifest wiring all auth/KX implementations into the library.
- **Risks:** Feature-guarded sources can silently disappear depending on configure flags, changing runtime KX/auth availability.
- **Study notes:** Cross-check with `configure.ac` feature macros (`ENABLE_*`) to map compiled auth surface.

## FILE: `sources/security/gnutls/lib/auth/anon.c`
- **Purpose:** Anonymous finite-field DH handshake handling (`ANON` auth path).
- **Important symbols/config:** `anon_auth_struct`, `gen_anon_server_kx`, `proc_anon_client_kx`, `proc_anon_server_kx`; guarded by `ENABLE_ANON && ENABLE_DHE`.
- **Dependencies:** Reuses DH-common helpers (`_gnutls_dh_common_*`), session cred lookup, auth-info initialization.
- **Integration role:** Registers anonymous-DH callbacks into the mod-auth dispatch table.
- **Risks:** No certificate authentication by design; vulnerable to MITM if enabled/used.
- **Study notes:** Pair with `dh_common.c` to follow parameter generation and shared-secret derivation flow.

## FILE: `sources/security/gnutls/lib/auth/anon.h`
- **Purpose:** Internal types for anonymous auth credentials and per-session auth info.
- **Important symbols/config:** `anon_server_credentials_st`, `anon_client_credentials_st`, `anon_auth_info_st`.
- **Dependencies:** Uses `dh_info_st` from `dh_common.h`; `params_func` callback for DH parameter retrieval.
- **Integration role:** Shared contract between anon finite-field and anon ECDH implementations.
- **Risks:** Credential struct is minimal; correctness depends on external DH params callback behavior.
- **Study notes:** Compare fields with certificate/PSK credential structs to understand common auth-info patterns.

## FILE: `sources/security/gnutls/lib/auth/anon_ecdh.c`
- **Purpose:** Anonymous ECDH handshake handling (`ANON ECDH`).
- **Important symbols/config:** `anon_ecdh_auth_struct`, `gen_anon_ecdh_server_kx`, `proc_anon_ecdh_client_kx`, `proc_anon_ecdh_server_kx`; guarded by `ENABLE_ANON && ENABLE_ECDHE`.
- **Dependencies:** ECDH-common helpers, supported groups (`get_group(session)`), anon credentials/auth-info.
- **Integration role:** Anonymous ECDHE variant wired into auth dispatch.
- **Risks:** Same no-authentication MITM exposure as anon DH; group negotiation correctness is critical.
- **Study notes:** Follow `get_group(session)` provenance in supported-groups extension handling.

## FILE: `sources/security/gnutls/lib/auth/cert.c`
- **Purpose:** Core certificate authentication engine (X.509 and raw public key) for cert-based KX flows.
- **Important symbols/config:** Client/server cert selection (`_gnutls_select_client_cert`, `_gnutls_select_server_cert`), cert message encode/decode (`_gnutls_gen_*crt`, `_gnutls_proc_*crt`), cert request processing, DHE/ECDHE signature gen/verify, selected-cert lifecycle (`selected_certs_set`, `_gnutls_selected_certs_deinit`).
- **Dependencies:** ASN.1 parsing (`libtasn1`), pubkey/signature APIs, TLS version/signature negotiation, certificate type negotiation, OCSP callbacks/data.
- **Integration role:** Shared cert logic used by RSA/DHE/ECDHE/SRP-RSA/GOST auth modules.
- **Risks:** High complexity and many ownership transfers (`gnutls_pcert_st`, selected cert state); parsing and policy branches are broad attack surface; compatibility flags can relax key-usage enforcement.
- **Study notes:** Trace handshake call sites for: cert selection timing, auth-info initialization, and signature algorithm selection in TLS1.0/1.2/TLS1.3 paths.

## FILE: `sources/security/gnutls/lib/auth/cert.h`
- **Purpose:** Internal API/types for certificate credentials, selected cert chains, and cert auth-info.
- **Important symbols/config:** `certs_st`, `certificate_credentials_st`, `cert_auth_info_st`, `MAX_OCSP_RESPONSES`, `get_key_usage()` helper.
- **Dependencies:** X.509 trust list, abstract key APIs, OCSP callback types, DH info embedding.
- **Integration role:** Declares cross-module cert APIs consumed by multiple KX/auth files.
- **Risks:** Large shared struct with many callbacks and flags; misuse can cause lifecycle bugs or policy bypasses.
- **Study notes:** Map which fields are server-only vs client-only vs TLS1.3-specific to reduce mental load.

## FILE: `sources/security/gnutls/lib/auth/dh_common.c`
- **Purpose:** Shared finite-field DH routines for DHE, anon-DH, and DHE-PSK.
- **Important symbols/config:** `_gnutls_proc/gen_dh_common_*`, `_gnutls_dh_common_print_server_kx`, `_gnutls_free_dh_info`; guarded by `ENABLE_DHE || ENABLE_ANON`.
- **Dependencies:** MPI/PK derivation, session DH state, group priority list (FFDHE), optional FIPS checks.
- **Integration role:** Central parser/generator for DH params/public values and shared-secret derivation.
- **Risks:** Parameter validation is security-critical (prime sizes, illegal values, FFDHE matching); regression here impacts multiple KX methods.
- **Study notes:** Review interaction with `_gnutls_figure_dh_params` and priority/group config for min/max bit enforcement.

## FILE: `sources/security/gnutls/lib/auth/dh_common.h`
- **Purpose:** Declares DH shared helpers and `dh_info_st` container.
- **Important symbols/config:** `dh_info_st` (`secret_bits`, `prime`, `generator`, `public_key`) and DH common function prototypes.
- **Dependencies:** Relies on generic `auth.h`/session types.
- **Integration role:** Minimal interface boundary used by anon, DHE, and PSK DH code.
- **Risks:** None by itself; correctness depends on implementations.
- **Study notes:** Useful as quick index for DH helper entry points.

## FILE: `sources/security/gnutls/lib/auth/dhe.c`
- **Purpose:** Certificate-authenticated finite-field DHE key exchange logic.
- **Important symbols/config:** `dhe_rsa_auth_struct`, `dhe_dss_auth_struct`, `gen_dhe_server_kx`, `proc_dhe_server_kx`, `proc_dhe_client_kx`.
- **Dependencies:** `cert.c` for cert/signature handling, `dh_common.c` for DH params/KX.
- **Integration role:** Wires DHE_* ciphersuite handshake callbacks into auth framework.
- **Risks:** Signature verification and DH parsing split across modules; mismatch bugs can break auth guarantees.
- **Study notes:** Follow `sig_pos` usage to see exact bytes signed/verified for ServerKeyExchange.

## FILE: `sources/security/gnutls/lib/auth/dhe_psk.c`
- **Purpose:** PSK + ephemeral DH/ECDH hybrid KX (`DHE PSK`, `ECDHE PSK`).
- **Important symbols/config:** `dhe_psk_auth_struct`, `ecdhe_psk_auth_struct`; username/hint parsing, PSK lookup, DH/ECDH shared secret combination.
- **Dependencies:** PSK credential/password helpers, DH/ECDH common modules, auth-info init.
- **Integration role:** Implements mixed-auth KX where PSK identity plus ephemeral exchange derive session key.
- **Risks:** Input parsing for identity/hints and username length limits is sensitive; auth-info reuse errors could corrupt state.
- **Study notes:** Compare server/client flows with plain `psk.c` to understand where ephemeral contribution is added.

## FILE: `sources/security/gnutls/lib/auth/ecdhe.c`
- **Purpose:** Shared ECDHE logic and cert-authenticated ECDHE auth modules.
- **Important symbols/config:** `ecdhe_ecdsa_auth_struct`, `ecdhe_rsa_auth_struct`, `_gnutls_proc/gen_ecdh_common_*`, `_gnutls_ecdh_common_print_server_kx`.
- **Dependencies:** Supported groups extension, ECC import/export, PK derive, cert signature verification helpers.
- **Integration role:** Core ECDHE parser/generator used by cert ECDHE, anon ECDH, and ECDHE-PSK paths.
- **Risks:** Curve/group negotiation and point validation are critical; handling differs for classic EC vs X25519/X448.
- **Study notes:** Track `get_group(session)` and `_gnutls_session_supports_group()` to understand negotiated-curve enforcement.

## FILE: `sources/security/gnutls/lib/auth/ecdhe.h`
- **Purpose:** Exposes ECDH/ECDHE shared helper prototypes.
- **Important symbols/config:** client/server common KX gen/proc and PSK-aware variants.
- **Dependencies:** Uses `gnutls_group_entry_st` and generic auth/session types.
- **Integration role:** Interface used by ECDHE cert, anon ECDH, and PSK-ECDHE modules.
- **Risks:** None standalone.
- **Study notes:** Start here when tracing ECDHE call graph across modules.

## FILE: `sources/security/gnutls/lib/auth/psk.c`
- **Purpose:** Plain PSK authentication/key-exchange handling.
- **Important symbols/config:** `psk_auth_struct`, `_gnutls_set_psk_session_key`, `_gnutls_gen/proc_psk_*_kx`.
- **Dependencies:** PSK credential retrieval, password lookup, auth-info storage for identity/hint.
- **Integration role:** Implements baseline PSK KX and shared premaster formatting used by related PSK modes.
- **Risks:** Username/hint parsing and key material memory handling are sensitive; missing-user behavior delegated to passwd layer.
- **Study notes:** Premaster layout logic is reused conceptually in RSA-PSK and DHE-PSK hybrids.

## FILE: `sources/security/gnutls/lib/auth/psk.h`
- **Purpose:** Internal PSK credential/auth-info structs and helper macros.
- **Important symbols/config:** `psk_client_credentials_st`, `psk_server_cred_st`, `psk_auth_info_st`, `_gnutls_copy_psk_string`.
- **Dependencies:** Includes DH info for DHE-PSK, binder-algo pointers for TLS 1.3 PSK binder use.
- **Integration role:** Shared type contract for PSK modules and credential management.
- **Risks:** String copy helper assumes prior length checks (`MAX_USERNAME_SIZE`); misuse could assert/fail.
- **Study notes:** Note mixed legacy callback versions (`get_function1/2/3`, `pwd_callback1/2/3`).

## FILE: `sources/security/gnutls/lib/auth/psk_passwd.c`
- **Purpose:** PSK credential backend: parse password file and resolve per-username keys.
- **Important symbols/config:** `_gnutls_psk_pwd_find_entry`, `_gnutls_find_psk_key`, `username_matches`, `_randomize_psk`.
- **Dependencies:** File I/O (`getline`), hex decode, optional callback path, secure random.
- **Integration role:** Supplies server-side PSK key resolution and client-side key retrieval abstraction.
- **Risks:** File format parsing failures and callback contract errors can surface as auth failure; random fallback for unknown users must remain indistinguishable.
- **Study notes:** Unknown-user randomization is deliberate anti-enumeration behavior.

## FILE: `sources/security/gnutls/lib/auth/psk_passwd.h`
- **Purpose:** Declarations for PSK password/key lookup helpers.
- **Important symbols/config:** `_gnutls_psk_pwd_find_entry`, `_gnutls_find_psk_key`.
- **Dependencies:** Consumed by PSK, DHE-PSK, ECDHE-PSK, RSA-PSK implementations.
- **Integration role:** Small shared API boundary.
- **Risks:** None standalone.
- **Study notes:** Review callers for memory ownership (`free` flag) handling.

## FILE: `sources/security/gnutls/lib/auth/rsa.c`
- **Purpose:** Classic RSA key exchange for certificate auth.
- **Important symbols/config:** `rsa_auth_struct`, `_gnutls_gen_rsa_client_kx`, `proc_rsa_client_kx`, `_gnutls_get_public_rsa_params`.
- **Dependencies:** Cert auth info extraction, PK encrypt/decrypt, RNG, key-usage checks.
- **Integration role:** Provides non-(EC)DHE RSA KX path in auth dispatch.
- **Risks:** Legacy RSA KX oracle risks are mitigated by random fallback/version overwrite logic; any timing/control-flow regression is high risk.
- **Study notes:** Focus on ciphertext-length check and post-decrypt constant-behavior comments.

## FILE: `sources/security/gnutls/lib/auth/rsa_common.h`
- **Purpose:** Shared declaration for extracting peer RSA public parameters.
- **Important symbols/config:** `_gnutls_get_public_rsa_params`.
- **Dependencies:** Used by RSA and RSA-PSK modules.
- **Integration role:** Avoids duplicate public-key extraction logic.
- **Risks:** None standalone.
- **Study notes:** Trace into `rsa.c` implementation for cert-type handling nuance.

## FILE: `sources/security/gnutls/lib/auth/rsa_psk.c`
- **Purpose:** Hybrid RSA-PSK KX implementation.
- **Important symbols/config:** `rsa_psk_auth_struct`, `_gnutls_gen_rsa_psk_client_kx`, `_gnutls_proc_rsa_psk_client_kx`, `set_rsa_psk_session_key`.
- **Dependencies:** RSA public-key extraction/encryption, PSK lookup, selected server private key for decrypt.
- **Integration role:** Combines RSA-encrypted premaster with PSK identity/key in one KX flow.
- **Risks:** Shares RSA oracle-sensitive decrypt path concerns; careful memory cleanup required for combined secrets.
- **Study notes:** Compare premaster layout here vs `_gnutls_set_psk_session_key` in plain PSK mode.

## FILE: `sources/security/gnutls/lib/auth/srp_kx.c`
- **Purpose:** Core SRP key exchange protocol implementation and SRP group constants.
- **Important symbols/config:** `srp_auth_struct`, `_gnutls_gen/proc_srp_*_kx`, `check_param_mod_n`, `check_g_n`; large static groups (1024..8192).
- **Dependencies:** SRP math helpers (`_gnutls_calc_srp_*`), SRP extension private data (username/password), password entry loader.
- **Integration role:** Implements SRP-only authentication KX and exposes known SRP groups.
- **Risks:** SRP parameter validation is critical; accepting unknown/weak groups or malformed A/B values would break security.
- **Study notes:** Distinguish client/server calculation paths (`S1` vs `S2`) and cleanup of temporary MPI secrets.

## FILE: `sources/security/gnutls/lib/auth/srp_kx.h`
- **Purpose:** SRP credential/auth-info types and SRP KX function declarations.
- **Important symbols/config:** `srp_client_credentials_st`, `srp_server_cred_st`, `srp_server_auth_info_st`, `SRP_FAKE_SALT_MAC`.
- **Dependencies:** Tied to SRP extension and passwd modules.
- **Integration role:** Shared contract for SRP auth and credential setup.
- **Risks:** Fake salt seed sizing/config correctness affects anti-enumeration behavior.
- **Study notes:** Check where `fake_salt_seed`/`fake_salt_length` are configured in public API.

## FILE: `sources/security/gnutls/lib/auth/srp_passwd.c`
- **Purpose:** Reads SRP password/config files and constructs verifier/salt/group entries.
- **Important symbols/config:** `_gnutls_srp_pwd_read_entry`, `parse_tpasswd_values`, `parse_tpasswd_conf_values`, `_randomize_pwd_entry`, `_gnutls_srp_entry_free`.
- **Dependencies:** File parsing, custom SRP base64 decode, RNG, MAC API for fake-salt generation.
- **Integration role:** Backend for server-side SRP identity lookup and unknown-user blinding.
- **Risks:** Parsing errors and file integrity issues directly impact auth; fake-entry generation must avoid leaking user existence.
- **Study notes:** The function intentionally returns randomized verifier+salt when username is missing.

## FILE: `sources/security/gnutls/lib/auth/srp_passwd.h`
- **Purpose:** SRP password-entry struct and loader/free API declarations.
- **Important symbols/config:** `SRP_PWD_ENTRY`, `_gnutls_srp_pwd_read_entry`, `_gnutls_srp_entry_free`, `_gnutls_sbase64_decode`.
- **Dependencies:** Used by SRP KX and SRP-RSA modules.
- **Integration role:** Thin API boundary for SRP credential materialization.
- **Risks:** None standalone.
- **Study notes:** Ownership rules are explicit: entry allocated locally and must be freed via provided function.

## FILE: `sources/security/gnutls/lib/auth/srp_rsa.c`
- **Purpose:** SRP key exchange with certificate signature authentication (SRP_RSA/SRP_DSS style).
- **Important symbols/config:** `srp_rsa_auth_struct`, `srp_dss_auth_struct`, `gen_srp_cert_server_kx`, `proc_srp_cert_server_kx`.
- **Dependencies:** Combines SRP KX payload generation/parsing with cert signature sign/verify helpers.
- **Integration role:** Hybrid mode binding SRP parameters to server certificate identity.
- **Risks:** Signature coverage must exactly match SRP KX bytes; parsing offsets are sensitive.
- **Study notes:** Verify `vparams` construction and signature-algorithm parsing for TLS versions with selectable sighash.

## FILE: `sources/security/gnutls/lib/auth/srp_sb64.c`
- **Purpose:** Implements SRP-specific nonstandard base64 codec and public encode/decode wrappers.
- **Important symbols/config:** `b64table`/`asciitable`, `_gnutls_sbase64_encode`, `_gnutls_sbase64_decode`, `gnutls_srp_base64_*` APIs.
- **Dependencies:** Used by SRP password file parser/serializer.
- **Integration role:** Compatibility layer with libsrp password file format.
- **Risks:** Nonstandard codec should not be reused outside SRP; edge-case decode handling is security-relevant for parser robustness.
- **Study notes:** Fallback stubs return `GNUTLS_E_UNIMPLEMENTED_FEATURE` when SRP is disabled.

## FILE: `sources/security/gnutls/lib/auth/vko_gost.c`
- **Purpose:** GOST VKO-based key exchange implementation (`VKO_GOST` auth path).
- **Important symbols/config:** `vko_gost_auth_struct`, `gen_vko_gost_client_kx`, `proc_vko_gost_client_kx`, `calc_ukm`, `vko_prepare_client_keys`.
- **Dependencies:** GOST key transport encrypt/decrypt helpers, ASN.1 length parsing, cert auth info extraction, supported groups.
- **Integration role:** Specialized cert-authenticated KX mode for GOST ciphersuites.
- **Risks:** ASN.1 envelope parsing and mixed key-material handling are high-sensitivity; mode is explicitly non-PFS per comment.
- **Study notes:** UKM derives from both randoms; follow `_gnutls_gost_keytrans_*` for wrap/unwrap details and compatibility behavior.

