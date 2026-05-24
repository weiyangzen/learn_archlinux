# Research: sources/security/gnupg/g10/t-keydb-get-keyblock.c

Source group: `group-026465-dafaecc2fcff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/g10/pubkey-enc.c`
- **Purpose:** Decrypt OpenPGP public-key-encrypted session key packets (`PKT_PUBKEY_ENC`) into a `DEK`, including RSA/ElGamal/ECDH/Kyber paths.
- **Important symbols/config:** `get_session_key`, `get_it`, `ecdh_sexp_build`, `get_override_session_key`; options affecting behavior include `opt.try_all_secrets`, `opt.skip_hidden_recipients`, `opt.compliance`, `opt.flags.require_pqc_encryption`, `opt.compat_flags`.
- **Dependencies:** secret-key enumeration (`enum_secret_keys`), agent RPC (`agent_pkdecrypt`), packet/keydb helpers, compliance checks, cipher capability checks, status output.
- **Integration role:** Core decryption path between parsed PKESK packets and final symmetric decrypt setup; also emits policy/usage warnings and `STATUS_DECRYPTION_KEY`.
- **Risks/edge cases:** complex per-algorithm frame parsing, legacy padding quirks, hidden-recipient behavior, anonymous recipient scanning cost, and subtle compatibility branches (old encoding, test flag for Kyber fixed-info).
- **Study notes:** Track `frameidx`/checksum flow carefully; this file is where decrypted session-key framing rules actually become enforced.

### `sources/security/gnupg/g10/pubring.asc`
- **Purpose:** Large ASCII-armored public key block bundle (legacy key material).
- **Important content:** Multiple historical keys/user IDs/signatures in one armored stream; includes old-version metadata (`GnuPG v1.0.0e`).
- **Dependencies:** Consumed as OpenPGP armored key data by key import/parsing code (not executable source).
- **Integration role:** Data fixture/reference keyring material inside `g10`.
- **Risks/edge cases:** Very old algorithms/preferences/signatures may trigger weak/legacy code paths if used in tests; large static blob is hard to audit manually.
- **Study notes:** Treat as test/reference corpus, useful for compatibility regression coverage.

### `sources/security/gnupg/g10/revoke.c`
- **Purpose:** Interactive generation of revocation certificates (standard and designated-revoker workflows).
- **Important symbols/config:** `gen_revoke`, `gen_desig_revoke`, `gen_standard_revoke`, `create_revocation`, `export_minimal_pk`, `ask_revocation_reason`, `revocation_reason_build_cb`; blocks batch mode via `opt.batch`.
- **Dependencies:** keydb lookup/search, packet building, armor output, agent secret-key availability checks, TTY prompt stack (`cpr_*`, `tty_*`), signature construction (`make_keysig_packet`).
- **Integration role:** Produces portable revocation artifacts and embeds appropriate reason subpacket (`SIGSUBPKT_REVOC_REASON`); supports PGP interoperability by exporting minimal key material when needed.
- **Risks/edge cases:** interactive-only flow, ambiguous name handling, designated revoker matching complexity, and reliance on user-confirmation prompts; malformed/absent UID/selfsig handling in minimal export path.
- **Study notes:** `export_minimal_pk` ordering and `revkey` inclusion logic are central for interop with older consumers.

### `sources/security/gnupg/g10/rmd160.c`
- **Purpose:** Internal RIPEMD-160 implementation used for non-cryptographic internal identifiers (historically trustdb-related), even in FIPS contexts.
- **Important symbols:** `rmd160_hash_buffer` public entry point; internals `rmd160_init`, `rmd160_write`, `rmd160_final`, `transform`.
- **Dependencies:** only local types/header (`types.h`, `rmd160.h`), no libgcrypt hashing calls for this primitive.
- **Integration role:** Stable legacy hash utility retained for compatibility behavior.
- **Risks/edge cases:** Custom crypto implementation burden; correctness depends on endian handling and padding/length accounting. Not intended for modern cryptographic assurance decisions.
- **Study notes:** Two-lane RIPEMD-160 round schedule is fully inlined; good candidate for test-vector verification if touched.

### `sources/security/gnupg/g10/rmd160.h`
- **Purpose:** Minimal header exposing `rmd160_hash_buffer`.
- **Important symbols:** `void rmd160_hash_buffer(void *outbuf, const void *buffer, size_t length);`
- **Dependencies:** requires `size_t` from includer context.
- **Integration role:** Interface boundary for legacy RIPEMD-160 helper.
- **Risks/edge cases:** Thin API surface; misuse risk is mainly caller-side buffer sizing (expects 20-byte output).
- **Study notes:** No context API; one-shot hashing only.

### `sources/security/gnupg/g10/seckey-cert.c`
- **Purpose:** Deprecated reference-only code for secret-key decryption/checking logic.
- **Important symbols:** hard-disabled by `#error`; contains `xxxx_do_check` with old passphrase/cipher/checksum flow.
- **Dependencies:** old secret-key packet/cipher internals (`passphrase_to_dek`, `pk_check_secret_key`, etc.).
- **Integration role:** Not compiled; archival reference.
- **Risks/edge cases:** Stale code can mislead maintainers if treated as active; security logic here is historical and not authoritative.
- **Study notes:** Useful only for archaeology of pre-agent secret-key handling.

