# Research: sources/security/gnupg/g10/keyserver-internal.h

Source group: `group-026462-5845e2e5e065`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/g10/keylist.c`
- **Purpose:** Implements OpenPGP key listing/reporting for public/secret keys in human, colon, and reduced formats; also handles locate mode and many per-record display options.
- **Important symbols/config:**
  - `public_key_list`, `secret_key_list`, `list_all`, `list_one`, `locate_one`
  - `list_keyblock` dispatcher (`colon` vs normal vs `LIST_SHOW_ONLY_FPR_MBOX`)
  - `list_keyblock_print`, `list_keyblock_colon`, `print_key_line`, `print_fingerprint`
  - `parse_and_set_list_filter` + global `list_filter.selkey` (`--list-filter select=...`)
  - global `attrib_fp` + `set_attrib_fd`/`dump_attribs`
  - `keylist_context` counters for `--check-sigs`
- **Dependencies:** `keydb`/`getkey` lookup, `trustdb` validity, `call-agent` (secret presence/card serial), TOFU hooks, notation/subpacket parsing, compliance/screening (`screen_key_for_roca`), mail parsing/WKD hash helpers.
- **Integration role:** Primary output layer for `gpg --list-*`; consumes merged keyblocks and emits user-facing/status-protocol records used by scripts and tooling.
- **Risks:** Heavy global option/state coupling (`opt`, `list_filter`, `attrib_fp`), mixed output+validation side effects (trust checks during listing), very branchy format logic (regression-prone for machine parsers), signature-check path can be expensive and behavior varies by flags.
- **Study notes:** Trace `list_keyblock` paths first, then map option bits (`LIST_SHOW_*`, `opt.with_*`) to output fields; colon-mode field numbering in `list_keyblock_colon` is core for compatibility.

## `sources/security/gnupg/g10/keyring.c`
- **Purpose:** Low-level keyring file backend: register resources, lock/unlock, search packets, read keyblocks, and perform insert/update/delete via rewrite-and-rename.
- **Important symbols/config:**
  - `struct keyring_resource`, `struct keyring_handle`
  - lifecycle: `keyring_register_filename`, `keyring_new`, `keyring_release`
  - search/read: `keyring_search`, `keyring_get_keyblock`, `prepare_search`
  - mutation: `keyring_insert_keyblock`, `keyring_update_keyblock`, `keyring_delete_keyblock`, `do_copy`
  - locking: `keyring_lock` (`dotlock_*`)
  - cache: `key_present_hash_*`, `key_present_hash_ready`, `did_full_scan`
- **Dependencies:** packet parser (`search_packet`, `parse_packet`), iobuf I/O and cache invalidation, keybox temp-name helpers, filesystem ops (`rename`, `chmod`, `umask`), signature checking for cache rebuild.
- **Integration role:** Storage engine used by keydb for legacy/plain keyring files; supplies keyblock retrieval and durable updates.
- **Risks:** Global mutable state (`kr_resources`, `active_handles`, key-present hash) is non-reentrant/thread-sensitive; updates rewrite full files (atomicity depends on rename path); concurrent writers can invalidate assumptions (code explicitly avoids offset trust); word-search path is flagged in-code as problematic.
- **Study notes:** Follow `keyring_search` state machine + `found` offsets, then `do_copy` transactional flow (`tmp`/`bak`/rename) for durability behavior.

## `sources/security/gnupg/g10/keyring.h`
- **Purpose:** Public interface for keyring backend operations.
- **Important symbols/config:** Opaque `KEYRING_HANDLE`; APIs for registration, locking, search/reset, CRUD, keyblock fetch, cache rebuild.
- **Dependencies:** `KBNODE`, `KEYDB_SEARCH_DESC`, `ctrl_t` types from keydb/common headers.
- **Integration role:** Contract layer between keydb/higher-level logic and `keyring.c` implementation.
- **Risks:** API is stateful (search position + found-state push/pop), so misuse order can cause subtle errors.
- **Study notes:** Read alongside `keyring.c` to understand required call sequencing (`search` -> `get_keyblock` -> optional update/delete).

## `sources/security/gnupg/g10/keyserver-internal.h`
- **Purpose:** Internal keyserver subsystem declarations and import flag definitions.
- **Important symbols/config:** `KEYSERVER_IMPORT_FLAG_*` bit flags; prototypes for URI parsing/matching, import/export/search/refresh/fetch, CERT/WKD/NTDS helpers.
- **Dependencies:** `ctrl_t`, `strlist_t`, packet/key types, iobuf/types headers.
- **Integration role:** Shared internal contract for keyserver workflow implemented mainly in `keyserver.c` and dirmngr call paths.
- **Risks:** Flag combinations materially change import semantics (e.g., LDAP-only, only-fingerprint, update-before-send).
- **Study notes:** Keep this header as the map for which entry point is used by each CLI feature (`--recv-keys`, `--search-keys`, refresh, WKD, etc.).

## `sources/security/gnupg/g10/keyserver.c`
- **Purpose:** Implements generic keyserver operations (import/export/search/refresh/fetch), delegating transport to dirmngr and handling local parsing/import policy.
- **Important symbols/config:**
  - option parsing: `parse_keyserver_options`, `keyserver_opts`, `max_cert_size`
  - URI/spec utilities: `parse_keyserver_uri`, `parse_preferred_keyserver`, `keyserver_match`
  - retrieval pipeline: `keyserver_get` -> `keyserver_get_chunk` -> `import_keys_es_stream`
  - screening: `keyserver_retrieval_screener` (matches fetched key material against requested IDs/FPR)
  - search UI/parser: `search_line_handler`, `parse_keyrec`, `show_prompt`
  - upload: `keyserver_put` (with optional update-before-send behavior)
- **Dependencies:** dirmngr interface (`gpg_dirmngr_ks_*`, DNS/WKD calls), import/export subsystem, key classification/keydb descriptors, trustdb update hook.
- **Integration role:** Network-facing key discovery/distribution layer for `gpg` commands, while enforcing local import/export policy knobs.
- **Risks:** Interactive search parsing uses static parser state (`parse_keyrec`) and is not reentrant; behavior is highly option-driven (can silently skip/import differently); chunked retrieval and partial errors (`NO_DATA`) require careful caller expectations.
- **Study notes:** Best path to understand behavior is `keyserver_import` + `keyserver_get_chunk` (pattern encoding, chunking, source-sensitive import options, screener enforcement).

## `sources/security/gnupg/g10/main.h`
- **Purpose:** Central `g10` umbrella header: defaults, shared structs, and cross-module function declarations.
- **Important symbols/config:**
  - crypto defaults: `DEFAULT_CIPHER_ALGO`, `DEFAULT_DIGEST_ALGO`, `DEFAULT_COMPRESS_ALGO`, `S2K_DIGEST_ALGO`
  - shared structs: `encrypt_filter_context_t`, `groupitem`, `weakhash`, `impex_filter_parm_s`
  - extensive prototypes spanning signing, import/export, keylist, keygen, verify, decrypt, card ops.
- **Dependencies:** Pulls in keydb/keyedit/common core types; effectively a hub header.
- **Integration role:** Cross-module linkage surface for most of `g10`; many files (including above) rely on these declarations.
- **Risks:** Very broad coupling; changes here have large compile-time and behavioral blast radius.
- **Study notes:** Use as a navigation index; when tracing a flow (e.g., keyserver import/listing), jump from here to specific module implementations.

