# Research: sources/security/gnupg/g10/decrypt-data.c

Source group: `group-026454-37264e73ff76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/g10/call-keyboxd.c`
- **Purpose:** Key database adapter that routes `keydb_*` operations to `keyboxd` over Assuan when `opt.use_keyboxd` is enabled, while preserving legacy `internal_keydb_*` fallback.
- **Important symbols/configuration:** `struct keyboxd_local_s`, global `in_transaction`, `create_new_context`, `open_context`, `keydb_search`, `search_status_cb`, `keydb_insert_keyblock`, `keydb_update_keyblock`, `keydb_delete_keyblock`.
- **Dependencies:** Assuan (`assuan_transact`, `assuan_release`), keybox client helpers (`kbx_client_data_*`), key parsing (`keydb_parse_keyblock`), global options (`opt.*`).
- **Integration role:** Core bridge between GnuPG key lookup/update APIs and the external key storage daemon; manages per-`ctrl` reusable daemon sessions and search cursor semantics.
- **Risks:** Global `in_transaction` is process-wide and not per-context; session reuse without explicit locking relies on list retry pattern; search state coupling (`NEXT`) can surprise callers expecting mutable query behavior between calls.
- **Study notes:** Compare with legacy `keydb.c` to understand semantic differences (single-use `search_result`, reset behavior, subkey/UID index mapping tweaks from `PUBKEY_INFO`).

## `sources/security/gnupg/g10/card-util.c`
- **Purpose:** Interactive OpenPGP smartcard utility layer for card status, PIN ops, key generation/import, key attributes, card data fields, KDF/UIF setup, factory reset, and menu command dispatch.
- **Important symbols/configuration:** `change_pin`, `current_card_status`, `card_edit`, `generate_card_keys`, `card_store_subkey`, `factory_reset`, `kdf_setup`, `uif`, command table `cmds[]`.
- **Dependencies:** `call-agent` smartcard APIs (`agent_scd_*`, `agent_keytocard`), keyserver fetch/import, tty/cpr prompt stack, keydb/public key lookup for card key linkage.
- **Integration role:** User-facing card admin/control surface used by `--card-status`, `--card-edit`, and card-related key workflows.
- **Risks:** Highly stateful and interactive; privileged commands gated by menu/admin mode but still operator-error prone (`factory-reset` destructive APDU flow); strict input validation (ASCII-only names) may reject legitimate Unicode cardholder data.
- **Study notes:** Split mentally into modules: display formatting, card attribute mutation, key operations, low-level APDU/reset, and REPL parser; many operations depend on card capabilities flags (`extcap.*`, `is_v2`).

## `sources/security/gnupg/g10/cipher-aead.c`
- **Purpose:** Encryption iobuf filter for OpenPGP AEAD packet output (OCB/EAX), including chunked encryption, per-chunk AD/nonce derivation, and tag emission.
- **Important symbols/configuration:** `cipher_filter_aead`, `set_nonce_and_ad`, `write_header`, `do_flush`, `do_free`, `write_final_chunk`, `AEAD_ENC_BUFFER_SIZE`, `opt.chunk_size`.
- **Dependencies:** libgcrypt AEAD APIs, packet builder for `PKT_ENCRYPTED_AEAD`, iobuf filter framework.
- **Integration role:** Selected by encryption paths when `DEK.use_aead` is set; produces wire format consumed by AEAD decrypt path.
- **Risks:** Complex buffering/chunk-boundary logic; correctness depends on strict tag order and `gcry_cipher_final` sequencing; performance fast-path branches increase maintenance complexity.
- **Study notes:** Read alongside `decrypt-data.c` AEAD underflow/checktag path to verify nonce/AD symmetry and final-chunk handling.

## `sources/security/gnupg/g10/cipher-cfb.c`
- **Purpose:** Legacy CFB encryption filter for OpenPGP encrypted data packets, with optional MDC integrity trailer support.
- **Important symbols/configuration:** `cipher_filter_cfb`, `write_header`, MDC hash lifecycle (`cfx->mdc_hash`), short-block warning (`short_blklen_warn`).
- **Dependencies:** libgcrypt CFB + hash APIs, packet builder (`PKT_ENCRYPTED`/`PKT_ENCRYPTED_MDC`), status output.
- **Integration role:** Default non-AEAD encryption engine; still critical for backward compatibility.
- **Risks:** Non-MDC mode still possible (danger warning only); blocksize<16 warning is heuristic and only logs after large volume.
- **Study notes:** Understand old-format prefix handling and MDC trailer encryption (`0xD3 0x14` + SHA1 digest).

