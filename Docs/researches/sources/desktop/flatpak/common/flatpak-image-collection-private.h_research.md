# Research: sources/desktop/flatpak/common/flatpak-image-collection-private.h

Source group: `group-009656-36db94ad84e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/common/flatpak-dir-private.h`
- **Purpose:** Core private contract for `FlatpakDir`/`FlatpakDeploy`; defines most internal install/update/pull/remote/repo operations.
- **Important symbols/config:** `FLATPAK_DEPLOY_VERSION_CURRENT` history (0–4), many helper flag enums (`FlatpakHelper*Flags`), `FlatpakRemoteState` cache/snapshot model, `FlatpakPullFlags`, storage/filter enums, deploy-data `GVariant` format string.
- **Dependencies:** Heavy coupling to GLib/GIO, OSTree, `libglnx`, and multiple Flatpak private modules (context, refs, variants, progress, OCI image source/collection types).
- **Integration role:** Central hub used by CLI/transaction/helper layers; abstracts user/system installations, remotes, appstream, sideload repos, OCI-backed refs, deploy state, and lock/prune/trigger flows.
- **Risks:** Very large API surface increases regression risk; many flags and optional params can create behavior matrix complexity; ownership/error handling must stay consistent (`GError**`, ref/unref, autoptr cleanup).
- **Study notes:** Trace call paths by workflow (`install`/`update`/`remove`/`remote`), and map `FlatpakRemoteState` lifecycle first to understand caching, summary/index use, and sideload/OCI fallback order.

### `sources/desktop/flatpak/common/flatpak-dir-utils-private.h`
- **Purpose:** Private helper declarations around resolving deployed refs and runtime extensions across installations.
- **Important symbols/config:** `FlatpakExtension` struct (priority, tmpfs need, unmaintained marker); lookup/list helpers (`flatpak_find_*`, `flatpak_list_*`, `flatpak_list_extensions`).
- **Dependencies:** `flatpak-ref-utils-private.h`, `libglnx`, `FlatpakDir`/`FlatpakDeploy` from dir-private API.
- **Integration role:** Convenience layer for code needing “find this ref/files/deploy regardless of user vs system location.”
- **Risks:** Implicit cross-install search order may hide conflicts; extension metadata interpretation depends on keyfile correctness.
- **Study notes:** Pair with `flatpak-dir-utils.c` to confirm exact precedence and fallback behavior.

### `sources/desktop/flatpak/common/flatpak-dir-utils.c`
- **Purpose:** Implements cross-install ref discovery, unmaintained extension discovery, and extension list/materialization logic.
- **Important symbols/config:** `flatpak_list_deployed_refs()`, `flatpak_find_deploy_dir_for_ref()`, `flatpak_find_current_ref()`, `flatpak_extension_new()`, `add_extension()`, `flatpak_list_extensions()`.
- **Dependencies:** `FlatpakDir` APIs, metadata constants, decomposed refs, keyfiles, repo/deploy-data readers.
- **Integration role:** Bridges metadata extension declarations to concrete mounted extension candidates (including subdirectory locale-style extensions).
- **Risks:** Silent skipping on parse/load failures can hide missing extensions; mixed maintained/unmaintained code paths are easy to regress; priority resolution affects runtime composition.
- **Study notes:** Verify extension ordering (`priority` descending) and “prefer full extension over subdirectory extension” behavior during debugging.

### `sources/desktop/flatpak/common/flatpak-docker-reference-private.h`
- **Purpose:** Private interface for parsing/holding Docker-style image references.
- **Important symbols/config:** Opaque `FlatpakDockerReference`, parse/getters for URI/repository/tag/digest, autoptr cleanup.
- **Dependencies:** GLib only.
- **Integration role:** Used by OCI image-source loading when handling `docker://...` locations.
- **Risks:** Interface is minimal; all validation quality depends on `.c` parser behavior.
- **Study notes:** Read with `flatpak-image-source.c` usage to see required parse guarantees.

### `sources/desktop/flatpak/common/flatpak-docker-reference.c`
- **Purpose:** Parses Docker references into domain URI + repository + optional tag/digest.
- **Important symbols/config:** Regexes for tag/digest (`TAG`, `DIGEST`, `REMAINDER_TAG_AND_DIGEST_RE`), strict domain requirement, no default domain normalization.
- **Dependencies:** GLib regex and Flatpak error helpers.
- **Integration role:** Canonicalizes input for OCI registry calls; feeds repository/tag/digest selection logic.
- **Risks:** Requires explicit domain; references users expect to work in Docker CLI style may be rejected; parser asserts regex match then does additional semantic checks.
- **Study notes:** Behavior intentionally simpler than containers/image; good place to inspect if user reports “docker reference not accepted.”

