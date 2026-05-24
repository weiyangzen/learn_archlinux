# Research: sources/desktop/flatpak/common/flatpak-dir.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/flatpak/common/flatpak-dir.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/flatpak/common/flatpak-dir.c/chunk-9c29149e58a2-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/flatpak/common/flatpak-dir.c/chunk-9c29149e58a2-00002-of-00003_research.md` |
| 3 | 524288-657209 | `Docs/researches/chunks/sources/desktop/flatpak/common/flatpak-dir.c/chunk-9c29149e58a2-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9c29149e58a2-00001-of-00003`

## `sources/desktop/flatpak/common/flatpak-dir.c` (chunk `00001/00003`)

### Purpose
Core implementation for Flatpak installation/repository management in libflatpak. This chunk shows the “plumbing” for:
- remote state/summary handling (OSTree + OCI),
- sideload resolution,
- config and installation discovery,
- deploy metadata lifecycle,
- appstream deployment/update,
- pull workflows (trusted/untrusted/local/system-helper paths),
- and system-helper D-Bus wrappers for privileged operations.

### Important symbols and configuration
- **Main types**
  - `FlatpakDir`: installation root state (`basedir`, `repo`, cache, filters, helper/session handles, user/system mode).
  - `FlatpakDeploy`: deployed ref wrapper (`dir`, `metadata`, override contexts, repo).
  - `FlatpakRemoteState`: remote cache state (summary/index/subsummaries, sideload repos/images, filter regexes, fetch errors).
- **Key constants**
  - Config and data dirs via env override: `FLATPAK_CONFIG_DIR`, `FLATPAK_DATA_DIR`, `FLATPAK_RUN_DIR`.
  - Install/remotes/preinstall dirs: `installations.d`, `remotes.d`, `preinstall.d`.
  - Cache/timeout constants: `SUMMARY_CACHE_TIMEOUT_SEC`, `FILTER_MTIME_CHECK_TIMEOUT_MSEC`.
- **Compile-time feature gates**
  - `USE_SYSTEM_HELPER` (polkit + helper D-Bus path),
  - `HAVE_LIBMALCONTENT`,
  - `HAVE_LIBSYSTEMD`.
- **Locking**
  - Installation-level lock: `flatpak_dir_lock()` (`lock` file).
  - Repo object-lifetime lock: `flatpak_dir_repo_lock()` (`repo-lock` file, shared vs exclusive semantics).
  - Global config cache lock: `G_LOCK_DEFINE_STATIC(config_cache)`.

### Dependencies
- **GLib/GIO** for object model, filesystem, keyfiles, variants, D-Bus.
- **libostree** for repo/commit/summary/pull/signature operations.
- **Flatpak internal modules**: summary parsing, OCI registry/image source, appdata parsing, filters, logging, context/overrides, helper protocol.
- **Optional**: polkit/systemd/malcontent.

### Integration role
This file is a central coordinator between:
- **higher-level Flatpak operations** (install/update/deploy/config),
- **storage backends** (OSTree repo + OCI images),
- **transport** (HTTP session, sideload repos, local files),
- **privileged execution path** (system helper),
- **metadata/config policy** (filters, preinstall, override files, deploy metadata upgrades).

It also encodes compatibility behavior (summary version differences, deploy data upgrades, appstream branch fallback).

### Risks and sharp edges
- **Security/trust boundaries**
  - Untrusted local pulls require strict GPG/ref-binding checks; code enforces this but path complexity is high.
  - Extra-data download accepts only `http/https`; checksum/size validation is critical and implemented.
- **Concurrency/races**
  - Extensive lock use, but many code paths involve temp dirs, symlinks, and rename/syncfs ordering; regressions here could corrupt deploy/appstream state.
- **Compatibility complexity**
  - Multiple summary/cache formats (`xa.summary-version` 0/1), deploy metadata upgrades (<1/<3/<4), old/new appstream layouts.
- **System-helper split-brain risk**
  - Behavior differs in helper vs direct mode (cache dirs, repo writes, privilege boundaries); subtle divergence bugs are possible.
- **Error-path fragility**
  - Frequent partial operations with rollback/cleanup; missing cleanup can leak temp dirs or stale state (mitigated by cleanup helpers).

### Study notes
- This chunk includes many forward declarations whose implementations are likely in later chunks (`remote_fetch_*`, filter loading, child repo/registry creation, logging internals).
- The file is large and multi-domain; for deeper review, track flows separately:
  1. remote-state resolution and sideload precedence,
  2. repo initialization/migration and helper routing,
  3. pull/appstream pipelines and metadata verification.
- Chunk ends mid-function (`flatpak_dir_pull_untrusted_local`), so final untrusted-pull completion logic is not visible yet.

