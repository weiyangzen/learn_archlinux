# Research: sources/desktop/flatpak/app/flatpak-builtins-build-import-bundle.c

Source group: `group-009650-fe843766cf77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/app/flatpak-builtins-build-bundle.c`
- **Purpose:** Implements `flatpak build-bundle`; exports a ref as either a Flatpak bundle (static-delta-based single file) or OCI image layout.
- **Important symbols/config:** `opt_oci`, `opt_from_commit`, `opt_gpg_file`, `opt_runtime_repo`, `opt_oci_layer_compress`; `build_bundle()`, `build_oci()`, `_repo_resolve_rev()`, `generate_labels()`.
- **Dependencies:** Heavy use of libostree (`ostree_repo_static_delta_generate`, commit reads), Flatpak OCI helpers (`flatpak_oci_registry_*`), AppStream XML helpers, GLib/GIO stream/file APIs, libarchive.
- **Integration role:** Sits at publish/export edge of the build pipeline; consumes repo commits and emits distributable artifacts, preserving metadata/icons/appdata and optional trust material.
- **Risks:** Legacy/unused option (`opt_oci_use_labels`), two artifact paths with different metadata encoding (bundle `a{sv}` vs OCI labels), and ref resolution fallback behavior across collection refs can surprise if duplicate ref names exist.
- **Study notes:** Compare emitted metadata keys (`ref`, `collection-id`, `gpg-keys`, `org.freedesktop.appstream.*`) against import/install paths to verify round-trip expectations.

### `sources/desktop/flatpak/app/flatpak-builtins-build-commit-from.c`
- **Purpose:** Implements `flatpak build-commit-from`; creates new commits in a destination repo from existing source commits, optionally pulling first.
- **Important symbols/config:** `opt_src_repo`, `opt_src_ref`, `opt_force`, `opt_endoflife*`, `opt_token_type`, `opt_extra_collection_ids`; `rewrite_delta()`, `get_subsets()`.
- **Dependencies:** libostree commit/pull/sign/transaction APIs, Flatpak repo transaction/update helpers, custom static-delta superblock rewriting logic.
- **Integration role:** Repository migration/retagging tool; rebinds refs/collection metadata while preserving tree content, then updates refs and optionally appstream/summary.
- **Risks:** Static delta rewrite is best-effort (failures logged and continued); detached metadata/signatures are not copied due hash changes; mutates `--end-of-life-rebase` strings in-place during parsing.
- **Study notes:** Key behavior is metadata normalization and rebinding (`ostree.collection-*`, `xa.ref`, `xa.from_commit`); review for compatibility with clients depending on collection refs.

### `sources/desktop/flatpak/app/flatpak-builtins-build-export.c`
- **Purpose:** Implements `flatpak build-export`; commits a build directory (`files`/`usr`/`export` + metadata) into an OSTree repo.
- **Important symbols/config:** `commit_filter()` (mode/uid/gid canonicalization + include/exclude), `validate_exports()`, `collect_extra_data()`, `opt_collection_id`, `opt_timestamp`.
- **Dependencies:** libostree mutable tree + commit APIs, Flatpak metadata/context helpers, desktop/icon/service validators, parse-datetime.
- **Integration role:** Main “publish build result” step after `build-finish`; writes commit metadata (`xa.*`, bindings, sizes, EOL/token/subsets) and optionally updates appstream/summary.
- **Risks:** Export validation is warning-heavy for some issues (doesn’t always fail), include/exclude semantics can unintentionally drop files, and timestamp override affects both commit and appstream generation timing.
- **Study notes:** Track distinction among app/runtime/extension commit roots (`files` vs `usr`), and inspect how `xa.extra-data-sources` is encoded.

### `sources/desktop/flatpak/app/flatpak-builtins-build-finish.c`
- **Purpose:** Implements `flatpak build-finish`; finalizes build dir by collecting exports and rewriting metadata/policies.
- **Important symbols/config:** `collect_exports()`, `update_metadata()`, options like `--command`, `--extension`, `--metadata`, `--no-inherit-permissions`, `--sdk`, `--runtime`.
- **Dependencies:** Flatpak context parsing/merge/save, filesystem copy/filter helpers, metadata constants, deploy lookup for runtime permission inheritance.
- **Integration role:** Bridge between build tree preparation and export; ensures exported desktop/icon/dbus assets and metadata are coherent.
- **Risks:** Auto command selection from `files/bin` can be ambiguous (`More than one executable found`), export filtering is strict on filename patterns/extensions, runtime inheritance silently degrades if runtime deploy is unavailable.
- **Study notes:** Understand export allowlist source (`flatpak_context_get_allowed_exports`) and how metadata override precedence works (existing metadata vs CLI options vs inherited context).

### `sources/desktop/flatpak/app/flatpak-builtins-build-import-bundle.c`
- **Purpose:** Implements `flatpak build-import-bundle`; imports Flatpak bundle or OCI image into a local repo.
- **Important symbols/config:** `opt_oci`, `opt_ref`, `import_bundle()`, `import_oci()`, post-import signing and summary/appstream update flags.
- **Dependencies:** Flatpak bundle/OCI image source pull helpers, libostree repo/sign APIs, repo update helpers.
- **Integration role:** Ingestion complement to `build-bundle`; supports offline or external artifact import into OSTree repository workflows.
- **Risks:** `--ref` override can remap imported payload to a different ref name; signature-addition tolerates “already exists” but otherwise fails hard.
- **Study notes:** Compare metadata trust semantics between bundle and OCI import paths (bundle metadata parse vs OCI `flatpak_pull_from_oci`).