## `sources/security/gnupg/g10/compress-bz2.c`
- **Purpose:** bzip2-based iobuf compression/decompression filter implementation.
- **Important symbols/configuration:** `compress_filter_bz2`, `init_compress`, `do_compress`, `init_uncompress`, `do_uncompress`, `opt.bz2_compress_level`, `opt.bz2_decompress_lowmem`.
- **Dependencies:** `bzlib` (`BZ2_bzCompress*`, `BZ2_bzDecompress*`), packet layer for `PKT_COMPRESSED`.
- **Integration role:** Optional compressor backend when `COMPRESS_ALGO_BZIP2` is selected.
- **Risks:** Fatal-exit behavior (`g10_exit(2)`) on library errors; mirrored logic with `compress.c` risks drift if fixes are not dual-applied.
- **Study notes:** EOF/error interpretation is subtle (`BZ_PARAM_ERROR` treatment and explicit unexpected-EOF detection).

## `sources/security/gnupg/g10/compress.c`
- **Purpose:** ZIP/ZLIB compression filter backend plus shared compressed-packet handling helpers.
- **Important symbols/configuration:** `compress_filter` (zlib path), `handle_compressed`, `push_compress_filter2`, `release_context`.
- **Dependencies:** zlib (when `HAVE_ZIP`), iobuf filter stack, packet parser/emitter.
- **Integration role:** Central compression dispatch for decrypt and encrypt pipelines; chooses ZIP/ZLIB/BZIP2/no-compression.
- **Risks:** Algorithm-specific hacks (`algo1hack` for raw deflate) are easy to regress; mixed compile-time feature gates can change runtime behavior across builds.
- **Study notes:** Compare control-flow parity with `compress-bz2.c`; important for packet boundary behavior.

## `sources/security/gnupg/g10/cpr.c`
- **Purpose:** Status channel writer + command-fd prompt/response subsystem used by interactive and machine-controlled modes.
- **Important symbols/configuration:** `set_status_fd`, `write_status_*` family, `status_currently_allowed`, `do_get_from_fd`, `cpr_get*` helpers.
- **Dependencies:** estream, ttyio, global options (`opt.command_fd`, `opt.exit_on_status_write_error`), global control state (`glo_ctrl.in_auto_key_retrieve`).
- **Integration role:** Critical glue for frontend integrations (`[GNUPG:]` protocol) and non-TTY automation prompts.
- **Risks:** Static globals (`statusfp`, failure-once flag) imply process-wide behavior; command-fd EOF emulation with repeated `CONTROL_D` is non-obvious and signal-based fallback can be fragile.
- **Study notes:** Track which status codes are suppressed during auto-key-retrieve to avoid protocol misinterpretation.

## `sources/security/gnupg/g10/dearmor.c`
- **Purpose:** File-level armor transform utilities: ASCII-armored to binary (`dearmor_file`) and binary to armor (`enarmor_file`).
- **Important symbols/configuration:** `new_armor_context`, `push_armor_filter`, `open_outfile`, `iobuf_copy`, security check `is_secured_file`.
- **Dependencies:** iobuf/armor filter infrastructure, status/logging utilities.
- **Integration role:** Implements `--dearmor` and corresponding armor packaging helper behavior.
- **Risks:** Straight stream-copy model; relies on filter correctness for malformed armor handling.
- **Study notes:** Good small entry point for understanding iobuf filter push/pop lifecycle.

## `sources/security/gnupg/g10/decrypt-data.c`
- **Purpose:** Core encrypted-data packet decryption engine for CFB, MDC-protected CFB, and AEAD; installs decode filters and verifies integrity/tags.
- **Important symbols/configuration:** `decrypt_data`, `decode_filter_context_s`, `aead_underflow`, `aead_set_nonce_and_ad`, `aead_checktag`, `mdc_decode_filter`, `decode_filter`.
- **Dependencies:** libgcrypt cipher/hash APIs, packet/iobuf framework, compliance checks, status output.
- **Integration role:** Main per-packet decryption worker called from higher-level packet processing.
- **Risks:** Complex holdback/EOF handling; partial vs fixed-length packet logic is delicate; auth/tag failure mapping to `GPG_ERR_BAD_SIGNATURE` affects caller semantics.
- **Study notes:** AEAD logic is tightly coupled with `cipher-aead.c` chunk format; verify mirrored AD construction and final-chunk validation.

## `sources/security/gnupg/g10/decrypt.c`
- **Purpose:** High-level decryption command orchestration for files/fds, including optional recipient-modification re-encryption flow.
- **Important symbols/configuration:** `decrypt_message`, `decrypt_message_fd`, `decrypt_messages`, `proc_encryption_packets`, `reencrypt_to_new_recipients`.
- **Dependencies:** armor/progress filters, iobuf IO, decryption packet processor, session key collection for modify-recipient mode.
- **Integration role:** CLI-facing entry points for decrypt operations and batch file list handling.
- **Risks:** Global option mutation (`opt.outfile` dummy setting) and mode-dependent control paths can be error-prone; modify-recipient path depends on successful DEK/session packet extraction.
- **Study notes:** Distinguish strict `decrypt_message` behavior (must begin encrypted message) from generic packet processing commands.

