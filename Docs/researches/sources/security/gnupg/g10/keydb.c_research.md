# Research: sources/security/gnupg/g10/keydb.c

Source group: `group-026459-d119e0564904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/g10/keydb.c`

**Purpose**
- Dispatcher/adapter for GnuPG key database operations across legacy keyring (`.gpg`) and keybox (`.kbx`) backends in non-`keyboxd` mode.
- Owns resource registration, handle lifecycle, locking, search flow, keyblock parse/CRUD, and local performance caches.

**Important symbols and configuration**
- Global resource state: `all_resources`, `used_resources`, `primary_keydb`, `any_registered`, `active_handles`.
- Cache/state:
  - Negative key-id cache: `kid_not_found_cache[...]`, `kid_not_found_p`, `kid_not_found_insert`, `kid_not_found_flush`.
  - Per-handle keyblock cache: `keyblock_cache_clear`, cache states (`KEYBLOCK_CACHE_*`) on `keydb_handle_s`.
- Resource detection/creation:
  - `rt_from_file` infers type by file content/magic.
  - `maybe_create_keyring_or_box` creates missing DB file with locking, home-dir bootstrap, and `.kbx` header initialization.
  - `keydb_add_resource` parses URL schemes (`gnupg-ring:`, `gnupg-kbx:`), handles default `.gpg`↔`.kbx` migration heuristics and gpgv fallback behavior.
- Core API internals:
  - Handle lifecycle: `internal_keydb_init`, `internal_keydb_deinit`.
  - Locking: `lock_all`, `unlock_all`, `keydb_lock`.
  - Search/read: `internal_keydb_search_reset`, `internal_keydb_search`, `internal_keydb_get_keyblock`.
  - Write ops: `internal_keydb_update_keyblock`, `internal_keydb_insert_keyblock`, `internal_keydb_delete_keyblock`.
- Diagnostics/stats: `keydb_stats`, `kid_not_found_stats`, `keydb_dump_stats`.

**Dependencies**
- Internal modules: `keyring.*`, `../kbx/keybox.*`, packet parsing/building (`packet.h`, `build_keyblock_image`), options and homedir setup (`options.h`, `main.h`, `comopt.h`).
- Common runtime/services: locks (`dotlock_*`), iobuf/estream I/O, logging/status output, path/security checks, error model (`gpg_error_t` family).

**Integration role**
- Sits between high-level key lookup/update code (e.g., `getkey.c` through `keydb_*` API) and storage backends.
- Maintains backend-agnostic behavior: unified search descriptors, consistent locking expectations, and keyblock object conversion.
- Implements compatibility/migration behavior for mixed legacy deployments (`pubring.gpg` vs `pubring.kbx`, gpgv default handling).

**Risks / sharp edges**
- Lock ordering risk is explicitly documented in `lock_all` (possible deadlock with multiple resources ordered differently across processes).
- Cache consistency is coarse: write/update/delete flush whole negative cache; misuse of `no_caching` in iteration-heavy paths can cause stale/looping behavior.
- Filename/type heuristics are subtle; extension switching and default rules can surprise operators during mixed-version upgrades.
- Parsing tolerates some malformed packets (`UNKNOWN_PACKET`, some invalid packets skipped), but hard-fails on keyblock structural violations.
- Race windows are mitigated but not fully eliminable (temporary-file checks around concurrent keyring updates).

**Study notes**
- Track non-`keyboxd` split points: many `internal_*` functions are explicitly “diverts to here”.
- For performance understanding, focus on two caches: long-KID negative cache and fingerprint-based keybox result cache.
- For correctness debugging, inspect transitions of `hd->current`, `hd->found`, `hd->saved_found`, `hd->is_reset`, and lock flags.

---

## `sources/security/gnupg/g10/keydb.h`

**Purpose**
- Public internal header for GnuPG `g10` key database and key-selection ecosystem.
- Defines shared types/macros and declares APIs spanning keydb access, key lookup, key lists, keyid/fingerprint helpers, and keyblock node manipulation.

**Important symbols and configuration**
- Signature-class helpers: `IS_CERT`, `IS_UID_SIG`, `IS_SUBKEY_REV`, etc. (central policy macros used across trust/validation code).
- Keyblock node model: `struct kbnode_struct` with local processing flags/tag/private flags (`is_deleted_kbnode`, `is_cloned_kbnode`).
- Recipient/key list flags: `PK_LIST_ENCRYPT_TO`, `PK_LIST_HIDDEN`, `PK_LIST_CONFIG`, `PK_LIST_FROM_FILE`, plus `PK_LIST_SHIFT`.
- Key origin enum: `KEYORG_*` (keyserver/WKD/DANE/file/self provenance).
- Keydb resource flags: `KEYDB_RESOURCE_FLAG_PRIMARY`, `DEFAULT`, `READONLY`, `GPGVDEF`.
- Search helpers exposed from keydb: `keydb_search_*`, `keydb_add_resource`, `keydb_disable_caching`, writable-resource and cache-rebuild helpers.

**Dependencies**
- Pulls in common types/util and packet definitions (`types.h`, `util.h`, `packet.h`).
- Declares cross-module contracts with `call-keyboxd.c`, `keydb.c`, `pkclist.c`, `skclist.c`, `getkey.c`, `keyid.c`, `kbnode.c`.

**Integration role**
- Acts as the contract hub binding storage (`keydb`), lookup (`getkey`), trust/signature selection (`pkclist`/`skclist`), and packet/key identity utilities.
- Enables both direct keydb callers and higher-level identity resolution flows to share consistent data structures (`kbnode_t`, `KEYDB_SEARCH_DESC`, keyid/fpr routines).

**Risks / sharp edges**
- Header is broad and tightly coupled; changes can ripple widely across `g10`.
- Several interfaces are marked deprecated or nuanced by comments (e.g., `PK_LIST` typedef, caching behavior expectations).
- Many helpers assume strict packet/key invariants; misuse of flags/modes can produce subtle logic bugs rather than compile-time failures.

**Study notes**
- Treat this file as an API index: start here, then jump to implementation units (`keydb.c`, `getkey.c`, `keyid.c`).
- Pay attention to mode/flag semantics in comments; they encode operational behavior not obvious from signatures alone.
- For onboarding, map three layers: key storage (`keydb_*`), key discovery (`getkey_*`), key identity formatting/derivation (`keyid.*`).

