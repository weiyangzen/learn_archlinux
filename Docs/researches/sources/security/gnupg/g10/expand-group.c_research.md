# Research: sources/security/gnupg/g10/expand-group.c

Source group: `group-026455-7d299cbae457`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/g10/expand-group.c`
- **Purpose**: Expands user-supplied recipient IDs against configured GnuPG groups (`opt.grouplist`) into concrete recipient strings.
- **Important symbols/config**:
- `expand_id(id, into, flags)`: case-insensitive group-name lookup (`strcasecmp`), appends all group members to `into`, propagates caller flags.
- `expand_group(input, prepend_input)`: one-pass expansion only (no recursive aliasing), skips entries marked `PK_LIST_FROM_FILE`.
- `prepend_input` controls whether original tokens are always preserved or only preserved when no group match exists.
- **Dependencies**:
- Global options state via `opt.grouplist` (`options.h`/`gpg.h`).
- String list helpers (`strlist_t`, `add_to_strlist`), keydb flags like `PK_LIST_FROM_FILE`.
- **Integration role**: Preprocessing step before key lookup/export/encryption recipient resolution; normalizes aliases into concrete lookup terms.
- **Risks**:
- No recursive expansion means nested aliases silently won’t resolve.
- Duplicate recipients can be introduced (no dedup here).
- Locale/case behavior relies on `strcasecmp`; may vary subtly across platforms/locales.
- **Study notes**:
- Behavior is intentionally loop-safe and simple.
- Flag propagation preserves metadata across expansion, important for downstream selection logic.

---

### `sources/security/gnupg/g10/export.c`
- **Purpose**: Core export pipeline for OpenPGP public/secret keys, secret-subkey stubs, revocation-only exports, DANE output, and SSH key export formats.
- **Important symbols/config**:
- Entry points: `export_pubkeys`, `export_seckeys`, `export_secsubkeys`, `export_pubkey_buffer`, `export_ssh_key`, `export_secret_ssh_key`.
- Export option parser: `parse_export_options` (`EXPORT_*` bitmask handling including `EXPORT_BACKUP`, `EXPORT_DANE_FORMAT`, clean/minimal modes).
- Export filters: globals `export_keep_uid`, `export_drop_subkey`, `export_select_filter`; parser `parse_and_set_export_filter`; stack ops `push_export_filters`/`pop_export_filters`.
- Main engine: `do_export` + `do_export_stream` + per-keyblock writers (`do_export_one_keyblock`, `do_export_revocs`).
- Secret material conversion paths:
- `secret_key_to_mode1003` (agent S-expression passthrough/protected form),
- `cleartext_secret_key_to_openpgp`,
- `transfer_format_to_openpgp`,
- `receive_seckey_from_agent`.
- Crypto/key checks: `match_curve_skey_pk`, `canon_pk_algo`, `exact_subkey_match_p`.
- DANE generation: `print_dane_records`.
- Status/statistics: `export_stats_t` and `print_status_exported`.
- **Dependencies**:
- Key database/search (`keydb_*`, `classify_user_id`, `KEYDB_SEARCH_DESC`).
- Packet serialization (`build_packet`, `build_packet_and_meta`, `kbnode` traversal/cleanup).
- Agent IPC (`agent_export_key`, `agent_get_keyinfo`, `agent_keywrap_key`, probe helpers).
- Libgcrypt S-expression/MPI/cipher/hash APIs.
- Cleanup/selection subsystems (`merge_keys_and_selfsig`, `clean_all_uids`, `clean_all_subkeys`, `recsel` expressions).
- Armor/iobuf/status layers.
- **Integration role**: Central bridge between keyring data model, agent-held secret key material, export policy/filtering, and output encodings (OpenPGP armored/binary, DANE, SSH).
- **Risks**:
- Complex branching for secret export and composite keys (ECC+Kyber dual-grip path) is error-prone.
- Heavy global state for export filters (not per-`ctrl`) can create coupling/reentrancy risk.
- Multiple key format conversions and algorithm-specific parameter checks are sensitive to subtle incompatibilities.
- Some SSH secret export paths are intentionally incomplete (`GPG_ERR_NOT_IMPLEMENTED` for RSA flow completion hints).
- Correct memory hygiene is critical due to many temporary secure buffers/MPIs/S-expressions.
- **Study notes**:
- Start reading from `do_export_stream` control flow, then drill into `do_export_one_keyblock`.
- Track where `commit_kbnode` is required after delete-marking filters.
- Pay special attention to mode1003 semantics and stub modes (`1001`, `1002`, `1003`) for secret exports.
- DANE mode forces clean/minimal behavior and reroutes output via temp buffer before TXT-like record emission.

---

### `sources/security/gnupg/g10/filter.h`
- **Purpose**: Declares filter context structures and filter APIs used by GnuPG’s iobuf processing pipeline (hashing, armor/dearmor, compression, ciphering, text canonicalization, progress).
- **Important symbols/config**:
- Context structs:
- `md_filter_context_t`, `armor_filter_context_t`, `compress_filter_context_t`,
- `cipher_filter_context_t` (CFB/AEAD state incl. chunking, MDC, counters),
- `text_filter_context_t`, `progress_filter_context_t`.
- Key APIs:
- Armor lifecycle (`new_armor_context`, `push_armor_filter`, `release_armor_context`).
- Compression push functions.
- Cipher filters (`cipher_filter_cfb`, `cipher_filter_aead`).
- Text and clear-sign helpers.
- Progress reporting helpers.
- **Dependencies**:
- Libgcrypt handles (`gcry_md_hd_t`, `gcry_cipher_hd_t`), DEK abstraction (`dek.h`), common type defs.
- **Integration role**: Shared contract layer that lets higher-level operations (encrypt/decrypt/sign/export/import) compose streaming transforms consistently.
- **Risks**:
- Many stateful fields must be zero-initialized correctly (notably `armor_filter_context_t` and cipher chunk counters).
- Refcounted contexts (`armor`, `progress`) require strict lifecycle discipline to avoid leaks/use-after-free.
- AEAD chunk accounting fields are subtle; misuse can corrupt packet framing.
- **Study notes**:
- Treat this header as pipeline-state schema; implementation behavior lives in `armor.c`, `cipher*.c`, `textfilter.c`, etc.
- Useful map for understanding how `iobuf` chains attach crypto and formatting transforms.

---

### `sources/security/gnupg/g10/free-packet.c`
- **Purpose**: Memory lifecycle and copy/compare helpers for packet structures (`PACKET`, keys, signatures, user IDs, encrypted/plaintext/compressed packet bodies).
- **Important symbols/config**:
- Free/release functions:
- `free_packet` dispatches by `pkttype`.
- Type-specific frees: `free_public_key`, `free_seckey_enc` (signature packet), `free_encrypted`, `free_plaintext`, `free_compressed`, etc.
- Partial-release helpers: `release_pubkey_enc_parts`, `release_public_key_parts`, `free_seskey_enc_list`.
- Copy helpers:
- `copy_public_key_basics`, `copy_public_key`, `copy_signature`, `copy_pubkey_enc_parts`, `copy_prefs`, `scopy_user_id`.
- Compare helpers:
- `cmp_public_keys`, `cmp_signatures`, `cmp_user_ids`.
- Safety helper `my_mpi_copy` handles opaque-MPI edge case with NULL opaque payload.
- **Dependencies**:
- Packet/key algo introspection (`pubkey_get_npkey/nskey/nsig/nenc`), MPI ops, iobuf skip reads, user-id/revocation parsing helpers.
- Parser context integration via `parse_packet_ctx_t` in `free_packet`.
- **Integration role**: Core ownership boundary layer for packet parsing/manipulation code; prevents leaks and preserves shallow/deep-copy semantics across keyring and packet operations.
- **Risks**:
- `free_packet` has nuanced parse-context behavior (`free_last_pkt`) that can break if callers misunderstand packet ownership.
- Shallow UID refcounting (`scopy_user_id`) requires strict ref discipline.
- Unknown/opaque algorithm parameter handling depends on correct `pubkey_get_*` returns and MPI flag semantics.
- Stream-backed packet frees consume remaining bytes; misuse timing could affect upstream stream state assumptions.
- **Study notes**:
- Read together with packet parser/creator code to understand ownership transfer points.
- The free/copy split between “parts” and whole objects is deliberate and reused by higher-level container structs.