### Chunk 2: `chunk-9c29149e58a2-00002-of-00003`

### `sources/desktop/flatpak/common/flatpak-dir.c` (chunk `00002/00003`)

**Purpose in this chunk**
This segment implements most of Flatpak’s installation-state engine: deployment layout management, export rewriting/sanitization, install/update/uninstall orchestration, system-helper handoff, and remote summary/index fetching with cache/filter logic.

**Important symbols and configuration**
- `flatpak_dir_current_ref()`, `flatpak_dir_make_current_ref()`, `flatpak_dir_drop_current_ref()`: manage `app/<id>/current` symlink.
- `_flatpak_dir_list_refs_for_name()`, `flatpak_dir_list_refs*()`: enumerate deployed refs from filesystem layout (`active/deploy` presence).
- Runtime dependency mapping:
  - `flatpak_dir_get_runtime_app_map()`
  - `flatpak_dir_get_extension_app_map()`
  - `flatpak_dir_list_app_refs_with_runtime*()`
- Export hardening/rewriting:
  - `export_desktop_file()`, `export_ini_file()`, `export_mime_file()`
  - `rewrite_export_dir()`, `flatpak_rewrite_export_dir()`
  - `flatpak_export_dir()` symlink-exports allowed subdirs.
- Extra data handling:
  - `extract_extra_data()`: verifies detached metadata payload sizes/SHA256 before writing.
  - `apply_extra_data()`: runs `/app/bin/apply_extra` in constrained bwrap sandbox.
- Deploy lifecycle:
  - `flatpak_dir_deploy()`, `flatpak_dir_deploy_install()`, `flatpak_dir_deploy_update()`
  - `flatpak_dir_install()`, `flatpak_dir_update()`, `flatpak_dir_uninstall()`
- System-helper + secure pull paths:
  - child repos (`flatpak_dir_create_child_repo*()`), OCI child registry
  - revokefs-fuse setup/unmount/cancel helpers
- Remote metadata/summaries:
  - remote filters cache (`flatpak_dir_lookup_remote_filter()`)
  - summary/index/subsummary fetch+cache+verify (`flatpak_dir_remote_fetch_summary*()`)
  - `_flatpak_dir_get_remote_state()` and wrappers.
- Notable env/config knobs:
  - `FLATPAK_TRIGGERSDIR`, `FLATPAK_BINARY`, `FLATPAK_REVOKEFS_FUSE`, `FLATPAK_SYSTEM_HELPER_ON_SESSION`
  - repo config `core.add-remotes-config-dir`
  - remote GPG verify flags, remote disabled via empty URL.

**Dependencies**
- GLib/GIO (`GFile`, `GKeyFile`, `GVariant`, `GHashTable`, async/cancellable patterns).
- libostree (commit loading, checkout, refs, summary/signature verification, prune).
- bubblewrap process setup (`FlatpakBwrap`) and spawn utilities.
- libxml2 for MIME XML rewriting.
- Optional malcontent + polkit parental-controls gate.
- xdg-desktop-portal launcher artifacts (desktop/icon rename handling).

**Integration role**
This code is the central “state transition” layer between remote content and local installation tree. It bridges low-level ostree objects with Flatpak semantics: active deployment switching, exported desktop/runtime artifacts, policy checks, helper-mediated privileged operations, and remote summary/index intelligence used by higher install/update APIs.

**Risks and edge cases**
- Security-sensitive rewrite paths:
  - desktop `Exec=` transformation, `@@` forwarding markers, and quote handling must remain strict.
  - MIME rewriting intentionally strips `<magic>` and downweights globs to avoid host override abuse.
- Root/system-helper flows are high impact:
  - revokefs-fuse fallback to copy path can double disk usage.
  - `apply_extra_data()` runs scripts in sandbox but still handles root-owned paths/permissions.
- Concurrency/race complexity:
  - lock-based pruning/deploy interactions; stale temp dirs; file-iteration ENOENT races.
  - cached summary/filter staleness and mtime-based invalidation behavior.
- Policy bypass surface:
  - parental-controls checks are conditional on build flags/environment/service availability.
- Compatibility debt:
  - multiple fallback branches (OCI vs OSTree, index vs full summary, helper vs direct) increase test matrix.

**Study notes**
- Follow install/update critical paths first:
  - `flatpak_dir_install()` → pull strategy selection → helper/direct deploy.
  - `flatpak_dir_update()` mirrors same split with downgrade and subpath logic.
- Then read deployment internals:
  - `flatpak_dir_deploy()` for checkout, metadata validation, extra-data apply, exports, active switch.
- Finally read remote-state pipeline:
  - `_flatpak_dir_get_remote_state()` + summary/index/subsummary cache/verification chain.
