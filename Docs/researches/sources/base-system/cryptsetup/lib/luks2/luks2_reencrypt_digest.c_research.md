# Research: sources/base-system/cryptsetup/lib/luks2/luks2_reencrypt_digest.c

Source group: `group-001259-b2434c0281ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/lib/luks2/luks2_luks1_convert.c`
- **Purpose:** Bidirectional metadata/keyslot layout conversion between LUKS1 and LUKS2, including on-disk keyslot area relocation.
- **Important symbols/configuration:** `LUKS2_luks1_to_luks2`, `LUKS2_luks2_to_luks1`, `LUKS2_check_cipher`, `json_luks1_*` builders, `move_keyslot_areas`, `keyslot_LUKS1_compatible`; constants like `LUKS2_HDR_16K_LEN`, `LUKS_ALIGN_KEYSLOTS`, `LUKS_STRIPES`, `SECTOR_SIZE`.
- **Dependencies:** LUKS1 header helpers (`luks.h`, `af.h`), LUKS2 JSON helpers, storage wrapper crypto path, block I/O helpers (`read_lseek_blockwise`/`write_lseek_blockwise`), dm status checks, base64 helpers.
- **Integration role:** Acts as compatibility bridge for upgrades/downgrades; enforces strict format constraints before conversion and writes final header via `LUKS2_hdr_write` / `LUKS_write_phdr`.
- **Risks:** In-place keyslot movement can fail mid-process; strict assumptions (single digest, 512-byte sector for LUKS1, no tokens, no luksmeta area, compatible keyslot KDF/AF/cipher) reject many valid LUKS2 layouts; wrong sizing/offsets would corrupt key material.
- **Study notes:** Trace conversion preconditions first (cipher checks, digest/token/segment constraints), then follow offset math (`luks1_shift`) and metadata commit points.

### `sources/base-system/cryptsetup/lib/luks2/luks2_reencrypt.c`
- **Purpose:** Full LUKS2 reencryption engine: initialization, metadata planning, online/offline execution, crash recovery, teardown, and lock orchestration.
- **Important symbols/configuration:** Core state `struct luks2_reencrypt`; compile gate `USE_LUKS2_REENCRYPTION`; resilience modes (`none`, `journal`, `checksum`, `datashift`, combos); direction/mode (`forward/backward`, `encrypt/decrypt/reencrypt`); workflow functions `reencrypt_init*`, `reencrypt_load*`, `reencrypt_step`, `crypt_reencrypt_run`, `reencrypt_recovery`.
- **Dependencies:** LUKS2 segment/digest/keyslot APIs, dm device stack operations (reload/suspend/resume/create/remove), storage wrappers (`cw1`/`cw2`), metadata locking, keyring/keyslot context, device topology/alignment checks.
- **Integration role:** Central coordinator connecting metadata model (`segments`, backup flags, reencryption keyslot) with runtime data movement and dm mapping transitions; exports user-facing init/run/recovery entrypoints.
- **Risks:** Very high complexity and many state branches; metadata/data commit ordering is safety-critical; online stack suspend/resume ordering can deadlock/corrupt if wrong; fatal path handling distinguishes rollback-safe vs unrecoverable writes; alignment and offset math must stay exact.
- **Study notes:** Read in phases: (1) context load/init, (2) segment graph generation (`hot`/`post`), (3) per-chunk step and resilience write, (4) teardown/recovery semantics. Pay attention to `REENC_ERR_*` transitions and backup segment flags.

