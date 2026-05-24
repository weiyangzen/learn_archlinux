# Research: sources/security/gnupg/g10/t-keydb-get-keyblock.gpg

Source group: `group-026466-7cd7a94361b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/g10/t-keydb-get-keyblock.gpg`
- **Purpose**: Binary OpenPGP test fixture used by keydb tests (not source code).
- **Important contents/symbols**: Contains armored/binary packet material with visible UID/signature strings (e.g., Werner Koch identities), likely multiple cert/signature packets.
- **Dependencies/integration**: Consumed indirectly via keybox/keyring tests that need realistic keyblocks.
- **Risks**: Opaque binary fixture; hard to audit changes by diff. Fixture drift can silently change test behavior.
- **Study notes**: Inspect with `gpg --list-packets` / `pgpdump` when behavior changes.

### `sources/security/gnupg/g10/t-keydb-keyring.kbx`
- **Purpose**: Binary keybox (`.kbx`) fixture for keydb tests.
- **Important contents/symbols**: Keybox header plus embedded key material (includes fingerprints/UID fragments visible in binary).
- **Dependencies/integration**: Opened by `keydb_add_resource` in `t-keydb.c`.
- **Risks**: Format/version coupling to KBX parser; binary update can break tests non-obviously.
- **Study notes**: Use keybox tools / `gpg --list-keys --keyring` targeting this file for validation.

### `sources/security/gnupg/g10/t-keydb.c`
- **Purpose**: Regression test for keydb handle/cache consistency when reading different keys.
- **Important symbols/config**:
  - `do_test(...)`
  - `keydb_add_resource`, `keydb_new`, `keydb_search`, `keydb_get_keyblock`
  - `TEST_P("cache consistency", strcmp(uid1, uid2) != 0)`
- **Dependencies**: `test.c` harness, `keydb.h`, KBX fixture file.
- **Integration role**: Ensures two handles return distinct keyblocks/UIDs and don’t cross-contaminate cache state.
- **Risks**:
  - Second `classify_user_id` call does **not** assign `rc` before checking it (likely test bug/typo).
  - Depends on fixture fingerprints being stable.
- **Study notes**: Trace `KEYDB_HANDLE` internals and cache layers to understand the regression target.

### `sources/security/gnupg/g10/t-keyid.c`
- **Purpose**: Unit test for `compare_pubkey_string` parsing/comparison logic.
- **Important symbols/config**:
  - Table-driven tests `t[]` in `test_compare_pubkey_string`.
  - CLI flags: `--verbose`, `--debug`.
  - Uses `LEAN_T_SUPPORT`.
- **Dependencies**: `gpg.h`, `keydb.h`, `../common/t-support.h`, function under test from core key code.
- **Integration role**: Validates policy expression parsing (`>`, `>=`, aliases, whitespace/comma handling) across RSA/ECC names.
- **Risks**: Strongly tied to algorithm naming normalization rules; future algorithm strings may require table expansion.
- **Study notes**: Good entry point for pubkey capability policy grammar.

### `sources/security/gnupg/g10/t-rmd160.c`
- **Purpose**: RIPEMD-160 known-answer test vectors.
- **Important symbols/config**:
  - `run_test()`, `testtbl[]` vectors, `rmd160_hash_buffer`.
- **Dependencies**: `rmd160.h`.
- **Integration role**: Crypto primitive correctness guard.
- **Risks**: Uses immediate `exit(1)` on first mismatch; less diagnostic detail than grouped harness.
- **Study notes**: Compare vectors against external RIPEMD-160 references if porting.

### `sources/security/gnupg/g10/t-stutter-data.asc`
- **Purpose**: Binary ciphertext fixture for stutter/padding-oracle simulation test.
- **Dependencies/integration**: Default input for `t-stutter.c` when no file/key arguments supplied.
- **Risks**: Opaque fixture; difficult to review.
- **Study notes**: Re-generate per comments in `t-stutter.c` if cipher/packet assumptions change.

### `sources/security/gnupg/g10/t-stutter.c`
- **Purpose**: Security regression test modeling the “stutter” CFB oracle attack against OpenPGP encrypted packets.
- **Important symbols/config**:
  - Core helpers: `oracle`, `oracle_test`, `parse_session_key`, `block_offset`, `block`.
  - Global state: `DEK dek`, `blocksize`, `sync`, `msg/msg_plaintext/msg_cfb`.
  - Supports `PKT_ENCRYPTED` and `PKT_ENCRYPTED_MDC` packet parsing differences.
- **Dependencies**: `gpg.h`, cipher APIs (`openpgp_cipher_open`, `gcry_cipher_*`), packet constants, test harness.
- **Integration role**: Exercises low-level packet decryption behavior and quick-check oracle detectability assumptions.
- **Risks**:
  - Heavy reliance on packet layout assumptions and small-message fixture shape.
  - Brute-force loops (`2^16` probes per stage) can be slow/noisy.
- **Study notes**: Read alongside RFC4880 CFB quick-check and the cited paper to follow math.