### `sources/desktop/flatpak/app/flatpak-builtins-build-init.c`
- **Purpose:** Implements `flatpak build-init`; initializes a build directory structure and base metadata from installed SDK/runtime/app artifacts.
- **Important symbols/config:** `opt_type`, `opt_writable_sdk`, `opt_base*`, `opt_var`, `opt_sdk_extensions`; `ensure_extensions()`.
- **Dependencies:** Flatpak installed-ref resolution/deploy APIs, metadata key helpers, filesystem copy helpers, ref builders/parsers.
- **Integration role:** Entry point for local build environment bootstrap; produces `files/`, `var/`, optional `usr/`, `metadata`, `.gitignore`.
- **Risks:** Strong dependence on locally installed refs/extensions; partial extension installs are rejected in some cases; `--update` exits early (updates sdk/var, not full re-init path).
- **Study notes:** Distinguish app/runtime/extension initialization paths; extension mode supports app-as-parent runtime semantics and optional extension tag formatting.

### `sources/desktop/flatpak/app/flatpak-builtins-build-sign.c`
- **Purpose:** Implements `flatpak build-sign`; signs one or many app/runtime commits in a repo using provided GPG key IDs.
- **Important symbols/config:** `opt_runtime`, `opt_arch`, `opt_gpg_key_ids`; ref discovery via `flatpak_build_*_ref()` or scan all `app/` + `runtime/`.
- **Dependencies:** libostree ref listing/resolution/sign APIs, Flatpak ref validators/builders.
- **Integration role:** Post-publish trust step for repository commits.
- **Risks:** No key IDs is a hard error; broad signing mode (no ID arg) signs all app/runtime refs and can be operationally heavy.
- **Study notes:** Behavior on existing signatures is idempotent-style (ignores `G_IO_ERROR_EXISTS`).

### `sources/desktop/flatpak/app/flatpak-builtins-build-update-repo.c`
- **Purpose:** Implements `flatpak build-update-repo`; mutates repo metadata, regenerates appstream/summary, manages static deltas, and prunes unreachable objects.
- **Important symbols/config:** repo metadata options (`title/comment/icon/...`), `opt_collection_id`, `opt_generate_deltas`, `opt_static_delta_jobs`, `opt_prune*`, authenticator options.
- **Dependencies:** Flatpak repo setter/update APIs, libostree delta/list/pull-like operations, subprocess spawning for parallel delta generation.
- **Integration role:** Main maintenance command for a distributable Flatpak repository.
- **Risks:** Delta generation is parallelized by spawning self-processes and only waits for completion callbacks; subprocess failure handling is weak (no explicit exit-status validation in callback path). Collection ID changes are intentionally blocked once set.
- **Study notes:** Hidden `--generate-static-delta-*` flags implement worker mode; useful for tracing parent/child invocation model.

### `sources/desktop/flatpak/app/flatpak-builtins-build.c`
- **Purpose:** Implements `flatpak build`; runs a command inside the build sandbox with runtime/sdk/app mounts and computed permissions.
- **Important symbols/config:** `opt_runtime`, `opt_bind_mounts`, `opt_build_dir`, `opt_readonly`, `opt_with_appdir`; `find_matching_extension_group_in_metakey()`, `add_empty_font_dirs_xml()`.
- **Dependencies:** Flatpak run/bwrap/context subsystems, deploy metadata parsing, extension resolution, `execvpe` into bubblewrap.
- **Integration role:** Core developer execution environment for building/testing against SDK/runtime constraints.
- **Risks:** Bind mount parsing mutates option strings in place (`DEST=SRC` split), extension-point disambiguation can fail when multiple tagged points exist, and runtime customization (`usr`) materially changes sandbox setup.
- **Study notes:** Follow run-flag composition and env construction (`flatpak_run_add_*`) to understand why behavior differs from normal `flatpak run`.

### `sources/desktop/flatpak/app/flatpak-builtins-config.c`
- **Purpose:** Implements `flatpak config`; list/get/set/unset selected configuration keys with validation/printing transforms.
- **Important symbols/config:** `ConfigKey keys[]` currently includes `languages`, `extra-languages`, `report-os-info`; parsers `parse_lang()`, `parse_locale()`, `parse_boolean()`.
- **Dependencies:** FlatpakDir config getters/setters, locale helper validators, option parser dispatch.
- **Integration role:** Small CLI for persistent per-installation config values.
- **Risks:** `unset_config()` passes `argv[2]` to `flatpak_dir_set_config()` while argc is validated as 2, which looks like an out-of-bounds/undefined-behavior bug; likely intended to pass `NULL`.
- **Study notes:** Validation is intentionally strict on locale/language formats; `*all*` maps to empty string for `languages`.

### `sources/desktop/flatpak/app/flatpak-builtins-create-usb.c`
- **Purpose:** Implements `flatpak create-usb`; copies installed refs and required related/runtime/appstream metadata into an archive-mode OSTree repo on removable media.
- **Important symbols/config:** `CommitAndSubpaths`, `add_related()`, `add_runtime()`, `ostree_create_usb()`, `opt_allow_partial`, `opt_destination_repo`.
- **Dependencies:** FlatpakDir/deploy/remote-state helpers, collection-ref APIs, libostree pull-with-options/summary APIs, low-level dirfd/stat helpers.
- **Integration role:** Offline/P2P distribution path; transforms local installs into portable repository media.
- **Risks:** Requires collection IDs on source remotes; extra-data refs are omitted or rejected; partial installs produce warnings (or accepted with `--allow-partial`), so resulting USB content may be intentionally incomplete.
- **Study notes:** Subpath handling is key (`/metadata` + `/files/<subpath>`); command enforces all requested refs come from the same installation.