### `sources/base-system/cryptsetup/lib/luks2/luks2_reencrypt_digest.c`
- **Purpose:** Deterministic serialization of reencryption-critical metadata + involved volume keys into verification data, then digest create/verify for reencryption integrity.
- **Important symbols/configuration:** `sr`/`srs` typed serializers (`JSTR`, `JU64`, `JX64`, `JU32`), `reenc_keyslot_serialize`, `backup_segments_serialize`, `reencrypt_assembly_verification_data`, `LUKS2_keyslot_reencrypt_digest_create`, `LUKS2_reencrypt_digest_verify`.
- **Dependencies:** JSON accessors for segments/keyslots, digest APIs (`LUKS2_digest_create/verify/assign`), volume-key container APIs, endian conversion helpers.
- **Integration role:** Guards reencryption metadata consistency across crashes/reloads by binding key material and backup segment definitions to a reencryption keyslot digest.
- **Risks:** Serialization schema/version coupling is strict; field type/ordering changes can break verification compatibility; requires both old/new keys when applicable.
- **Study notes:** Treat serializer output as ABI-like input to digest validation; inspect versioning assumptions (`0x76`, `0x30+version`) before changing reencryption metadata schema.

### `sources/base-system/cryptsetup/lib/luks2/luks2_segment.c`
- **Purpose:** Internal segment JSON utility layer (read, create, mutate, query, classify) for LUKS2 metadata.
- **Important symbols/configuration:** Accessors (`json_segment_get_*`, `json_segments_count`), constructors (`json_segment_create_linear/crypt/opal`), flag helpers (`LUKS2_segment_set_flag`, `json_segment_is_backup`), lookups (`LUKS2_get_segment_id_by_flag`, `json_segments_segment_in_reencrypt`), setters (`LUKS2_segments_set`).
- **Dependencies:** JSON-C object model, generic LUKS2 helpers (`crypt_jobj_*`, array helpers), constants (`SECTOR_SHIFT`, `SECTOR_SIZE`).
- **Integration role:** Foundational shared module used by conversion, reencryption, digest verification, and activation assembly logic.
- **Risks:** Many helpers assume validated metadata; `LUKS2_segment_first_unused_id` uses object length (can be fragile with sparse/non-contiguous keys); offset/size return `0` on missing fields can blur “invalid” vs real zero in callers.
- **Study notes:** Verify caller-side validation expectations; map where backup-flag filtering is required vs intentionally bypassed.

### `sources/base-system/cryptsetup/lib/luks2/luks2_token.c`
- **Purpose:** LUKS2 token framework: handler registration/loading, token CRUD in metadata, keyslot assignment, and token-driven unlock flows.
- **Important symbols/configuration:** Static handler table `token_handlers`; feature gate `USE_EXTERNAL_TOKENS`; dynamic loader (`crypt_token_load_external`, `dlvsym` path/versioned symbols); unlock pipeline (`token_open`, `token_open_any`, `LUKS2_token_unlock_key`, `LUKS2_token_unlock_passphrase`); assignment APIs.
- **Dependencies:** JSON token metadata, keyslot open/priority APIs, external shared libraries (`dlopen/dlsym`) when enabled, builtin keyring token handler.
- **Integration role:** Extends unlock mechanisms beyond passphrases by routing token outputs to keyslot unlocking with priority and segment compatibility checks.
- **Risks:** External handler ABI/version mismatches; permissive errno translation for external tokens may hide plugin-specific failures; token usability depends on keyslot priority/segment mapping correctness.
- **Study notes:** Follow return-code semantics (`ENOENT/EPERM/EAGAIN/ENOANO`) carefully; they drive loop continuation and user-facing behavior.

### `sources/base-system/cryptsetup/lib/luks2/luks2_token_keyring.c`
- **Purpose:** Builtin `luks2-keyring` token implementation using Linux keyring-stored user keys.
- **Important symbols/configuration:** `keyring_open`, `keyring_validate`, `keyring_dump`, `LUKS2_token_keyring_json`, `LUKS2_token_keyring_get`, `keyring_buffer_free`.
- **Dependencies:** LUKS2 token JSON metadata (`key_description`), key retrieval API `crypt_keyring_get_user_key`.
- **Integration role:** Provides first-party token handler pre-registered in `luks2_token.c` and used as default builtin token path.
- **Risks:** Validation is intentionally minimal (non-empty `key_description` only); keyring backend failures collapse to `EPERM`/`ENOENT` semantics in token framework.
- **Study notes:** Confirm expected `key_description` format and lifecycle outside this file; this module trusts external keyring provisioning.