### `sources/security/gnupg/g10/tdbdump.c`
- **Purpose**: Trustdb utility routines: dump trustdb and import/export ownertrust mappings.
- **Important symbols/config**:
  - `list_trustdb`, `export_ownertrust`, `import_ownertrust`, `write_record`.
  - Parses `FPR:TRUST:` lines; supports stdin and file import.
- **Dependencies**: `tdbio.*`, `trustdb.h`, `keydb.h`, `options.h`, I/O/status/util layers.
- **Integration role**: Operational tooling for trust state backup/restore and diagnostics.
- **Risks**:
  - Parsing is strict and line-length bounded.
  - Comment notes possible ambiguity around fingerprint-length handling vs stored 20-byte trustdb fpr.
- **Study notes**: Follow `tdbio_search_trust_byfpr` and `revalidation_mark` paths for full trust refresh behavior.

### `sources/security/gnupg/g10/tdbio.c`
- **Purpose**: Core trustdb storage engine (record I/O, cache, hashing, locking, allocation, sync).
- **Important symbols/config**:
  - Locking: `take_write_lock`, `release_write_lock`, `dotlock`.
  - Cache: `cache_list`, `put_record_into_cache`, `tdbio_sync`.
  - Record ops: `tdbio_read_record`, `tdbio_write_record`, `tdbio_delete_record`, `tdbio_new_recnum`.
  - Lookup/update hash tables: `lookup_hashtable`, `upd_hashtable`, `drop_from_hashtable`.
  - DB bootstrap: `tdbio_set_dbname`, `create_version_record`, `create_hashtable`.
- **Dependencies**: `tdbio.h` record format, trustdb/keydb/global options/util/i18n, file I/O.
- **Integration role**: Persistence backbone for trust model state and trust lookups.
- **Risks**:
  - Complex mutable cache + lock interactions.
  - Transaction code exists but disabled (`#if 0`), so semantics depend on immediate sync discipline.
  - Record-format coupling is strict; corruption handling escalates to fatal exits.
- **Study notes**: Start from `tdbio_read_record` format decoder, then hash update/search flow.

### `sources/security/gnupg/g10/tdbio.h`
- **Purpose**: Trustdb record schema and API declarations.
- **Important symbols/config**:
  - `TRUST_RECORD_LEN` (40 bytes), rectype constants (`RECTYPE_*`).
  - `TRUSTREC` union layout for version/hash/list/trust/valid/free records.
  - Public API prototypes (`tdbio_*`).
- **Dependencies**: consumed by `tdbio.c`, trustdb tooling.
- **Integration role**: Contract for on-disk record encoding/decoding and trustdb manipulation.
- **Risks**: Any macro/layout change is on-disk format-sensitive.
- **Study notes**: Keep this synced with read/write logic in `tdbio.c`.

### `sources/security/gnupg/g10/test-stubs.c`
- **Purpose**: Test-only link stubs replacing large runtime subsystems (trustdb, keyserver, agent, locks, etc.).
- **Important symbols/config**:
  - `g10_exit`, many `keyserver_*`, `agent_*`, trust-query stubs.
  - Dotlock stubs make locking no-op.
- **Dependencies**: Included by tests to satisfy linker without full runtime.
- **Integration role**: Isolates unit tests from network/agent/trust DB side effects.
- **Risks**:
  - Behavior may diverge from production semantics (especially trust/locking).
  - Can mask integration bugs if overused.
- **Study notes**: Check which tests link this file before trusting behavior assumptions.

### `sources/security/gnupg/g10/test.c`
- **Purpose**: Shared minimal unit-test framework for many g10 tests.
- **Important symbols/config**:
  - Macros: `TEST_GROUP`, `TEST`, `TEST_P`, `ASSERT`, `ABORT`.
  - Globals for counts/failure tracking; `verbose` via env var.
  - Helpers: `prepend_srcdir`, `test_free`, `exit_tests`.
- **Dependencies**: basic libc + `gpg.h`.
- **Integration role**: Standardizes pass/fail accounting and source-dir fixture lookup.
- **Risks**: Macro-heavy style can hide control flow; global mutable counters.
- **Study notes**: Understand this first when reading `t-*` tests.

### `sources/security/gnupg/g10/textfilter.c`
- **Purpose**: Canonical text filtering for cleartext signatures and textmode hashing.
- **Important symbols/config**:
  - `text_filter` (`IOBUFCTRL_UNDERFLOW/FREE/DESC` dispatcher).
  - `standard(...)` line canonicalization and trailing whitespace handling.
  - `copy_clearsig_text(...)` clear-signed output escaping (`- ` and optional `From `).
  - `MAX_LINELEN`, `opt.rfc2440_text` behavior switch.
- **Dependencies**: `iobuf`, `gcry_md_*`, options/status/util layers.
- **Integration role**: Ensures signature canonicalization compatibility across platforms and historical RFC interpretation differences.
- **Risks**:
  - Canonicalization policy toggles (`rfc2440` vs later behavior) can affect signature interoperability.
  - Long-line truncation warnings indicate potential data handling edge cases.
- **Study notes**: Compare against RFC 4880 textmode rules and historical compatibility comments in file.

