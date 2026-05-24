# Research: sources/security/gnupg/kbx/keyboxd.w32-manifest.in

Source group: `group-026471-ee9b70e77f22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/kbx/keybox-dump.c`
- **Purpose:** Debug/inspection utilities for KBX blobs and files: pretty-print blob internals, compute/verify checksums, gather stats, find duplicate raw payloads, and cut record ranges.
- **Important symbols/configuration:** `_keybox_dump_blob`, `_keybox_dump_file`, `_keybox_dump_find_dups`, `_keybox_dump_cut_records`, `print_checksum`, `hash_blob_rawdata`, `file_stats_s`; fingerprint-width switch via blob `Version==2` (`is_fpr32`).
- **Dependencies:** Internal blob APIs (`_keybox_get_blob_image`, `_keybox_read_blob`, `_keybox_write_blob`, `_keybox_release_blob`), libgcrypt hashing (`MD5`, `SHA1`), host/network-endian helpers, estream I/O.
- **Integration role:** Primarily diagnostic tooling around KBX format correctness and maintenance workflows (manual inspection, duplicate detection, selective extraction).
- **Risks:** Heavy reliance on manual offset arithmetic; mixed legacy checksum handling (MD5 compatibility path); duplicate-finder stores all digests in memory (scales with file size); `hash_blob_rawdata` bounds check uses `rawdata_off+rawdata_off` (likely intended `off+len`), which is suspicious.
- **Study notes:** Useful as a de-facto KBX layout map (header, key info, serial, UID info, sig info, trust/timestamps, unhashed trailer).

### `sources/security/gnupg/kbx/keybox-errors.c`
- **Purpose:** Generated stringifier for `KeyboxError` enum values.
- **Important symbols/configuration:** `keybox_strerror`, static fallback buffer `buf[25]`, switch over `KEYBOX_*` codes.
- **Dependencies:** `keybox-defs.h`, stdio for `sprintf`.
- **Integration role:** Human-readable diagnostics for keybox-specific error paths.
- **Risks:** Unknown-code formatting uses static buffer (not thread-safe if concurrently used).
- **Study notes:** Marked generated; source of truth is `mkerrors`, not this C file.

### `sources/security/gnupg/kbx/keybox-file.c`
- **Purpose:** Low-level KBX blob file I/O: read blob, write blob, create header blob.
- **Important symbols/configuration:** `_keybox_read_blob`, `_keybox_write_blob`, `_keybox_write_header_blob`, `IMAGELEN_LIMIT` (5 MiB), deleted-blob skip via type `0`.
- **Dependencies:** estream APIs, blob constructor `_keybox_new_blob`, GPG error helpers, `time()` for header timestamps.
- **Integration role:** Core persistence primitive used by search/update/compress/dump layers.
- **Risks:** Size cap can reject very large records; behavior depends on in-band blob length/type fields; deleted blobs are skipped by default in readers.
- **Study notes:** `_keybox_read_blob` intentionally seeks over oversize records and returns `GPG_ERR_TOO_LARGE` so callers can count/skip.

### `sources/security/gnupg/kbx/keybox-fwddecl.h`
- **Purpose:** Forward declarations for opaque handles (`KEYRING_HANDLE`, `KEYBOX_HANDLE`).
- **Important symbols/configuration:** Opaque struct typedef pattern.
- **Dependencies:** None beyond C headers.
- **Integration role:** Breaks include cycles and keeps handle internals private across modules.
- **Risks:** Minimal; ABI depends on consistent forward declarations across units.
- **Study notes:** Newer copyright year indicates ongoing maintenance of interface boundaries.

### `sources/security/gnupg/kbx/keybox-init.c`
- **Purpose:** Keybox library initialization/state management: file registration, handle lifecycle, low-level open/close buffering, lock management.
- **Important symbols/configuration:** `keybox_register_file`, `keybox_new_openpgp/x509`, `keybox_release`, `keybox_lock`, `_keybox_ll_open/_close`, shared `kb_names`, `stream_buffers[5]`, tunable `ll_buffer_size`.
- **Dependencies:** file identity helpers (`same_file_p`), dotlock API, estream opaque pointer hooks, gpg error/log/sysutils.
- **Integration role:** Owns global resource registry and per-resource handle table; enforces coordinated file closing and lock ownership across handles.
- **Risks:** Global mutable state is process-wide; handle table resizing/manual null-slot management is fragile if misused; lock/open ordering differs on Windows for deadlock avoidance.
- **Study notes:** `keybox_set_ephemeral` sets query/update behavior flags at handle level; `_keybox_close_file` closes all handles sharing one resource.

