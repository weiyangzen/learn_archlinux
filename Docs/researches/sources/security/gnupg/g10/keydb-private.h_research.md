# Research: sources/security/gnupg/g10/keydb-private.h

Source group: `group-026458-72a763125c0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/security/gnupg/g10/import.c](/home/sansha/Github/learn_archlinux/sources/security/gnupg/g10/import.c)
- **Purpose:** Core OpenPGP import pipeline for public keys, secret keys, and standalone revocation certs; handles parsing, validation, filtering, merge/insert, origin metadata, agent transfer, and import stats/status.
- **Important symbols/config:** `import_stats_s`, `import_filter_s`, `NODE_*` flags, `parse_import_options`, `parse_and_set_import_filter`, `read_block`, `import_one_real`, `import_secret_one`, `merge_blocks`, `collapse_uids`, `collapse_subkeys`, `transfer_secret_keys`; options like `IMPORT_CLEAN`, `IMPORT_SELF_SIGS_ONLY`, `IMPORT_MERGE_ONLY`, `IMPORT_RESTORE`, `IMPORT_EXPORT`.
- **Dependencies:** `keydb` (lookup/update/insert/lock), `trustdb` (revalidation/update), packet parsing/signature checks, `recsel` filters, `call-agent` secret-key import, keyserver/WKD origin handling, key-clean/key-check helpers.
- **Integration role:** Main entry for CLI/stream imports (`import_keys*`), included-key import from signature processing, secring migration path, and downstream trustdb refresh decisions.
- **Risks:** Global import filter state (not per-`ctrl`) is shared/mutable; complex list mutation via cloned/deleted `kbnode`s is easy to misuse; `apply_drop_sig_filter` selfsig test uses `||` on keyid halves (suspicious false positives); many behavior branches depend on option combinations and side effects.
- **Study notes:** Trace flow in order: `read_block` → `import_one`/`import_secret_one` → `delete_inv_parts`/filters → `merge_blocks` → keydb write. Pay attention to WKD/keyserver origin precedence and the “secret attic” workaround for PGP Desktop export ordering.

## [sources/security/gnupg/g10/kbnode.c](/home/sansha/Github/learn_archlinux/sources/security/gnupg/g10/kbnode.c)
- **Purpose:** Linked-list utility layer for keyblock packet nodes (`KBNODE`) including allocation, cloning, traversal, logical deletion, and commit/removal.
- **Important symbols/config:** `new_kbnode`, `clone_kbnode`, `delete_kbnode`, `walk_kbnode`, `commit_kbnode`, `move_kbnode`, `find_*`; `USE_UNUSED_NODES` freelist reuse; `private_flag` bit usage (deleted/cloned).
- **Dependencies:** Packet memory lifecycle (`free_packet`), global cleanup registration (`register_mem_cleanup_func`).
- **Integration role:** Fundamental mutation API used by import/clean/check code to safely reorder or prune packet sequences.
- **Risks:** `clone_kbnode` shares `PACKET*` (ownership depends on clone flags); calling code must follow “mark then commit” pattern; misuse of raw pointer iteration around deleted nodes can cause subtle logic errors.
- **Study notes:** Understand `walk_kbnode(all=0)` skipping deleted nodes and how `commit_kbnode` is the actual free/unlink point.

## [sources/security/gnupg/g10/key-check.c](/home/sansha/Github/learn_archlinux/sources/security/gnupg/g10/key-check.c)
- **Purpose:** Detect/repair keyblock signature issues: duplicate signatures and out-of-order signatures relative to the component they sign.
- **Important symbols/config:** `key_check_all_keysigs`, `remove_duplicate_sigs`, `sig_comparison`; counters for duplicates/reordered/bad/missing issuer; `only_selfsigs`/`only_selected` behavior gates.
- **Dependencies:** Signature verification helpers (`check_signature_over_key_or_uid`, `get_pubkey`), keyedit display helpers, packet utilities.
- **Integration role:** Optional hardening pass invoked during import (`IMPORT_REPAIR_KEYS`) and interactive key maintenance paths.
- **Risks:** Potentially expensive scans/sorts on large keyblocks; complex in-place node moves while iterating; current duplicate-removal code/comment mismatch (“kill latter” vs removed index) warrants careful review.
- **Study notes:** Read with debug paths (`DBG_PACKET`) enabled to understand relocation decisions and post-reorder dedup pass.

## [sources/security/gnupg/g10/key-check.h](/home/sansha/Github/learn_archlinux/sources/security/gnupg/g10/key-check.h)
- **Purpose:** Public declaration for key signature consistency checker.
- **Important symbols/config:** `key_check_all_keysigs(...)`.
- **Dependencies:** `gpg.h` types (`ctrl_t`, `kbnode_t`).
- **Integration role:** Thin API boundary used by import and key-edit/check flows.
- **Risks:** Header guard name (`PACKET_TOOLS_H`) is semantically mismatched with file purpose, which can confuse maintainers.
- **Study notes:** Keep aligned with `key-check.c` function signature and mode semantics.

## [sources/security/gnupg/g10/key-clean.c](/home/sansha/Github/learn_archlinux/sources/security/gnupg/g10/key-clean.c)
- **Purpose:** Cleans keyblocks by pruning unusable/superseded UID signatures, compacting invalid UIDs, and removing unwanted/invalid/expired subkeys depending on policy.
- **Important symbols/config:** `NF_*` flag bits, `mark_usable_uid_certs`, `clean_one_uid`, `clean_all_uids`, `clean_all_subkeys`, `clean_one_subkey`, `clean_one_subkey_dupsigs`; export-clean options (`EXPORT_MINIMAL`, `EXPORT_REALCLEAN`) and `KEY_CLEAN_*` levels.
- **Dependencies:** Signature verification (`check_key_signature`), merged selfsig state (`merge_keys_and_selfsig` precondition), option flags (`min_cert_level`, `allow_non_selfsigned_uid`).
- **Integration role:** Called from import and export-style cleanup paths to reduce keyblock noise and keep effective trust material.
- **Risks:** Uses shared node flag bitfields heavily; many routines only mark deletions (caller must commit); `is_trusted_key_sig` is stubbed (always false), limiting intended `EXPORT_REALCLEAN` behavior.
- **Study notes:** Verify caller sequencing: merge/selfsig first, then clean, then commit; otherwise results are inconsistent.

## [sources/security/gnupg/g10/key-clean.h](/home/sansha/Github/learn_archlinux/sources/security/gnupg/g10/key-clean.h)
- **Purpose:** Exposes key cleaning policy constants and function prototypes.
- **Important symbols/config:** `KEY_CLEAN_NONE/INVALID/ENCR/AUTHENCR/ALL`, APIs for UID/subkey cleaning and cert usability marking.
- **Dependencies:** `gpg.h` types and `struct key_item`.
- **Integration role:** Contract used by import/export and maintenance code to apply consistent cleanup behavior.
- **Risks:** Behavior is policy-sensitive; callers must pass correct clean level and commit marked deletions.
- **Study notes:** Map `KEY_CLEAN_*` to actual subkey-removal criteria in `clean_one_subkey`.

## [sources/security/gnupg/g10/keydb-private.h](/home/sansha/Github/learn_archlinux/sources/security/gnupg/g10/keydb-private.h)
- **Purpose:** Internal key database interface/state shared by classic keydb and keyboxd bridge layers.
- **Important symbols/config:** `MAX_KEYDB_RESOURCES`, `KeydbResourceType`, `resource_item`, `keyblock_cache`, `keydb_handle_s` dual layout (`use_keyboxd` split), internal `internal_keydb_*` prototypes.
- **Dependencies:** `assuan`, keybox forward declarations, `membuf`, keyring/keybox handle types.
- **Integration role:** Defines how search state, locks, cache, and backend selection are tracked across keydb implementations.
- **Risks:** Dual-mode struct requires strict branch discipline on `use_keyboxd`; fixed resource cap (`40`) and cache state transitions can become maintenance hazards under scaling/edge cases.
- **Study notes:** Follow lock/cache semantics (`locked`, `keep_lock`, `keyblock_cache`) before modifying search/update behavior.

