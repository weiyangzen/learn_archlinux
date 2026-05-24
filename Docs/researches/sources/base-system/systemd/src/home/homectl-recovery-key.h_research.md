# Research: sources/base-system/systemd/src/home/homectl-recovery-key.h

Source group: `group-008646-29b753b67d8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/home/home-util.c`
- Purpose: Shared homed/homectl utility logic for identity validation, secret bus encoding, filesystem support checks, and default path resolution.
- Important symbols/configuration: `suitable_user_name()`, `suitable_realm()`, `suitable_image_path()`, `supported_fstype()`, `split_user_name_realm()`, `bus_message_append_secret()`, `home_record_dir()`, `home_system_blob_dir()`, `blob_fd_hash_ops`, and compile-time guard `assert_cc(USER_DISK_SIZE_DEFAULT_PERCENT == 83U)`.
- Dependencies: user/name helpers (`valid_user_group_name`, `dns_name_normalize`), JSON/user record helpers, path validators, `sd-bus`.
- Integration role: Central validator/serializer used by CLI (`homectl`) and daemon-side code paths for consistent name/realm/path handling and secret transport.
- Risks: Server/client validation mismatch is intentional but can surprise callers; env-based directory overrides (`SYSTEMD_HOME_RECORD_DIR`, `SYSTEMD_HOME_SYSTEM_BLOB_DIR`) can redirect state unexpectedly; secret serialization assumes `secret` JSON key exists when mask bit is set.
- Study notes: Track where `USER_RECORD_SECRET` mask is set/cleared; confirm all call sites expect `suitable_realm()` tri-state behavior (`<0` error, `0` unsuitable, `1` suitable).

### `sources/base-system/systemd/src/home/home-util.h`
- Purpose: Public constants and prototypes for home utilities shared across home components.
- Important symbols/configuration: update/create flags (`SD_HOMED_UPDATE_OFFLINE`, `SD_HOMED_*_FLAGS_ALL`), disk size bounds (`USER_DISK_SIZE_MIN/MAX`), default disk percentage formula, `HOME_SLOW_BUS_CALL_TIMEOUT_USEC`.
- Dependencies: `homed-forward.h` for shared forward declarations/types.
- Integration role: Defines stable interface used by CLI and daemon modules, including timeout and sizing policy constants.
- Risks: Disk default percentage is coupled to rebalance weights; changing weight macros impacts provisioning assumptions.
- Study notes: Cross-check all callers using `*_FLAGS_ALL` masks when adding new bus flags.

### `sources/base-system/systemd/src/home/homectl-fido2.c`
- Purpose: Adds FIDO2-backed unlock material into identity JSON during create/update flows.
- Important symbols/configuration: `identity_add_fido2_parameters()`, internal helpers `add_fido2_credential_id()` and `add_fido2_salt()`, RP metadata (`io.systemd.home`, `Home Directory`), lock flags (`FIDO2ENROLL_PIN/UP/UV`), COSE algorithm input.
- Dependencies: `libfido2` wrappers, JSON builders, hashing (`hash_password`), token-PIN integration via `identity_add_token_pin()`.
- Integration role: Invoked from `homectl` when `--fido2-device` is used; updates public (`fido2HmacCredential`), privileged (`fido2HmacSalt`), and secret (`tokenPin`) record sections.
- Risks: Sensitive data handling is mixed (hashed secret stored, but pipeline depends on memory-erasing helpers); realm concatenation logic for `fido_un` is subtle and worth verifying; build-time feature gating (`HAVE_LIBFIDO2`) changes runtime behavior to `EOPNOTSUPP`.
- Study notes: Follow data lineage of generated `secret` and `salt` into homed unlock paths; verify dedup behavior for repeated enrollment.

### `sources/base-system/systemd/src/home/homectl-fido2.h`
- Purpose: Declares FIDO2 identity augmentation entry point for homectl.
- Important symbols/configuration: `identity_add_fido2_parameters(sd_json_variant **v, const char *device, Fido2EnrollFlags lock_with, int cred_alg)`.
- Dependencies: `shared-forward.h` for JSON/type forwards.
- Integration role: Boundary between argument parsing/verb code and FIDO2 enrollment implementation.
- Risks: Interface assumes mutable JSON object with expected schema (`userName`, optional `realm`, `privileged`, etc.).
- Study notes: Compare with PKCS#11/recovery-key helper APIs for consistent contract style.

