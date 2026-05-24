# Research: sources/desktop/flatpak/common/flatpak-parental-controls-private.h

Source group: `group-009658-a2412112a180`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/common/flatpak-json-oci.c`
- **Purpose:** Implements Flatpak’s OCI JSON model types (manifest, index, image config, signature payloads, index query response) plus helper constructors/copy/free and parse entry points.
- **Important symbols/config:** `flatpak_arch_to_oci_arch()`, `flatpak_oci_versioned_from_json()`, `flatpak_oci_manifest_*`, `flatpak_oci_index_*`, `flatpak_oci_image_*`; many `FlatpakJsonProp` tables define field mappings and strict/optional behavior.
- **Dependencies:** GLib/GObject, JSON-GLib via `flatpak-json` layer, OSTree commit helpers for label export.
- **Integration role:** Core data layer used by registry/pull/mirror code to convert OCI JSON blobs to typed objects and back.
- **Risks:** `flatpak_oci_index_get_manifest_for_arch()` does `strcmp()` on `platform.architecture` without null guard; potential crash on malformed entries. Default new image arch is hardcoded `"arm64"` (surprising default unless caller always overrides).

### `sources/desktop/flatpak/common/flatpak-json-private.h`
- **Purpose:** Declares generic JSON marshalling schema system (`FlatpakJson` base + `FlatpakJsonProp` descriptors/macros).
- **Important symbols/config:** `FlatpakJsonPropType`, `FlatpakJsonPropFlags`, property macros (`FLATPAK_JSON_*_PROP`), class fields `props` and `mediatype`.
- **Dependencies:** JSON-GLib, GObject.
- **Integration role:** Contract used by all typed JSON objects (`flatpak-json-oci.c` and others) to declaratively define parse/serialize behavior.
- **Risks:** Macro-heavy offset/type-size tricks (`sizeof (**((_struct *)0)->_field)`) are powerful but easy to misuse when structs change.

### `sources/desktop/flatpak/common/flatpak-json.c`
- **Purpose:** Implements schema-driven demarshal/marshal between JSON nodes and `FlatpakJson`-derived structs.
- **Important symbols/config:** `demarshal()`, `marshal()`, `flatpak_json_from_node()/to_node()`, `_from_bytes/_from_stream/_to_bytes`.
- **Dependencies:** JSON-GLib, GLib containers, `flatpak-utils-private` for `flatpak_fail`.
- **Integration role:** Shared serialization engine beneath OCI manifest/index/image/signature parsing.
- **Risks:** Strict-struct check appears keyed off `struct_props->flags` (first child prop) rather than container property flags, which can make strictness fragile. `STRUCTV` parse may return partially populated arrays on error by design (caller must handle failures carefully).

### `sources/desktop/flatpak/common/flatpak-locale-utils-private.h`
- **Purpose:** Internal API for collecting locale/language preferences from environment and D-Bus services.
- **Important symbols/config:** `flatpak_get_system_locales()`, `flatpak_get_user_locales()`, test-exposed helper methods for locale1/accounts proxies.
- **Dependencies:** GIO D-Bus.
- **Integration role:** Supplies locale subsets used by Flatpak locale extension/autodownload logic.
- **Risks:** Private header exposes low-level D-Bus internals “for regression tests”; accidental production use could lock behavior to specific service semantics.

### `sources/desktop/flatpak/common/flatpak-locale-utils.c`
- **Purpose:** Computes language lists from locale categories, `org.freedesktop.locale1`, and `org.freedesktop.Accounts`.
- **Important symbols/config:** locale category list, `flatpak_get_lang_from_locale()`, fallback logic from `GetUsersLanguages` to per-user scanning, one-time caches via `g_once_init_enter`.
- **Dependencies:** GLib/GIO D-Bus, helper utils (`flatpak_g_ptr_array_contains_string`, sort comparator).
- **Integration role:** Produces canonical language arrays for system/user context.
- **Risks:** Synchronous D-Bus calls on system bus can block; cached results won’t update if locale/account language changes during process lifetime.

### `sources/desktop/flatpak/common/flatpak-metadata-private.h`
- **Purpose:** Central constant definitions for Flatpak metadata groups/keys (`flatpak-metadata(5)` vocabulary).
- **Important symbols/config:** group/key macros for `Application`, `Runtime`, `Context`, `Instance`, extension groups, extra data, bus policy, DConf, USB devices.
- **Dependencies:** GLib, libglnx include only.
- **Integration role:** Reduces string drift and typo risk across parser/writer/policy code.
- **Risks:** Pure macro set; semantic drift can occur if spec evolves but constants are reused blindly.

### `sources/desktop/flatpak/common/flatpak-oci-registry-private.h`
- **Purpose:** Internal API for OCI registry abstraction, blob I/O, layer writer, delta application, summary/appstream generation, pull/mirror flows.
- **Important symbols/config:** `FlatpakOciRegistry`, `FlatpakOciLayerWriter`, `FlatpakOciWriteLayerFlags_ZSTD`, `flatpak_pull_from_oci()`, `flatpak_mirror_image_from_oci()`.
- **Dependencies:** GLib/GIO, OSTree, archive, Flatpak HTTP/image-source utilities, OCI JSON types.
- **Integration role:** Main interface boundary between OCI transport/storage and higher-level Flatpak repo operations.
- **Risks:** Large API surface with many ownership/cancellable/error conventions; misuse can cause subtle resource or integrity bugs.

### `sources/desktop/flatpak/common/flatpak-oci-registry.c`
- **Purpose:** Full OCI backend implementation for local layout, remote Docker Registry v2 access, auth token retrieval, blob verification, layer compression, delta patching, index->summary/appstream translation, and pull/mirror into OSTree.
- **Important symbols/config:** `flatpak_oci_registry_ensure_local/remote`, `get_digest_subpath`, `flatpak_oci_registry_download_blob/mirror_blob`, `FlatpakOciLayerWriter`, delta opcodes (`DELTA_OP_*`), `flatpak_oci_index_make_summary()`, `flatpak_pull_from_oci()`.
- **Dependencies:** GLib/GIO, libarchive, OSTree, zstd/zlib converters, Flatpak HTTP/cert/URI/XML/variant subsystems.
- **Integration role:** Critical execution path for OCI-based installs/updates and OCI index ingestion for remotes.
- **Risks:** High complexity and mixed local/remote branches; correctness depends on digest checks and media-type assumptions. Some return-site style issues (`return FALSE` in `char *` function) and unusual control-flow patterns increase maintenance risk.
- **Study notes:** Trace pull flow in order: `load_versioned` -> manifest/config validation -> optional delta resolution -> layer import/checksum -> OSTree commit/transaction.

### `sources/desktop/flatpak/common/flatpak-oci-signatures-private.h`
- **Purpose:** Declares signature container + load/save/verify APIs for OCI signatures.
- **Important symbols/config:** `FlatpakOciSignatures`, `flatpak_oci_signatures_verify()`, `flatpak_remote_has_gpg_key()`.
- **Dependencies:** GLib/GIO, OSTree, OCI JSON signature type.
- **Integration role:** Verification hook used by OCI pull/mirror paths before accepting content.
- **Risks:** Verification policy depends on remote keyring presence; callers must understand “no keyring => verification skipped”.

### `sources/desktop/flatpak/common/flatpak-oci-signatures.c`
- **Purpose:** Implements detached signature set management and GPGME verification for OCI simple-signing payloads.
- **Important symbols/config:** `flatpak_oci_verify_signature()`, `signature_is_valid()`, `reference_strip_tag_and_digest()`, `flatpak_oci_signatures_verify()`.
- **Dependencies:** GPGME, GLib/GIO, OSTree repo keyring files, URI parsing.
- **Integration role:** Security gate ensuring signed identity+digest match expected registry/repository/digest.
- **Risks:** If remote has no trusted keyring, verification is intentionally bypassed. Signature check validates signed payload and identity/digest but payload-to-installed-content linkage relies on caller checks.

### `sources/desktop/flatpak/common/flatpak-parental-controls-private.h`
- **Purpose:** Private declaration for OARS-based parental control check function.
- **Important symbols/config:** `flatpak_oars_check_rating()`.
- **Dependencies:** libmalcontent (`MctAppFilter`), GLib.
- **Integration role:** Lets installation/search logic filter apps against system parental policy.
- **Risks:** Compile-time include guard enforces inclusion via `<flatpak.h>`; private API usage outside intended scope will break ABI expectations.

### `sources/desktop/flatpak/common/flatpak-parental-controls.c`
- **Purpose:** Compares AppStream OARS ratings against user policy from malcontent.
- **Important symbols/config:** `app_filter_oars_value_from_appdata()`, `flatpak_oars_check_rating()`, supported schemes `oars-1.0`/`oars-1.1`.
- **Dependencies:** GLib/GIO, libmalcontent.
- **Integration role:** Runtime policy enforcement: deny installs/usages when app rating exceeds allowed level or unknowns conflict with policy.
- **Risks:** Unknown/unsupported content-rating scheme is rejected; this is safe-default but can cause conservative false negatives.

### `sources/desktop/flatpak/common/flatpak-portal-error.c`
- **Purpose:** Registers Flatpak portal D-Bus error domain and mappings.
- **Important symbols/config:** `flatpak_error_entries[]`, `flatpak_portal_error_quark()`.
- **Dependencies:** GIO D-Bus error API.
- **Integration role:** Ensures typed `GError` conversion for `org.freedesktop.portal.Error.*` names.
- **Risks:** Static mapping must stay in sync with portal-side error names/codes.

### `sources/desktop/flatpak/common/flatpak-portal-error.h`
- **Purpose:** Public enum/error-domain declaration for portal errors.
- **Important symbols/config:** `FlatpakPortalError` enum, `FLATPAK_PORTAL_ERROR` macro, `flatpak_portal_error_quark()`.
- **Dependencies:** GLib.
- **Integration role:** Shared contract for callers handling portal failures.
- **Risks:** API consumers may depend on enum numeric stability; reordering would be breaking.

### `sources/desktop/flatpak/common/flatpak-progress-private.h`
- **Purpose:** Internal progress tracking API covering generic progress, extra-data downloads, and OCI pull progress plumbing.
- **Important symbols/config:** `FlatpakProgress` type, `FlatpakMainContext`, update interval macro (`FLATPAK_DEFAULT_UPDATE_INTERVAL_MS`), OCI-specific update methods.
- **Dependencies:** GObject, OSTree async progress, Flatpak installation API.
- **Integration role:** Bridges backend transfer/import state to user-visible callbacks.
- **Risks:** Typo-like macro name `FLATKPAK_MAIN_CONTEXT_INIT` may be intentional legacy but is easy to misuse; thread/main-context coordination must be followed to avoid stalled UI updates.