- This chunk starts mid-function with downgrade timestamp guard and includes substantial policy/security logic; verify assumptions against chunk `00001`/`00003` for missing type definitions and helper utilities.

### Chunk 3: `chunk-9c29149e58a2-00003-of-00003`

## `sources/desktop/flatpak/common/flatpak-dir.c` (chunk `00003/00003`) Research Notes

**Purpose**
- Implements high-level `FlatpakDir` behaviors for:
  - Ref lookup/matching across remote, local repo, and installed deployments.
  - Remote configuration read/update/add/remove lifecycle.
  - Related extension discovery (remote and local) from metadata.
  - Cleanup routines (`undeployed refs`, `mirror refs`) and unused-runtime analysis.
  - Locale/mask/pin policy handling and journald logging.

**Important symbols and configuration**
- Ref matching/selection:
  - `find_matching_ref()`, `find_ref_for_refs_set()`
  - `flatpak_dir_find_remote_ref(s)()`, `flatpak_dir_find_local_refs()`, `flatpak_dir_find_installed_ref(s)()`
  - Arch precedence from `flatpak_get_arches()`; ambiguity handled by `fail_multiple_refs()`.
- Remote config getters (group: `remote "<name>"`):
  - `xa.title`, `xa.filter`, `xa.comment`, `xa.description`, `xa.homepage`, `xa.icon`
  - `xa.main-ref`, `xa.default-branch`, `xa.prio`, `xa.noenumerate`, `xa.nodeps`
  - `xa.disable`, `xa.subset`, `xa.default-token-type`, `collection-id`
  - OCI detection via URL prefix `oci+`.
- Remote mutation:
  - `flatpak_dir_modify_remote()`, `flatpak_dir_remove_remote()`, `flatpak_dir_create_origin_remote()`
  - Supports system-helper path and direct OSTree path.
  - Backs up filter file content if `xa.filter` points to an existing file.
- Ref file parsing:
  - `parse_ref_file()` validates version/url/name/branch/runtime/GPG and collection-ID hierarchy.
  - Collection ID requires GPG key material.
- Related refs:
  - `flatpak_dir_find_remote_related_for_metadata()`, `flatpak_dir_find_local_related_for_metadata()`
  - `add_related()` computes download/delete/autoprune/subpaths behavior.
  - Special handling for `.Debug` and `.Locale` extensions.
- Mask/pin:
  - `flatpak_dir_get_mask_regexp()` (`masked` config), `flatpak_dir_get_pin_regexp()` (`pinned` config).
- Unused refs analysis:
  - `find_used_refs()` traverses apps/runtimes/sdk/extensions (including shadowing user-dir effects).
  - `flatpak_dir_list_unused_refs()` supports `FLATPAK_DIR_FILTER_EOL` and `FLATPAK_DIR_FILTER_AUTOPRUNE`.

**Dependencies**
- Heavy GLib/GIO usage: `GHashTable`, `GPtrArray`, `GKeyFile`, `GRegex`, `GVariant`, `GBytes`, `GError`.
- OSTree integration: ref listing/resolution, remote config/write, collection refs, GPG import.
- Flatpak internal helpers: decomposed refs, deploy-data parsing, remote-state summary/index handling, filter matching, extension rules.
- Optional systemd journal integration (`HAVE_LIBSYSTEMD`) for structured operation logs.

**Integration role**
- Acts as a core orchestration layer between CLI/API operations and OSTree storage/config state.
- Encodes policy decisions used by install/update/prune/remove flows:
  - How to resolve ambiguous refs.
  - Which remotes are enumerable/dependency-eligible.
  - Which runtimes are considered “used” vs removable.
  - How remote metadata from summaries updates local remote config.

**Risks and edge cases**
- `flatpak_dir_modify_remote()` rollback is best-effort, not atomic if process exits mid-update.
- Missing config keys can imply strict defaults (`noenumerate/nodeps` getter paths default to `TRUE`).
- Disabled remote semantics include explicit `xa.disable` and empty URL; behavior depends on repo accessibility.
- Unused-ref analysis depends on metadata availability and correct shadowing interpretation; missing metadata can under-approximate dependencies.
- `noenumerate` remote ref filtering may hide refs unless locally present or matching `xa.main-ref`/its extensions.
- Automatic remote config update is gated by signature conditions in system-helper mode; unsigned summaries are ignored.

**Study notes**
- This chunk concentrates policy-heavy logic rather than low-level storage code; read alongside earlier `flatpak-dir.c` sections for state initialization and remote-state fetch path.
- For behavior validation, focus tests on:
  - ambiguity and arch-priority resolution,
  - `noenumerate`/`nodeps`/`disable` combinations,
  - unused-runtime traversal with user/system shadowing,
  - remote config auto-update and rollback paths.