## `sources/security/gnupg/g10/dek.h`
- **Purpose:** Defines `DEK` session-key container used throughout encrypt/decrypt flows.
- **Important symbols/configuration:** `algo`, `keylen`, flags `algo_info_printed/use_aead/use_mdc/symmetric`, `key[32]`, `s2k_cacheid`.
- **Dependencies:** Used by packet encryption, SKESK handling, filter contexts.
- **Integration role:** Shared compact state object carrying negotiated cipher mode and session material.
- **Risks:** Bitfield packing assumptions and fixed key buffer size rely on current algorithm bounds.
- **Study notes:** Track ownership/lifetime carefully; many paths `xfree` this directly after filter teardown.

## `sources/security/gnupg/g10/delkey.c`
- **Purpose:** Public/secret key deletion workflows with user confirmation, secret-key checks, and subkey-only deletion support.
- **Important symbols/configuration:** `do_delete_key`, `delete_keys`, `classify_user_id`, `keydb_*`, `agent_delete_key`, `clear_ownertrusts`.
- **Dependencies:** keydb, trustdb, agent secret-key backend, cpr/tty prompting.
- **Integration role:** Implements `--delete-keys` / `--delete-secret-keys` behavior, including batch constraints and safety checks.
- **Risks:** Mixed interactive/batch semantics are nuanced; subkey deletion path mutates keyblock and signatures directly; secret deletion spans agent-managed key material and may partially fail.
- **Study notes:** `thiskeyonly` logic (primary vs subkey exact match) is central to avoiding unintended full-key deletion.

## `sources/security/gnupg/g10/distsigkey.gpg`
- **Purpose:** Binary OpenPGP key material file (distribution/release signing keys).
- **Important symbols/configuration:** Not source code; contains serialized OpenPGP packets and signatures.
- **Dependencies:** Consumed by tooling/processes that import/verify release keys.
- **Integration role:** Repository data artifact for trust/bootstrap workflows.
- **Risks:** Binary blobs are opaque in code review; provenance and update policy must be controlled externally.
- **Study notes:** Analyze with OpenPGP tooling (`gpg --list-packets`, fingerprint verification) rather than source reading.

## `sources/security/gnupg/g10/ecdh.c`
- **Purpose:** ECDH helper logic for KEK parameter defaults and RFC 6637 KDF parameter construction.
- **Important symbols/configuration:** `kek_params_table`, `pk_ecdh_default_params`, `ecc_build_kdf_params`.
- **Dependencies:** MPI opaque accessors, curve OID data in public key MPIs, fingerprint input.
- **Integration role:** Supports public-key encryption glue for ECDH recipients.
- **Risks:** Strict assumptions about opaque MPI layout and KDF spec (`03 01 hash symm`) can reject non-conforming/edge keys.
- **Study notes:** Fingerprint truncation to first 20 bytes for v5 keys is intentional per comments.

## `sources/security/gnupg/g10/encrypt.c`
- **Purpose:** Primary encryption driver for symmetric, public-key, mixed, streaming-filter, and recipient-rewrite workflows.
- **Important symbols/configuration:** `encrypt_crypt`, `encrypt_simple`, `create_dek_with_warnings`, `check_encryption_compliance`, `encrypt_seskey`, `use_aead`, `use_mdc`, `write_pubkey_enc_from_list`, `encrypt_filter`.
- **Dependencies:** key selection/preferences, compliance module, packet builders, cipher/compress/armor filters, keydb/trustdb integrations.
- **Integration role:** Central orchestrator that builds OpenPGP message structure (PKESK/SKESK + encrypted payload + optional compression/literal packet).
- **Risks:** Many option interactions (compliance, AEAD forcing, compression preference, throw-keyids) produce complex behavior matrix; errors in ordering can break interoperability.
- **Study notes:** Pair with `decrypt-data.c`/`decrypt.c` for end-to-end packet format symmetry; `encrypt_seskey` handles both v4 and v5 SKESK specifics.

## `sources/security/gnupg/g10/exec.c`
- **Purpose:** Minimal external program path setup helper.
- **Important symbols/configuration:** `set_exec_path`, `NO_EXEC` stub mode, `putenv("PATH=...")`.
- **Dependencies:** process environment, debug logging.
- **Integration role:** Utility used before invoking external helpers.
- **Risks:** Intentional environment string leak due to `putenv` lifetime semantics; repeated calls accumulate leaks.
- **Study notes:** Behavior is intentionally simple; no path sanitization here.

## `sources/security/gnupg/g10/exec.h`
- **Purpose:** Header declaration for external path setup utility.
- **Important symbols/configuration:** `int set_exec_path(const char *path);`
- **Dependencies:** Included by modules needing runtime PATH replacement before exec.
- **Integration role:** Small API boundary for `exec.c`.
- **Risks:** None beyond underlying `exec.c` behavior.
- **Study notes:** Keep in sync if return type/error conventions ever change.