### `sources/base-system/systemd/src/home/homectl-pkcs11.c`
- Purpose: Adds PKCS#11 token metadata, encrypted key material, and optional token PIN into user identity JSON.
- Important symbols/configuration: `identity_add_token_pin()`, `identity_add_pkcs11_key_data()`, internal `add_pkcs11_token_uri()`, `add_pkcs11_encrypted_key()`, build gate `HAVE_P11KIT`.
- Dependencies: PKCS#11 acquisition (`pkcs11_acquire_public_key`), key generation (`pkey_generate_volume_keys`), JSON utilities, password hashing, string-vector helpers.
- Integration role: Used by `homectl update/create` when `--pkcs11-token-uri` is provided; populates public (`pkcs11TokenUri`), privileged (`pkcs11EncryptedKey`), and secret (`tokenPin`) sections.
- Risks: Correctness depends on existing JSON structure (`secret`, `privileged` objects/arrays); duplicate PIN/URI handling is present but schema drift could break parsing.
- Study notes: Inspect how homed consumes `pkcs11EncryptedKey.hashedPassword` versus token challenge flow.

### `sources/base-system/systemd/src/home/homectl-pkcs11.h`
- Purpose: Exposes PKCS#11-related helper functions to homectl core.
- Important symbols/configuration: `identity_add_token_pin()`, `identity_add_pkcs11_key_data()`, token discovery/listing (`list_pkcs11_tokens()`, `find_pkcs11_token_auto()`).
- Dependencies: forward types from `shared-forward.h`.
- Integration role: Shared interface for argument parsing and token enrollment flows.
- Risks: Discovery/listing APIs imply external device state and may fail nondeterministically.
- Study notes: Map callers in `parse_pkcs11_token_uri_field()` to understand UX for `auto` and `list`.

### `sources/base-system/systemd/src/home/homectl-prompts.c`
- Purpose: Interactive prompt helpers for firstboot/user creation (group membership and shell selection).
- Important symbols/configuration: `prompt_groups()`, `prompt_shell()`, internal `acquire_group_list()`, completion callback, shell validator `shell_is_ok()`.
- Dependencies: user/group DB APIs, prompt/menu framework, path/access checks (`chase_and_access`), terminal glyph/log helpers.
- Integration role: Called by `create_interactively()` in homectl firstboot mode.
- Risks: Group list may include stale/partial data depending on NSS/userdb backend availability; numeric selection parsing and list caching can diverge from live DB.
- Study notes: Good place to inspect firstboot UX behavior and how validation differs from non-interactive command-line parsing.

### `sources/base-system/systemd/src/home/homectl-prompts.h`
- Purpose: Prompt helper declarations for group and shell interactive collection.
- Important symbols/configuration: `prompt_groups()`, `prompt_shell()`.
- Dependencies: none beyond standard includes in implementation.
- Integration role: Thin interface consumed by homectl firstboot flow.
- Risks: None significant in header itself.
- Study notes: Keep signatures aligned with prompt framework evolution.

### `sources/base-system/systemd/src/home/homectl-recovery-key.c`
- Purpose: Generates a recovery key, stores hashed/typed metadata into identity JSON, and displays the key to operator (plus optional QR).
- Important symbols/configuration: `identity_add_recovery_key()`, internal `add_privileged()`, `add_public()`, `add_secret()`, key type string `"modhex64"`.
- Dependencies: recovery-key generator, password hashing, JSON helpers, terminal formatting, QR output utility.
- Integration role: Invoked from homectl create/update when `--recovery-key=yes`; updates privileged/public/secret sections consistently.
- Risks: Operational risk is user key handling (displayed on stdout/stderr); duplicate insertion into secret password list is possible by design; sensitivity markings rely on JSON variant flags.
- Study notes: Verify how recovery key coexists with normal passwords during authentication (`acquire_recovery_key` path in homectl).

### `sources/base-system/systemd/src/home/homectl-recovery-key.h`
- Purpose: Declares recovery-key augmentation API.
- Important symbols/configuration: `identity_add_recovery_key(sd_json_variant **v)`.
- Dependencies: `shared-forward.h`.
- Integration role: Used by homectl core after option parsing.
- Risks: Requires mutable identity JSON with expected object structure.
- Study notes: Compare return semantics with other identity_add_* helpers.