### `sources/desktop/flatpak/common/flatpak-enum-types.c.template`
- **Purpose:** `glib-mkenums` template for generating runtime `GType` registration of enums/flags.
- **Important symbols/config:** `@enum_name@_get_type()`, `g_once_init_enter/leave`, value table generation.
- **Dependencies:** GLib type system and generated enum metadata.
- **Integration role:** Supports introspection and enum type usage throughout Flatpak objects/APIs.
- **Risks:** Template drift can break generated type registration project-wide.
- **Study notes:** Mostly build-time plumbing; verify generated outputs if enum changes behave oddly.

### `sources/desktop/flatpak/common/flatpak-enum-types.h.template`
- **Purpose:** Header template for generated enum type declarations/macros.
- **Important symbols/config:** `FLATPAK_EXTERN GType ..._get_type()`, `..._TYPE_...` macros.
- **Dependencies:** GObject headers.
- **Integration role:** Public/private headers include generated enum type macros for reflection and property specs.
- **Risks:** Bad template affects all generated enum declarations.
- **Study notes:** End-guard comment references `__GIO_ENUM_TYPES_H__` (cosmetic mismatch only).

### `sources/desktop/flatpak/common/flatpak-error.c`
- **Purpose:** Documentation anchor for Flatpak error section; no functional implementation here.
- **Important symbols/config:** Notes that error quark implementation lives in `common/flatpak-utils.c`.
- **Dependencies:** Includes `flatpak-error.h`, GIO.
- **Integration role:** Keeps API docs near `FlatpakError` while core common code owns actual error domain function.
- **Risks:** Easy confusion when searching for `flatpak_error_quark()` definition.
- **Study notes:** Treat as doc-only file.

### `sources/desktop/flatpak/common/flatpak-error.h`
- **Purpose:** Defines public `FlatpakError` enum and `FLATPAK_ERROR` domain macro.
- **Important symbols/config:** Guard against direct include, explicit error list with “Since” annotations, `flatpak_error_quark()` declaration.
- **Dependencies:** GLib; included via `<flatpak.h>`.
- **Integration role:** Shared error contract across library and CLI-facing operations.
- **Risks:** Comment warns enum list must stay synced with `common/flatpak-utils.c`; mismatches break error mapping.
- **Study notes:** Useful taxonomy when classifying failures in transactions and remote operations.

### `sources/desktop/flatpak/common/flatpak-exports-private.h`
- **Purpose:** Private API for building filesystem exposure policy translated into bubblewrap args.
- **Important symbols/config:** `FlatpakFilesystemMode`, `FlatpakExports` API (`add_path_expose/tmpfs/dir`, host etc/os/root exposure), test flags (`AUTOFS`), `flatpak_abs_usrmerged_dirs`.
- **Dependencies:** `flatpak-bwrap-private.h`, `libglnx`.
- **Integration role:** Encodes sandbox mount visibility policy from permissions/metadata into executable namespace setup.
- **Risks:** Path exposure semantics are security-sensitive; wrong mode escalation can overexpose host FS.
- **Study notes:** Pair with `.c` for symlink, reserved-path, and autofs handling.

### `sources/desktop/flatpak/common/flatpak-exports.c`
- **Purpose:** Implements path export resolution and conversion into bubblewrap mount/symlink/tmpfs operations.
- **Important symbols/config:** `dont_export_in`, fake modes (`FAKE_MODE_DIR/TMPFS/SYMLINK`), `_exports_path_expose()`, `flatpak_exports_append_bwrap_args()`, autofs timeout probe via fork/select.
- **Dependencies:** POSIX syscalls, GLib/GIO, `libglnx`, Flatpak utility helpers, bwrap builder.
- **Integration role:** Security-critical sandbox assembly step; mediates host path access visibility and mutability.
- **Risks:** Complex symlink/recursive resolution and autofs edge cases; host-root fd mock mode must avoid symlink escape; reserved-path checks are vital to prevent namespace corruption.
- **Study notes:** When debugging sandbox path behavior, inspect final hash entries then resulting bwrap args; this file defines effective policy.

### `sources/desktop/flatpak/common/flatpak-glib-backports-private.h`
- **Purpose:** Compatibility header supplying missing GLib APIs/macros/types for older GLib versions.
- **Important symbols/config:** Version-gated shims (`g_key_file_save_to_file`, `g_ptr_array_find_with_equal_func`, `g_ascii_string_to_unsigned`, `g_date_time_new_from_iso8601`, `g_hash_table_steal_extended`, `g_string_replace`, `g_set_str`, etc.).
- **Dependencies:** GLib/GIO/GUnixFDList, `libglnx`.
- **Integration role:** Lets core code use newer GLib-style APIs without raising minimum runtime/devel requirement.
- **Risks:** Divergence from upstream semantics on edge cases; heavy conditional compilation path complexity.
- **Study notes:** Always check GLib version guards when behavior differs between build environments.