### `sources/security/gnupg/kbx/keybox-openpgp.c`
- **Purpose:** Fast in-memory OpenPGP keyblock parser for KBX metadata extraction (fingerprints, keyids, grips, UID offsets/counts, subkeys/signature count).
- **Important symbols/configuration:** `next_packet`, `parse_key`, `_keybox_parse_openpgp`, `_keybox_destroy_openpgp_info`, `kbx_get_first_opgp_keyid`; supports v2–v5 keys, RSA/DSA/ElGamal/ECC/Kyber.
- **Dependencies:** libgcrypt S-expressions and hashing, OpenPGP defs/OID helpers, endian helpers.
- **Integration role:** Feeds KBX blob construction/search features that require key metadata without full OpenPGP engine dependency.
- **Risks:** Packet/length parsing is security-critical; unsupported/unknown algorithms are partially tolerated for subkeys; fingerprint logic has version-specific branches (MD5/SHA1/SHA256) that must stay aligned with spec.
- **Study notes:** Explicitly rejects partial-length packets in key material and includes a defensive check for pathological `0xff` streams.

### `sources/security/gnupg/kbx/keybox-search-desc.h`
- **Purpose:** Shared search descriptor contract between keybox and higher-level keydb code.
- **Important symbols/configuration:** `KeydbSearchMode`, `keydb_search_desc` union (`name`, `fpr`, `kid`, `grip`, `ubid`), flags (`snhex`, `fprlen`, `exact`), optional `skipfnc`.
- **Dependencies:** key constants (`KEYGRIP_LEN`, `UBID_LEN`), `u32`, forward UID packet type.
- **Integration role:** Defines query semantics consumed by `keybox_search`.
- **Risks:** Union + mode coupling is caller-sensitive; malformed descriptors can produce wrong matches.
- **Study notes:** Includes `FIRST/NEXT` cursor-style modes and X.509-specific issuer/serial search variants.

### `sources/security/gnupg/kbx/keybox-search.c`
- **Purpose:** Implements KBX scan/search/filter/retrieval APIs for OpenPGP and X.509 blobs.
- **Important symbols/configuration:** `keybox_search_reset`, `keybox_search`, `keybox_get_data`, `keybox_get_keyblock`, `keybox_get_flags`, `keybox_seek`; helpers for matching by kid/fpr/ubid/name/mail/issuer/serial/keygrip.
- **Dependencies:** blob/image readers, OpenPGP parser for grip matching, optional KSBA X.509 parsing, mailbox utilities, endian helpers.
- **Integration role:** Main query engine behind key lookup flows; bridges raw blob storage to consumable key/cert data.
- **Risks:** Extensive offset math and manual bounds checks; `MAILEND`/`WORDS` explicitly unimplemented; reopening and seeking to previous blob offset assumes file stability; hex-SN conversion alloc/free lifecycle is delicate.
- **Study notes:** Ephemeral blob handling is policy-driven: ignored unless handle has `ephemeral` enabled.

### `sources/security/gnupg/kbx/keybox-update.c`
- **Purpose:** Mutating operations on keybox files: insert/update/delete blobs, set flags in place, and periodic compaction.
- **Important symbols/configuration:** `blob_filecopy` (insert/delete/update rewrite engine), `keybox_insert_keyblock`, `keybox_update_keyblock`, `keybox_set_flags`, `keybox_delete`, `keybox_compress_when_no_other_users`.
- **Dependencies:** tmp-name utility, low-level read/write/open, rename helpers, locking, OpenPGP parser/blob creator, timestamp utilities.
- **Integration role:** Write path for key material persistence and garbage collection of deleted/expired-ephemeral entries.
- **Risks:** Rewrite-by-copy is I/O intensive; correctness relies on lock discipline and stored file offsets; compaction policy (3h cadence, 24h ephemeral cutoff) is hardcoded; X.509 update is stubbed (`keybox_update_cert` returns `-1`).
- **Study notes:** Deletes are logical first (type byte zeroed), then physically removed during compression.

### `sources/security/gnupg/kbx/keybox-util.c`
- **Purpose:** Utility for generating temporary/backup filenames used in safe-update flows.
- **Important symbols/configuration:** `keybox_tmp_names`; platform split for 8.3 DOS naming vs POSIX suffixes (`~`, `.tmp`).
- **Dependencies:** allocation helpers, optional Windows compile flags.
- **Integration role:** Shared naming contract for atomic-ish replace operations in update/compress code.
- **Risks:** Cross-platform filename conventions are subtle; wrong suffix policy can collide with keyring temp files on DOSish systems.
- **Study notes:** `for_keyring` toggles compatibility naming with legacy keyring behavior.