### `sources/base-system/systemd/src/home/homectl.c`
- Purpose: Main `homectl` CLI implementation: argument parsing, interactive prompting, JSON identity mutation, secret acquisition, and D-Bus verb execution against `systemd-homed`.
- Important symbols/configuration: large global `arg_*` state; verb handlers (`create`, `update`, `passwd`, `resize`, `activate`, `with`, `firstboot`, signing-key verbs, etc.); core helpers (`apply_identity_changes()`, `acquire_new_home_record()`, `acquire_updated_home_record()`, `handle_generic_user_record_error()`, `parse_argv()`); fallback shell path via `fallback_shell()` and `is_fallback_shell()`.
- Dependencies: extensive systemd stack (`sd-bus`, `sd-json`, user-record, ask-password, polkit, pkcs11/fido2 helpers, table/help frameworks, option parser).
- Integration role: User-facing control plane for homed; orchestrates record creation/update and handles multi-step auth retries based on typed bus errors.
- Risks: High complexity and heavy mutable global state make option interactions fragile; secret handling via env vars (`PASSWORD`, `PIN`, `NEWPASSWORD`) is intentionally supported for tests but risky if misused; many retry loops depend on precise error-name handling.
- Study notes: For deeper study, trace one full verb path (`update`) end-to-end, including secret merge, blob merge, and follow-up `ResizeHome`/`ChangePasswordHome`; separately trace `parse_argv()` field parser matrix.

### `sources/base-system/systemd/src/home/homed-bus.c`
- Purpose: Daemon-side D-Bus message decoders for secret records, full home records, and blob FD maps.
- Important symbols/configuration: `bus_message_read_secret()`, `bus_message_read_home_record()`, `bus_message_read_blobs()`.
- Dependencies: `sd-bus`, `sd-json`, `user_record_load`, fd validation helpers, `blob_fd_hash_ops`, filename safety checks.
- Integration role: Input-validation boundary for homed manager methods receiving client JSON + file descriptors.
- Risks: Strict schema assumptions in loaders can reject client payloads; blob fd safety checks must stay aligned with security expectations.
- Study notes: Important security surface; review all callers to ensure proper `UserRecordLoadFlags` per method.

### `sources/base-system/systemd/src/home/homed-bus.h`
- Purpose: Declares homed D-Bus decoding helpers.
- Important symbols/configuration: prototypes for read-secret/read-record/read-blobs.
- Dependencies: `homed-forward.h` for shared types.
- Integration role: Shared internal API for homed bus method handlers.
- Risks: Minimal at header layer.
- Study notes: Keep in sync with message signatures used by homectl senders.

### `sources/base-system/systemd/src/home/homed-conf.c`
- Purpose: Parses `homed.conf` and validates selected config values.
- Important symbols/configuration: `manager_parse_config_file()`, enum parser `config_parse_default_storage`, custom parser `config_parse_default_file_system_type()`.
- Dependencies: config parser framework, `supported_fstype()` from home-util, `UserStorage` enum conversion.
- Integration role: Startup/runtime config ingestion for homed manager defaults.
- Risks: Unsupported filesystem values are only warned-and-ignored, which may hide misconfigurations.
- Study notes: Verify default fallback behavior in `Manager` when config keys are absent/ignored.

### `sources/base-system/systemd/src/home/homed-conf.h`
- Purpose: Config parser interface declarations for homed configuration loading.
- Important symbols/configuration: `homed_gperf_lookup()` declaration and parser prototypes via `CONFIG_PARSER_PROTOTYPE`.
- Dependencies: `homed-forward.h`, conf-parser macros/types.
- Integration role: Glue between generated gperf table and parser callbacks.
- Risks: Signature mismatches with generated code can break compile-time integration.
- Study notes: Check generated source inclusion path in build system when modifying parsers.

### `sources/base-system/systemd/src/home/homed-forward.h`
- Purpose: Central forward-declaration header for homed core types.
- Important symbols/configuration: forward declarations of `Manager`, `Home`, `Operation`; re-exports of `conf-parser-forward.h` and `shared-forward.h`.
- Dependencies: forward headers only.
- Integration role: Reduces include coupling between homed modules.
- Risks: None functionally; misuse can mask missing concrete includes in implementation files.
- Study notes: Standard IWYU boundary header; keep lightweight.

### `sources/base-system/systemd/src/home/homed-gperf.gperf`
- Purpose: Defines keyword-to-parser mapping table for `Home` section keys in `homed.conf`.
- Important symbols/configuration: mappings for `Home.DefaultStorage` and `Home.DefaultFileSystemType`; generated functions `homed_gperf_hash` and `homed_gperf_lookup`.
- Dependencies: gperf toolchain, `homed-conf.h`, `homed-manager.h`, config parser ABI.
- Integration role: Compile-time generated fast lookup backend used by config loader.
- Risks: Adding/removing config keys requires synchronized updates across manager struct offsets and parser functions.
- Study notes: Offset-based mapping (`offsetof(Manager, ...)`) means struct field renames/reorders must be kept in sync carefully.

