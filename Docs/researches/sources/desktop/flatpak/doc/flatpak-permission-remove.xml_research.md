# Research: sources/desktop/flatpak/doc/flatpak-permission-remove.xml

Source group: `group-009669-08f31baa7129`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/doc/flatpak-metadata.xml`
- **Purpose**: Manpage (`flatpak-metadata(5)`) defining the `.ini` schema for app/runtime metadata and effective runtime sandbox config (`/.flatpak-info`).
- **Important symbols/config**: Core groups include `[Application]/[Runtime]`, `[Context]`, `[Environment]`, bus policy groups, extension groups, `[Extra Data]`, `[USB Devices]`, plus runtime-generated `[Instance]`. Strong version gating is embedded (`Available since ...`), including newer conditional permission syntax `if:PERMISSION:CONDITION` and explicit deny `!permission`.
- **Dependencies**: Tied to `flatpak run`, `flatpak override`, extension resolution, D-Bus filtering, portals, OSTree commits, host mount paths (`/run/host/*`), and kernel/path APIs (e.g., `openat2` guidance for `host-root`).
- **Integration role**: This is the canonical contract that CLI/manifests/overrides map onto; many other docs here (notably `flatpak-override`) reference it.
- **Risks**: Complex precedence/back-compat behavior (conditional + unconditional grants), very broad permissions (`host`, `host-root`, `devices=all`) can defeat sandbox intent, and feature availability depends heavily on Flatpak version.

## FILE: `sources/desktop/flatpak/doc/flatpak-override.xml`
- **Purpose**: Manpage (`flatpak-override(1)`) for user/admin overrides of app-declared sandbox requirements.
- **Important symbols/config**: Option families mirror `[Context]` and policy groups: `--share/--unshare/--share-if`, `--socket/--socket-if/--nosocket`, `--device/--device-if`, `--allow/--allow-if`, `--filesystem/--nofilesystem`, bus name permissions, env mutation, generic `--add-policy/--remove-policy`, `--persist`, `--reset`, `--show`.
- **Dependencies**: Depends on metadata schema in `flatpak-metadata(5)`; writes override files under `$XDG_DATA_HOME/flatpak/overrides` (user mode) and supports system installations.
- **Integration role**: Main post-install control point for sandbox tuning without rebuilding manifests.
- **Risks**: Layering and precedence are easy to misread (global vs per-app, manifest vs override). `--nofilesystem` semantics are non-trivial; conditional options require newer Flatpak (1.17).

## FILE: `sources/desktop/flatpak/doc/flatpak-permission-remove.xml`
- **Purpose**: Manpage (`flatpak-permission-remove(1)`) for deleting permission-store entries.
- **Important symbols/config**: Positional `TABLE ID [APP_ID]`; optional app scoping.
- **Dependencies**: Operates on Flatpak permission store used by portals; table formats are portal-specific.
- **Integration role**: Low-level mutable operation complementing `permission-set/show/reset` and `permissions`.
- **Risks**: Table/ID format is not self-describing here; incorrect tuples can remove the wrong dynamic permission entry.

## FILE: `sources/desktop/flatpak/doc/flatpak-permission-reset.xml`
- **Purpose**: Manpage (`flatpak-permission-reset(1)`) to clear all permission-store entries for one app or all apps.
- **Important symbols/config**: `APP_ID` or `--all`.
- **Dependencies**: Portal-backed permission store.
- **Integration role**: Bulk cleanup/recovery path for dynamic portal grants.
- **Risks**: `--all` is destructive at user experience level (resets trust/grants across apps).

## FILE: `sources/desktop/flatpak/doc/flatpak-permission-set.xml`
- **Purpose**: Manpage (`flatpak-permission-set(1)`) to write/update portal permission-store entries.
- **Important symbols/config**: `TABLE ID APP_ID [PERMISSION...]`; optional `--data=DATA` serialized GVariant payload.
- **Dependencies**: Portal table schemas; GVariant serialization requirements.
- **Integration role**: Authoritative write path for dynamic permission decisions (manual/admin tooling).
- **Risks**: Schema mismatch or malformed GVariant can create invalid/ignored policy state; semantics differ per table.

## FILE: `sources/desktop/flatpak/doc/flatpak-permission-show.xml`
- **Purpose**: Manpage (`flatpak-permission-show(1)`) to list dynamic permissions for one app.
- **Important symbols/config**: `APP_ID` only; basic verbosity flags.
- **Dependencies**: Permission store/portal table data.
- **Integration role**: Focused inspection command before/after set/remove/reset.
- **Risks**: Output interpretation still requires portal-specific table knowledge not described here.

## FILE: `sources/desktop/flatpak/doc/flatpak-permissions.xml`
- **Purpose**: Manpage (`flatpak-permissions(1)`) to enumerate permission store globally, per table, or per object ID.
- **Important symbols/config**: Optional `TABLE` and `ID` narrow scope.
- **Dependencies**: Shared permission store; portal-defined entry formats.
- **Integration role**: Discovery/index command for dynamic permissions; feeds into targeted `permission-*` operations.
- **Risks**: Broad listing can be noisy; semantics remain portal-specific.

## FILE: `sources/desktop/flatpak/doc/flatpak-pin.xml`
- **Purpose**: Manpage (`flatpak-pin(1)`) for runtime pinning to prevent auto-uninstall of unused runtimes.
- **Important symbols/config**: Pattern-based matching (partial refs, `*` wildcard), `--remove` to unpin; only runtimes are pinnable.
- **Dependencies**: Flatpak uninstall/update cleanup logic and runtime dependency model.
- **Integration role**: Retention policy control, especially for dev/testing runtimes.
- **Risks**: Over-broad patterns can retain too much disk usage; misunderstood pattern scope may miss intended refs.

## FILE: `sources/desktop/flatpak/doc/flatpak-preinstall.xml`
- **Purpose**: Manpage (`flatpak-preinstall(1)`) for OS-vendor-managed “preinstalled” app/runtime synchronization.
- **Important symbols/config**: `.preinstall` INI files in `/usr/share/flatpak/preinstall.d/` and `/etc/flatpak/preinstall.d/`; group `[Flatpak Preinstall NAME]` keys: `Install`, `Branch`, `IsRuntime`, `CollectionID`.
- **Dependencies**: OS startup automation (`flatpak preinstall -y`), install/update/deploy pipeline, remotes/collections.
- **Integration role**: Distribution integration layer for default curated Flatpak set with future drift management.
- **Risks**: Misconfigured preinstall entries can cause repeated install/remove churn; user opt-out behavior must be respected operationally.

## FILE: `sources/desktop/flatpak/doc/flatpak-ps.xml`
- **Purpose**: Manpage (`flatpak-ps(1)`) listing running Flatpak instances.
- **Important symbols/config**: `--columns` with selectable fields (instance/app/runtime/commit/pids/activity flags) and ellipsization modifiers.
- **Dependencies**: Runtime instance tracking under `/run/user/$UID/.flatpak/$INSTANCE/info`.
- **Integration role**: Runtime observability/debugging entrypoint.
- **Risks**: PID interpretation (wrapper vs child sandbox process) can mislead diagnostics if not distinguished.

## FILE: `sources/desktop/flatpak/doc/flatpak-remote-add.xml`
- **Purpose**: Manpage (`flatpak-remote-add(1)`) to register new remotes from repo URLs or `.flatpakrepo` descriptors.
- **Important symbols/config**: Trust/auth controls (`--no-gpg-verify`, `--gpg-import`, authenticator options), behavior controls (`--prio`, `--subset`, `--no-enumerate`, `--no-use-for-deps`, `--disable`, filters, redirect handling).
- **Dependencies**: Remote config storage, OSTree/OCI transport, GPG trust material, optional authenticators.
- **Integration role**: Primary onboarding command for software sources.
- **Risks**: Disabling GPG or misusing filters/subsets can create security or availability issues; remote priority affects dependency resolution outcomes.

## FILE: `sources/desktop/flatpak/doc/flatpak-remote-delete.xml`
- **Purpose**: Manpage (`flatpak-remote-delete(1)`) removing a configured remote.
- **Important symbols/config**: Installation-target selectors and `--force`.
- **Dependencies**: Remote registry and installed refs that may originate from that remote.
- **Integration role**: Source lifecycle cleanup.
- **Risks**: Forced deletion can orphan update paths for installed apps/runtimes.

## FILE: `sources/desktop/flatpak/doc/flatpak-remote-info.xml`
- **Purpose**: Manpage (`flatpak-remote-info(1)`) for metadata/details on a remote ref (app/runtime).
- **Important symbols/config**: Scope/type selectors (`--app`, `--runtime`, `--arch`, `--commit`, `--log`), machine-readable selectors (`--show-ref/commit/parent/metadata`), `--cached`.
- **Dependencies**: Remote summaries/metadata, local cache, ref resolution logic.
- **Integration role**: Pre-install auditing and scripting-friendly ref introspection.
- **Risks**: `--cached` may return stale data; ref ambiguity if type/arch not explicit.

## FILE: `sources/desktop/flatpak/doc/flatpak-remote-ls.xml`
- **Purpose**: Manpage (`flatpak-remote-ls(1)`) listing available refs from one/all remotes.
- **Important symbols/config**: Filters (`--app`, `--runtime`, `--updates`, `--arch`, `--app-runtime`), detail columns, `--all` to include normally hidden refs (locales/debug/secondary arches).
- **Dependencies**: Remote metadata, installed configuration, cache when `--cached` is used.
- **Integration role**: Discovery/search surface for available content.
- **Risks**: Default hidden entries can mask relevant refs unless `--all` is used; cached mode can hide recent changes.

## FILE: `sources/desktop/flatpak/doc/flatpak-remote-modify.xml`
- **Purpose**: Manpage (`flatpak-remote-modify(1)`) mutating properties of an existing remote.
- **Important symbols/config**: Trust toggles, priority/enumeration/dependency flags, descriptive metadata fields, collection-id/url, filter path, redirect/authenticator controls.
- **Dependencies**: Same remote config model as add/delete and `flatpak-remote(5)` schema.
- **Integration role**: Post-onboarding remote governance without re-adding remote.
- **Risks**: Incorrect trust or redirect settings can break updates or reduce integrity guarantees.

## FILE: `sources/desktop/flatpak/doc/flatpak-remote.xml`
- **Purpose**: Manpage (`flatpak-remote(5)`) documenting remote config file schema.
- **Important symbols/config**: Location of config (`$installation/repo/config`), `[remote "NAME"]` sections; OSTree keys (`url`, `gpg-verify`, `gpg-verify-summary`, `collection-id`) plus Flatpak `xa.*` keys (`xa.disable`, `xa.prio`, `xa.noenumerate`, UI metadata, signature lookaside, etc.).
- **Dependencies**: OSTree configuration semantics, OCI extension URL form (`oci+https://...`), container cert paths, remote management commands.
- **Integration role**: Ground truth config contract underlying `remote-add/modify/remotes`.
- **Risks**: Manual edits can drift from command-managed state; subtle interactions (`collection-id` vs summary verification) affect security/P2P behavior.

## FILE: `sources/desktop/flatpak/doc/flatpak-remotes.xml`
- **Purpose**: Manpage (`flatpak-remotes(1)`) listing configured remotes in priority order.
- **Important symbols/config**: Installation selectors, `--show-details`, `--show-disabled`, `--columns` with fields (name/url/priority/filter/options/metadata).
- **Dependencies**: Remote config registry and merged user/system views.
- **Integration role**: Inventory/diagnostic command for source configuration.
- **Risks**: Mixed user/system context can confuse ownership of a remote unless scoped explicitly.

## FILE: `sources/desktop/flatpak/doc/flatpak-repair.xml`
- **Purpose**: Manpage (`flatpak-repair(1)`) for repository integrity remediation (scan, remove invalid refs/objects, prune, reinstall missing deployments).
- **Important symbols/config**: `--dry-run`, `--reinstall-all`, installation selectors; explicit note requiring root for system install repair.
- **Dependencies**: OSTree object store integrity and deployment metadata.
- **Integration role**: Recovery workflow for corrupted/inconsistent installations.
- **Risks**: Potentially heavy/slow and state-changing; running on wrong installation scope or without backup awareness may surprise users.

## FILE: `sources/desktop/flatpak/doc/flatpak-repo.xml`
- **Purpose**: Manpage (`flatpak-repo(1)`) for inspecting local repositories.
- **Important symbols/config**: Read-oriented views: `--info`, `--branches`, `--metadata=BRANCH`, `--commits=BRANCH`.
- **Dependencies**: Local OSTree repo layout; related tools `flatpak build-update-repo` and `ostree`.
- **Integration role**: Local repo introspection bridge between Flatpak CLI and lower-level OSTree operations.
- **Risks**: Primarily observational, but users may expect mutation capabilities that this command does not provide.

