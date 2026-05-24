# Research: sources/security/gnupg/g10/keygen.c

Source group: `group-026461-ec5e6f8fa127`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/g10/keygen.c`

- **Purpose:** Central key-generation engine for GnuPG OpenPGP keys and subkeys. It handles interactive dialogs, batch parameter files, unattended quick generation, card-backed keys, and writing resulting keyblocks/signatures.
- **Important symbols/configuration:**
  - Defaults: `DEFAULT_STD_KEY_PARAM`, `FUTURE_STD_KEY_PARAM`, `PQC_STD_KEY_PARAM`, `default_expiration_interval`.
  - Policy flags: `KEYGEN_FLAG_NO_PROTECTION`, `KEYGEN_FLAG_TRANSIENT_KEY`, `KEYGEN_FLAG_CREATE_V5_KEY`.
  - Parameter model: `enum para_name`, linked-list `struct para_data_s`, parsed by `read_parameter_file`, consumed by `proc_parameter_file`.
  - Core orchestration: `do_generate_keypair`, `generate_keypair`, `quick_generate_keypair`, `generate_subkeypair`, `generate_card_subkeypair`.
  - Algorithm pipelines: `do_create`, `common_gen`, `gen_rsa`, `gen_dsa`, `gen_elg`, `gen_ecc`, `gen_kyber`, `do_create_from_keygrip`.
  - Signature/subpacket composition: `write_selfsigs`, `write_keybinding`, `write_direct_sig`, `make_backsig`, `keygen_add_*` helpers for prefs/features/flags/notations/revokers.
  - Parameter-string parser: `parse_key_parameter_string` and `parse_key_parameter_part` (supports defaults, card keys, ECC/Kyber/PQC variants, usage flags, key version forcing).
- **Dependencies:**
  - Heavy use of gpg-agent/scdaemon APIs: `agent_genkey`, `agent_readkey`, `agent_scd_*`, `agent_passwd`, `agent_crosslink_keys`.
  - Packet/keyblock/signature internals: `make_keysig_packet`, `build_sig_subpkt`, `keydb_*`, `append_adsk_to_key`, `gen_standard_revoke`.
  - Libgcrypt S-expression/MPI handling for key material extraction (`ecckey_from_sexp`, `key_from_sexp`).
- **Integration role:** Bridges UX and cryptographic backend. It converts user/batch intent into OpenPGP packets, inserts into keyrings, sets trust/revocation artifacts, and optionally uploads new keys (`auto_key_upload`).
- **Risks and sharp edges:**
  - Large stateful flow with many mode branches (interactive/batch/card/unattended), easy to regress.
  - Global mutable preference caches (`sym_prefs`, `hash_prefs`, etc.) are process-global and not thread-safe.
  - Silent normalization/coercion (key size rounding, usage correction, forced v5 for Ed448/X448/Kyber/PQC) can surprise callers.
  - Card timestamp handling is correctness-critical for fingerprint consistency; subtle if mixed with host-generated timestamps.
  - Mixed legacy/new algorithms and compliance gates (`CO_DE_VS`) create complex policy paths that need targeted tests.
- **Study notes:**
  - Best reading path: `generate_keypair`/`quick_generate_keypair` -> `proc_parameter_file` -> `do_generate_keypair` -> `do_create`/`do_create_from_keygrip`.
  - For parser behavior, focus on `parse_key_parameter_string` + `parse_algo_usage_expire`.
  - For signature metadata behavior, trace `keygen_add_std_prefs` and related `add_feature_*`/`add_keyserver_modify`.

## `sources/security/gnupg/g10/keyid.c`

- **Purpose:** Key identity utility layer: key IDs, fingerprints (v4/v5), keygrips, algorithm-name formatting/comparison, and date/usage display helpers.
- **Important symbols/configuration:**
  - Algorithm rendering: `pubkey_letter`, `pubkey_string`, `compare_pubkey_string`.
  - Fingerprint/keyid core: `do_hash_public_key`, `hash_public_key`, `compute_fingerprint`, `keyid_from_pk`, `keyid_from_fingerprint`, `fingerprint_from_pk`, `v5_fingerprint_from_pk`.
  - Trustdb compatibility: `fpr20_from_fpr`, `fpr20_from_pk`.
  - Keygrip computation/export: `keygrip_from_pk`, `hexkeygrip_from_pk`, `ecdh_param_str_from_pk`.
  - Presentation helpers: `format_keyid`, `keystr*`, `format_hexfingerprint`, `datestr_*`, `expirestr_*`, `usagestr_from_pk`.
- **Dependencies:**
  - Libgcrypt hash/MPI/S-expression APIs for canonical public-key hashing and keygrip derivation.
  - OpenPGP OID mapping helpers (`openpgp_oid_to_str`, `openpgp_oid_to_curve`, `openpgp_oid_is_cv25519`).
  - `options` globals affect output format (`legacy_list_mode`, keyid format, full timestrings).
- **Integration role:** Shared utility backbone used by key generation, listing, logging, key lookup, trustdb record encoding, and card/agent interfacing via keygrips.
- **Risks and sharp edges:**
  - Many APIs return pointers to static buffers (`keystr`, date formatters, usage string), not reentrant/thread-safe.
  - Fingerprint/keyid semantics differ across v4/v5 and are intentionally asymmetric in places (for example v5 keyid from first 8 bytes).
  - `keyid_from_fingerprint` may trigger DB lookup for non-20/32-byte fingerprints (legacy/v3 path), which can be surprising for callers expecting pure computation.
  - Kyber dual-algorithm handling relies on specific `pkey[]` layout and opaque MPI encoding assumptions.
- **Study notes:**
  - For correctness-sensitive work, start with `compute_fingerprint` and `do_hash_public_key` to understand packet-hash framing differences (`0x99` vs `0x9a`, v5 length rules).
  - For policy/filter features, examine `compare_pubkey_string` parsing rules and its condition operators.
  - For agent/card interoperability, pair `keygrip_from_pk` here with keygrip-based generation paths in `keygen.c`.

