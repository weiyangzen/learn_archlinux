# Research: sources/base-system/cryptsetup/lib/luks2/luks2_disk_metadata.c

Source group: `group-001258-6b3ef0eb5a6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2.h`
- **Purpose:** Public/internal LUKS2 core header defining on-disk structs, in-memory header model, limits, constants, and the main API surface for metadata, keyslots, digests, tokens, activation, conversion, and reencryption.
- **Important symbols/configuration:** `struct luks2_hdr_disk`, `struct luks2_hdr`, `LUKS2_MAGIC_*`, `LUKS2_HDR2_OFFSETS`, `LUKS2_HDR_OFFSET_MAX`, `LUKS2_DEFAULT_HDR_SIZE`, `LUKS2_MAX_KEYSLOTS_SIZE`, `CRYPT_*_SEGMENT` sentinels, reencryption requirement versions (`LUKS2_REENCRYPT_REQ_VERSION`, `LUKS2_DECRYPT_DATASHIFT_REQ_VERSION`).
- **Dependencies:** `libcryptsetup.h`, shared types like `crypt_device`, `volume_key`, token/keyslot enums, dm active device structs.
- **Integration role:** Contract layer used by all `lib/luks2/*.c`; aligns wire format and callable operations across metadata IO, policy checks, and runtime activation.
- **Risks:** Packed on-disk layout and fixed-size strings are correctness-critical; sentinel constants (`-1/-2/-3`) require careful caller discipline; API breadth increases misuse risk if call order/locking expectations are not respected.
- **Study notes:** Treat this as the map of module boundaries first; then trace each API group into corresponding implementation file (`digest`, `keyslot`, `json_metadata`, `disk_metadata`).

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2_digest.c`
- **Purpose:** Digest orchestration layer: select digest handler, create/verify digests, bind/unbind digests to keyslots/segments, and clean up unused digest records.
- **Important symbols/configuration:** `digest_handlers[]`, `LUKS2_digest_handler_type`, `LUKS2_digest_create`, `LUKS2_digest_verify_by_*`, `LUKS2_digest_assign`, `LUKS2_digest_segment_assign`, `LUKS2_digests_erase_unused`.
- **Dependencies:** JSON metadata helpers (`LUKS2_get_digest_jobj`, `LUKS2_array_*`), volume-key APIs, handler ABI (`digest_handler` from `luks2_internal.h`), logging.
- **Integration role:** Connects keyslot unlock and segment activation to digest proof-of-key; also keeps digest JSON consistent as keyslots/segments change.
- **Risks:** `/* FIXME: segment can have more digests */` indicates partial model support; heavy reliance on JSON arrays/`atoi` key parsing; “verify any matching” path treats missing/nonexistent digests implicitly via handler failures.
- **Study notes:** Follow call chain from `LUKS2_keyslot_open` -> `LUKS2_digest_verify`; review assignment semantics carefully before modifying keyslot/segment binding logic.

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2_digest_pbkdf2.c`
- **Purpose:** Concrete digest handler implementing LUKS1-compatible PBKDF2 digest storage, verification, and dump formatting.
- **Important symbols/configuration:** `PBKDF2_digest` handler, `LUKS_DIGESTSIZE` (SHA1-era minimum), `LUKS_SALTSIZE`, `LUKS_MKD_ITERATIONS_MS`, JSON fields (`hash`, `iterations`, `salt`, `digest`).
- **Dependencies:** crypto backend (`crypt_pbkdf`, `crypt_hmac_size`, `crypt_random_get`), base64 encode/decode helpers, current PBKDF settings from `crypt_device`, JSON helpers.
- **Integration role:** Default digest backend used by `luks2_digest.c`; persists digest material in metadata and validates candidate volume keys.
- **Risks:** Compatibility path allows digest length variance (SHA1 legacy vs hash-size); incorrect JSON field types/lengths fail hard; benchmarking/iteration selection may differ by runtime policy flags.
- **Study notes:** Compare stored JSON schema with validation rules in `luks2_json_metadata.c`; pay attention to `CRYPT_PBKDF_NO_BENCHMARK` behavior for deterministic test scenarios.

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2_disk_metadata.c`
- **Purpose:** Low-level disk IO for LUKS2 metadata: read/write binary+JSON headers, checksum verification, sequence-id concurrency guard, dual-header recovery.
- **Important symbols/configuration:** `hdr_checksum_calculate/check`, `hdr_read_disk`, `hdr_write_disk`, `LUKS2_disk_hdr_read`, `LUKS2_disk_hdr_write`, `LUKS2_device_write_lock`, `detect_device_signatures`.
- **Dependencies:** device locking/IO helpers, endian conversion, JSON parser/validator hooks, blkid probing, random salt generation, metadata size checks.
- **Integration role:** Persistence and recovery backbone for all metadata mutations (`LUKS2_hdr_write*`) and header loading (`LUKS2_hdr_read`).
- **Risks:** Partial-write scenarios rely on sequence IDs and redundant headers; recovery can be blocked by ambiguous foreign signatures; lock-disabled environments reduce auto-recovery safety; checksum algorithm sanity is marked TODO.
- **Study notes:** Read this together with `luks2_json_metadata.c` write/read wrappers to understand when seqid checks are bypassed (`format`, some restore/recovery paths).

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2_internal.h`
- **Purpose:** Internal LUKS2 interface header: JSON helpers, validation/repair APIs, handler/plugin interfaces (keyslot/digest/token), reencryption internals, segment helpers.
- **Important symbols/configuration:** `keyslot_handler`, `digest_handler`, `crypt_token_handler_internal`, `LUKS2_get_*_jobj`, `LUKS2_hdr_validate/repair`, `crypt_jobj_to_string_on_disk`.
- **Dependencies:** `json-c`, core `internal.h`, public `luks2.h`, token/keyslot callback types from libcryptsetup.
- **Integration role:** Shared contract used by all implementation files in this group; centralizes extension points and cross-module helper signatures.
- **Risks:** Large internal surface with strict implicit invariants (JSON shape, key numbering, handler semantics); plugin ABI compatibility depends on struct layout/version rules.
- **Study notes:** Use this file as the dependency index when tracing symbol ownership; it shows which logic is expected in JSON metadata vs keyslot/digest backends.

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2_json_format.c`
- **Purpose:** Header-format construction and geometry calculations for metadata/keyslot/data layout during format and resizing decisions.
- **Important symbols/configuration:** `LUKS2_find_area_gap`, `LUKS2_find_area_max_gap`, `LUKS2_generate_hdr`, `LUKS2_hdr_get_storage_params`, `LUKS2_check_metadata_area_size`, `LUKS2_check_keyslots_area_size`.
- **Dependencies:** JSON segment constructors, digest creation/assignment, UUID library, device size/fallocate helpers, constants from `luks2.h`.
- **Integration role:** Produces initial valid JSON metadata and computes safe offsets/sizes for new keyslots and format-time data placement.
- **Risks:** Gap-finding assumes aligned areas (`assert`); metadata/keyslots sizing must obey hard allowlist/limits; mixed OPAL/non-OPAL branches increase format-path complexity.
- **Study notes:** For layout issues, inspect `get_min_offset/get_max_offset` plus `config.json_size/keyslots_size` interaction and how `data_offset` takes priority in storage-param negotiation.

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2_json_metadata.c`
- **Purpose:** High-level metadata management: JSON accessors, full schema validation, read/write wrappers, backup/restore, config flags/requirements, activation/deactivation orchestration.
- **Important symbols/configuration:** `LUKS2_hdr_validate`, `LUKS2_hdr_read/write/rollback`, `LUKS2_hdr_backup/restore`, requirements APIs (`LUKS2_config_*requirements*`), activation paths (`LUKS2_activate*`, `LUKS2_deactivate`), `LUKS2_unmet_requirements`.
- **Dependencies:** json-c, device-mapper helpers, OPAL/integrity subsystems, keyslot/digest/token modules, UUID parsing, locking APIs.
- **Integration role:** Core “control plane” tying metadata correctness to runtime behavior (dm targets, requirements gating, persistent flags, reencryption state).
- **Risks:** Very high complexity and state coupling; strict validation can reject legacy/partially-corrupt metadata; restore path has destructive implications and requirement safety gates; reencryption and OPAL branches add failure modes.
- **Study notes:** Start with validator sequence in `LUKS2_hdr_validate`, then trace writer/readers, then activation/deactivation. This gives a clean path from metadata schema -> runtime mapping decisions.

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2_keyslot.c`
- **Purpose:** Keyslot orchestration: handler dispatch, slot allocation lookup, keyslot open/verify flows, keyslot metadata operations (wipe, priority, swap), and structural validation.
- **Important symbols/configuration:** `keyslot_handlers[]`, `LUKS2_keyslot_open`, `LUKS2_keyslot_store`, `LUKS2_keyslot_wipe`, `LUKS2_keyslot_info`, `LUKS2_keyslots_validate`, `LUKS2_keyslot_for_segment`.
- **Dependencies:** digest binding/verification, JSON helpers, keyslot handler ABI, keyslot context abstraction (`keyslot_context.h`), device write-locking.
- **Integration role:** Main entry point for unlocking/adding/removing passphrase material and enforcing keyslot<->digest<->segment consistency.
- **Risks:** Segment eligibility and priority handling can produce subtle `-EPERM` vs `-ENOENT` behavior; swap function explicitly does not move token/digest references; validation relies on per-handler correctness.
- **Study notes:** For auth-debug work, focus on `_open_and_verify`, `LUKS2_keyslot_open_priority`, and `LUKS2_keyslots_validate` invariants.

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2_keyslot_luks2.c`
- **Purpose:** Implementation of standard `"luks2"` keyslot type: allocate/update JSON, derive keyslot key (PBKDF), AF-split/merge volume key, encrypt/decrypt keyslot area.
- **Important symbols/configuration:** `luks2_keyslot` handler, `luks2_keyslot_alloc/update/store/open`, `luks2_keyslot_get_pbkdf_params`, `LUKS_SALTSIZE`, `LUKS_SLOT_ITERATIONS_MIN`, AF helpers (`AF_split`, `AF_merge`).
- **Dependencies:** crypto storage backend or legacy LUKS1 path, PBKDF benchmarking/runtime settings, metadata device locks, JSON validation helpers.
- **Integration role:** Concrete backend used by generic keyslot layer for normal passphrase-based slots.
- **Risks:** PBKDF/AF/cipher parameter mismatch can brick a slot; update path regenerates KDF salt/params and must still fit JSON area; serialization lock for memory-hard KDFs is heuristic (`>32MB`) and optional.
- **Study notes:** Validate the lifecycle: `alloc` (JSON only) -> `store` (writes encrypted AFEK + commits header) -> `open` (derive/decrypt/merge) -> digest verification in caller.

### FILE: `sources/base-system/cryptsetup/lib/luks2/luks2_keyslot_reenc.c`
- **Purpose:** Specialized `"reencrypt"` keyslot handler storing reencryption resilience metadata/data and enforcing valid resilience-mode transitions.
- **Important symbols/configuration:** `reenc_keyslot` handler, `LUKS2_keyslot_reencrypt_allocate/update/load`, resilience modes (`checksum`, `journal`, `none`, `datashift*`), `reenc_protection` loaders.
- **Dependencies:** generic keyslot framework, reencryption params (`crypt_params_reencrypt`), area allocation helpers, metadata write locks, digest assignment for reencryption verification.
- **Integration role:** Supports online/offline reencryption workflows by persisting move/checkpoint protection state in a dedicated keyslot-like object.
- **Risks:** Transition rules intentionally restrictive (cannot arbitrarily switch datashift families); mis-sized resilience area can break updates; key_size is synthetic (`1`) and validated as protocol marker.
- **Study notes:** Pair this file with reencryption requirement/version logic in `luks2_json_metadata.c`; update safety depends on both JSON validation and max-hotzone/recovery constraints.