### `sources/security/gnupg/kbx/keybox.h`
- **Purpose:** Public keybox API surface and key enums/macros.
- **Important symbols/configuration:** `keybox_flag_t`, blob flag bits (`SECRET`, `EPHEMERAL`), blob types, search/update/lock APIs, handle lifecycle APIs.
- **Dependencies:** `iobuf`, search descriptor header, forward declarations, optional KSBA types.
- **Integration role:** Contract layer consumed by other GnuPG components and keyboxd-facing code.
- **Risks:** Some flags/indexed modes are declared but partly unsupported in implementation; API callers must obey stateful semantics (search before get/delete/update).
- **Study notes:** Exposes both high-level ops and selected low-level helper (`_keybox_write_header_blob`).

### `sources/security/gnupg/kbx/keyboxd-w32info.rc`
- **Purpose:** Windows resource script for `keyboxd.exe` metadata (icon/version/manifest embedding).
- **Important symbols/configuration:** `VERSIONINFO`, `StringFileInfo` fields, `RT_MANIFEST` link to `keyboxd.w32-manifest`.
- **Dependencies:** Windows resource headers and shared `w32info-rc.h`.
- **Integration role:** Build-time packaging metadata for Windows binaries.
- **Risks:** Metadata drift if version macros or manifest linkage is stale.
- **Study notes:** Declares app as “GnuPG’s public key daemon”.

### `sources/security/gnupg/kbx/keyboxd.c`
- **Purpose:** Main daemon executable for keybox service: option parsing, startup/daemonization, socket lifecycle, connection handling, signal/reload/shutdown, monitoring threads.
- **Important symbols/configuration:** CLI options table, debug flags, `main`, `handle_connections`, `create_server_socket`, `reread_configuration`, `check_for_running_kbxd`, progress-callback dispatch.
- **Dependencies:** libgpg-error/libgcrypt/libassuan/npth, socket/inotify/platform APIs, shared GnuPG init/log/config helpers, frontend/server command handlers.
- **Integration role:** Process boundary for key storage/query operations, multiplexing clients over Assuan protocol.
- **Risks:** Complex concurrency/state (threads, signals, shutdown_pending, socket takeover detection); daemon mode fork/FD handling is platform-sensitive; config reread intentionally leaks some option strings.
- **Study notes:** Supports both pipe server mode and detached daemon mode; uses self-socket checks to detect if another daemon has stolen the socket.

### `sources/security/gnupg/kbx/keyboxd.h`
- **Purpose:** Global definitions for keyboxd runtime and per-connection control state.
- **Important symbols/configuration:** global `opt` struct, debug bitmasks/macros, `server_control_s`, `SERVER_CONTROL_MAGIC`, localized `L_()` helper, store mode enum.
- **Dependencies:** gpg-error source override (`GPG_ERR_SOURCE_KEYBOX`), libgcrypt, common utility/membuf/sysutils.
- **Integration role:** Shared internal header across keyboxd modules for session state, diagnostics, and function contracts.
- **Risks:** Global mutable `opt` influences behavior across threads; magic/refcount correctness is critical for control object integrity.
- **Study notes:** `server_control_s` carries per-request filters (`filter_opgp`, `filter_x509`, `ephemeral`, `no_data_return`) shaping server command behavior.

### `sources/security/gnupg/kbx/keyboxd.w32-manifest.in`
- **Purpose:** Windows application manifest template for keyboxd.
- **Important symbols/configuration:** assembly identity (`@BUILD_VERSION@`), supported OS GUIDs (Vista→10), execution level `asInvoker`.
- **Dependencies:** Build-time template substitution.
- **Integration role:** Runtime compatibility/UAC metadata embedded into Windows binary.
- **Risks:** OS support list and privileges can age; template token must be substituted correctly by build system.
- **Study notes:** No elevated privilege request; designed for user-context execution.

### `sources/security/gnupg/kbx/mkerrors`
- **Purpose:** Generator script for `keybox-errors.c` from `KEYBOX_*` enum definitions.
- **Important symbols/configuration:** shell heredoc + `awk` parser (`print_code` lowercases enum suffix, `_`→space).
- **Dependencies:** POSIX shell, `awk`, presence/order of enum tokens in headers.
- **Integration role:** Keeps error-string mapping in sync with enum set without manual edits.
- **Risks:** Parsing is pattern/order dependent (`KEYBOX_No_Error` start marker, stop at `}`); fragile if header formatting changes.
- **Study notes:** Generated output uses static fallback `ec=%d` for unknown values; regeneration is required after enum changes.