### `sources/security/gnupg/g10/server.c`
- **Purpose:** Assuan-based OpenPGP server mode command handler.
- **Important symbols/config:** `gpg_server`, command handlers (`cmd_recipient`, `cmd_encrypt`, `cmd_decrypt`, `cmd_verify`, etc.), `server_local_s`, `option_handler`, `gpg_proxy_pinentry_notify`.
- **Dependencies:** libassuan IPC, encryption/decryption core calls, status subsystem, fd lifecycle management.
- **Integration role:** Scriptable/control-channel interface for selected operations; many commands remain `GPG_ERR_NOT_SUPPORTED`.
- **Risks/edge cases:** Partial implementation surface, fd/resource lifecycle correctness, legacy “work in progress” verify path comments, platform differences (`HAVE_W32_SYSTEM`).
- **Study notes:** `RESET`/fd close semantics and recipient list lifetime are key to safe multi-command sessions.

### `sources/security/gnupg/g10/seskey.c`
- **Purpose:** Session-key generation and PK-encoding of session keys/digest values for signing/verification.
- **Important symbols:** `make_session_key`, `encode_session_key`, `encode_md_value`, helper `do_encode_md`.
- **Dependencies:** cipher/digest helpers from libgcrypt/OpenPGP wrappers, algorithm metadata (`openpgp_cipher_get_algo_keylen`, key params).
- **Integration role:** Shared primitive for encryption setup and signature MPI preparation across RSA/DSA/ECDSA/EdDSA/ECDH/Kyber paths.
- **Risks/edge cases:** framing/padding correctness is critical (PKCS#1 v1.5, ECDH padding, Kyber special case); weak-key retry loop and algorithm-dependent truncation rules can cause subtle interop issues.
- **Study notes:** `encode_md_value` enforces DSA/ECDSA hash-size policy and is central to signature compatibility checks.

### `sources/security/gnupg/g10/sig-check.c`
- **Purpose:** Signature verification engine for message signatures and keyblock signatures (UID/subkey/revocation/backsig).
- **Important symbols/config:** `check_signature`, `check_key_signature2`, `check_signature_over_key_or_uid`, `check_revocation_keys`, `check_backsig`; cache stats via `sig_check_dump_stats`; compliance and weak-digest policy flags.
- **Dependencies:** key lookup/merge, hash construction, MPI encoding (`encode_md_value`), pubkey verify backend, status emission.
- **Integration role:** Main trust/validity gate for OpenPGP signatures, including metadata time checks, usage checks, cross-cert enforcement, and designated revoker logic.
- **Risks/edge cases:** many policy toggles (`allow_weak_digest_algos`, `require_cross_cert`, time-conflict ignores), recursion guard in designated revoker path, and cache semantics that may not capture all context.
- **Study notes:** Distinguish “cryptographic validity” vs “metadata/policy validity”; both are enforced in layered functions.

### `sources/security/gnupg/g10/sign.c`
- **Purpose:** End-to-end signing pipelines (detached/inline/clearsign/sign+encrypt/symmetric-sign) and key/certification signature creation helpers.
- **Important symbols/config:** `sign_file`, `clearsign_file`, `sign_symencrypt_file`, `make_keysig_packet`, `update_keysig_packet`, `do_sign`, `hash_for`, `write_signature_packets`; extensive behavior via `opt.*` flags (digest/compliance/armor/textmode/compression/etc.).
- **Dependencies:** key selection (`build_sk_list`/pk list), hashing/filter chain (`iobuf` filters), agent signing (`agent_pksign`), notation/policy subpacket builders.
- **Integration role:** High-level signing orchestrator across CLI/server workflows; bridges UI/options, packet construction, and crypto agent.
- **Risks/edge cases:** very broad feature matrix (v4/v5 sigs, per-algo digest constraints, multi-file detached mode, compression/encryption ordering, key-block subpacket inclusion); policy/compliance failures can be late in flow.
- **Study notes:** `hash_sigversion_to_magic` and `hash_for` are foundational for interoperability and algorithm selection behavior.

### `sources/security/gnupg/g10/skclist.c`
- **Purpose:** Build/manage secret-key candidate lists for signing/decryption and enumerate secret keys from configured sources.
- **Important symbols:** `build_sk_list`, `enum_secret_keys`, `release_sk_list`, `random_is_faked`, `is_insecure`.
- **Dependencies:** keydb lookup, agent card/keygrip queries, option lists (`--default-key`, `--try-secret-key`), optional LDAP fallback for card keys.
- **Integration role:** Key-selection front-end used by signing/decryption modules; enforces key usability and policy checks before crypto operations.
- **Risks/edge cases:** duplicate/ambiguous key specs, RNG-faked mode rejection unless key is explicitly marked insecure, complex enumeration state machine and mixed key sources (default/list/card/full scan).
- **Study notes:** `enum_secret_keys` lifecycle contract (`context` init/iterate/final free call) is easy to misuse.

### `sources/security/gnupg/g10/t-keydb-get-keyblock.c`
- **Purpose:** Regression test for `keydb_get_keyblock` behavior on a test keyring with modern+legacy keys.
- **Important symbols:** `do_test`; uses `keydb_add_resource`, `classify_user_id`, `keydb_search`, `keydb_get_keyblock`.
- **Dependencies:** test harness (`test.c`), keydb APIs, fixture file `t-keydb-get-keyblock.gpg`.
- **Integration role:** Validates keydb retrieval/search correctness for a specific fingerprint scenario.
- **Risks/edge cases:** narrow test scope; depends on fixture ordering/content assumptions.
- **Study notes:** Good anchor for understanding expected keydb lookup sequence and API usage pattern.