### `sources/desktop/flatpak/common/flatpak-glib-backports.c`
- **Purpose:** Implements non-inline backports for numeric parsing, ISO8601 parsing, locale language expansion, ptr-array extend, and string replace.
- **Important symbols/config:** `g_ascii_string_to_unsigned()`, `flatpak_g_date_time_new_from_iso8601()`, `g_get_language_names_with_category()`, `g_ptr_array_extend()`, `g_string_replace()`.
- **Dependencies:** GLib internals behavior emulation, locale alias files, environment variables.
- **Integration role:** Runtime fallback layer used only when building against older GLib.
- **Risks:** Parsing/date/locale logic can subtly differ from native GLib; thread-local locale cache correctness matters.
- **Study notes:** If tests differ by distro/GLib version, this file is a prime suspect.

### `sources/desktop/flatpak/common/flatpak-image-collection-private.h`
- **Purpose:** Private GObject API representing a set of OCI-derived `FlatpakImageSource` entries.
- **Important symbols/config:** constructor `flatpak_image_collection_new(location)`, lookup by ref/digest, `get_sources()`.
- **Dependencies:** GLib/GIO, common types, image-source private API.
- **Integration role:** Sideload/OCI workflows can resolve refs against a preloaded collection rather than only remote summary.
- **Risks:** Location parsing contract (`oci:`/`oci-archive:`) must match callers.
- **Study notes:** Simple container API; behavior detail is in implementation.

### `sources/desktop/flatpak/common/flatpak-image-collection.c`
- **Purpose:** Loads an OCI registry/index from location and materializes image sources for each manifest.
- **Important symbols/config:** `flatpak_image_collection_new()` handles `oci:` and `oci-archive:`; skips bad manifests with info log; stores sources in refcounted `GPtrArray`.
- **Dependencies:** `flatpak-oci-registry-private.h`, image-source constructor.
- **Integration role:** Provides batch view of available OCI images for local/sideload reference resolution.
- **Risks:** Partial failure is non-fatal (entries dropped), so callers may see incomplete collections without hard errors.
- **Study notes:** Review logs when expected refs are missing; creation intentionally tolerant.

### `sources/desktop/flatpak/common/flatpak-image-source-private.h`
- **Purpose:** Private API for representing one Flatpak artifact embedded in OCI image metadata.
- **Important symbols/config:** Constructors for local/remote/location, accessors for registry/repository/digest/manifest/image config, Flatpak label getters, metadata synthesis (`make_fake_commit`, `make_summary_metadata`).
- **Dependencies:** Flatpak OCI types and GLib/GObject.
- **Integration role:** Bridge layer between OCI manifests/config labels and Flatpak commit/summary concepts.
- **Risks:** Assumes specific OCI labels (`org.flatpak.*`) exist and are valid; consumers depend on this translation.
- **Study notes:** Key file for understanding how OCI transport maps into Flatpak ref/commit model.

### `sources/desktop/flatpak/common/flatpak-image-source.c`
- **Purpose:** Implements OCI image loading/validation and extraction of Flatpak metadata from image labels; supports `oci:`, `oci-archive:`, and `docker://`.
- **Important symbols/config:** `flatpak_image_source_new*`, docker path uses `FlatpakDockerReference` + tag/digest resolution, strict `sha256:` checks, multi-arch index selection by host arch.
- **Dependencies:** OCI registry/index/manifest/image helpers, Docker reference parser, OSTree checksum helpers, Flatpak error helpers.
- **Integration role:** Core of OCI-backed pull/install path and remote-state sideload image support.
- **Risks:** Label absence (`org.flatpak.ref`) is fatal; docker parsing and digest resolution branch complexity; fake commit generation is metadata-only approximation.
- **Study notes:** For OCI issues, inspect constructor path chosen and whether digest came from explicit digest, tag manifest hash, or arch-selected index descriptor.

### `sources/desktop/flatpak/common/flatpak-installation-private.h`
- **Purpose:** Private bridge between public `FlatpakInstallation` object and internal `FlatpakDir`.
- **Important symbols/config:** `flatpak_installation_get_dir()`, clone variants, constructor `flatpak_installation_new_for_dir()`.
- **Dependencies:** public installation API + internal dir API.
- **Integration role:** Encapsulates internal storage/repo mechanics behind public installation abstraction.
- **Risks:** Incorrect clone/ensure semantics can cause stale or uninitialized dir usage.
- **Study notes:** Useful entry point when tracking transitions between public API calls and internal `FlatpakDir` operations.

