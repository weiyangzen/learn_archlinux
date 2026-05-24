# Research: sources/security/gnupg/g10/keyedit.c

Source group: `group-026460-fcd56b0141b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/g10/keyedit.c`

**Purpose**
- Implements GnuPG’s key editing engine for both interactive `--edit-key` workflows and unattended “quick” operations.
- Handles UID/subkey/signature mutation, revocation, expiration updates, preferences/notations/keyserver URL changes, passphrase change delegation to `gpg-agent`, and optional auto-upload.

**Important symbols and configuration**
- `update_trust` (file-global): deferred trigger to revalidate trustdb after edits.
- Selection/marking relies on node flags from `keyedit.h` (`NODFLG_SELUID`, `NODFLG_SELKEY`, `NODFLG_MARK_A`, etc.).
- Signing behavior flags: `SIGN_UIDS_LOCAL`, `SIGN_UIDS_NONREVOCABLE`, `SIGN_UIDS_TRUSTSIG`, `SIGN_UIDS_INTERACTIVE`, `SIGN_UIDS_QUICK`.
- Command dispatch table `cmds[]` maps menu commands to `enum cmdids` plus capability requirements (`KEYEDIT_NEED_SK`, `KEYEDIT_NEED_SUBSK`, tail-match for `*sign` variants).
- Build-time feature gates:
- `HAVE_LIBREADLINE`: interactive completion.
- `ENABLE_CARD_SUPPORT`: smartcard/TPM key migration commands.
- `NO_TRUST_MODELS`: trust-editing/enable-disable code excluded.
- `HAVE_W32_SYSTEM`: early trustdb stale-check path.
- `USE_TOFU`: TOFU policy display in colon output.

**Dependencies**
- Strong coupling to GnuPG internals: key database (`keydb_*`), packet/kbnode manipulation, selfsig merge/check (`merge_keys_and_selfsig`, `key_check_all_keysigs`), key generation/signature builders (`make_keysig_packet`, `update_keysig_packet`), trustdb APIs, and status/TTY layers.
- Agent integration for secret key availability and passphrase/card operations (`agent_probe_*`, `agent_passwd`, `agent_get_keyinfo`, `agent_delete_key`, `agent_scd_learn`).
- Keyserver integration for optional LDAP-only auto-upload (`maybe_upload_key`).

**Integration role**
- Core UI/controller for key editing: `keyedit_menu`.
- Programmatic entrypoints for non-interactive automation: `keyedit_quick_*` functions (sign, revsig, adduid, addkey, addadsk, set-expire, set-primary, ownertrust, etc.).
- Shared signature-print helper `keyedit_print_one_sig` used by listing/checking paths.
- Exports helper utilities used elsewhere (`append_adsk_to_key`, `show_basic_key_info`, `no_usable_encr_subkeys_warning`).

**Risks / tricky areas**
- Very stateful linked-list mutation with `goto reloop` patterns; correctness depends on careful flag resets and insertion/deletion ordering.
- Global `update_trust` introduces implicit cross-command side effects; easy to miss when adding new edit paths.
- UID matching in quick sign/revoke paths mixes exact (`=`) and substring matching; ambiguity handling is explicit but still user-footgun-prone.
- Interactive and batch logic branches are dense; subtle behavior differences (`SIGN_UIDS_QUICK`, expert prompts, defaults) can cause unexpected automation outcomes.
- Key safety checks exist (revoked/expired/not-self-signed warnings, last-valid-UID protections), but many are conditional on expert/batch modes.
- `enable_disable_key` always returns `0`, so caller-side “modified” UI state isn’t toggled even when trust flags change (intentional or latent UX bug candidate).

**Study notes**
- Best way to reason: follow lifecycle `load keyblock -> fix/merge -> mutate packets -> keydb_update_keyblock -> maybe_upload_key -> revalidation_mark`.
- For unattended security-sensitive flows, study `find_by_primary_fpr` and `quick_find_keyblock`; they enforce uniqueness/primary-fingerprint constraints.
- Signature creation customization is centralized via callbacks (`sign_mk_attrib`, `change_primary_uid_cb`, `keygen_add_*`), which is key to understanding packet-level edits.

---

## `sources/security/gnupg/g10/keyedit.h`

**Purpose**
- Public interface and shared node-flag definitions for key editing logic implemented in `keyedit.c`.

**Important symbols/configuration**
- Node flag bitmasks:
- Signature check state: `NODFLG_BADSIG`, `NODFLG_NOKEY`, `NODFLG_SIGERR`.
- Temporary workflow flags: `NODFLG_MARK_A`, `NODFLG_MARK_B`, `NODFLG_DELSIG`.
- Selection flags: `NODFLG_SELUID`, `NODFLG_SELKEY`, `NODFLG_SELSIG`.
- Function prototypes for interactive menu, quick operations, ADSK append helper, signature-print helper, and key info/warning utilities.

**Dependencies**
- Depends on core GnuPG types (`ctrl_t`, `kbnode_t`, `PKT_public_key`, `KEYDB`-related types, `strlist_t`, `gpg_error_t`) from surrounding headers.

**Integration role**
- Contract layer for other GnuPG modules/command handlers invoking edit-key behaviors.
- Centralizes flags used across key editing and signature listing/checking paths, ensuring consistent node-state semantics.

**Risks / study notes**
- Flag-space reuse is compact; accidental overlap/misuse across modules would be high impact.
- Since APIs expose mutating operations with side effects (trustdb, keydb, agent, upload), callers must treat them as transactional edit actions rather than pure helpers.

