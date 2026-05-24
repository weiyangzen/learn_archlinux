# Research: sources/desktop/flatpak/tests/test-extension-branch-follow.sh

Source group: `group-009720-e24df19109f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/tests/test-exports.c`

- **Purpose:** Deep unit/integration tests for `FlatpakContext` + `FlatpakExports` behavior, especially filesystem permission parsing, metadata round-trip, and generated bubblewrap argument sequences.
- **Important symbols/configuration:**  
  `assert_next_is_*` helpers (validate bwrap argv shape), `test_empty_context`, `test_full_context`, `test_filesystems`, `test_full`, distro-shaped host export tests (`test_exports_arch/fedora/debian/...`), `reserved_filesystems`, `test_exports_unusual`.
- **Dependencies:** GLib test framework, internal Flatpak private APIs (`flatpak-context-private.h`, `flatpak-exports-private.h`, `flatpak-bwrap-private.h`), `libglnx`, testlib isolated test dir utilities.
- **Integration role:** Guards sandbox mount policy correctness and compatibility across host layouts; validates metadata serialization semantics consumed by CLI/runtime.
- **Risks:** Heavy reliance on exact bwrap argument ordering and host-like path topology; brittle if mount planning logic/order changes intentionally. Some behavior explicitly “tolerate either way” indicates evolving contract.
- **Study notes:** Good map of supported filesystem token grammar (including negation/reset cases) and security-sensitive reserved path blocking.

## `sources/desktop/flatpak/tests/test-extension-branch-follow.sh`

- **Purpose:** Verifies extension branch follow behavior when app metadata changes extension `version` (1.0 -> 2.0).
- **Important symbols/configuration:** `make_extension`, app metadata `[Extension org.test.Extension]` with `no-autodownload=true`, update flow via `${FLATPAK} update`.
- **Dependencies:** `libtest.sh`, local ostree repo, `make-test-runtime.sh`, Flatpak CLI.
- **Integration role:** Ensures app updates can pull matching extension branch automatically.
- **Risks:** Uses grep on `flatpak list --runtime` output formatting; susceptible to output format changes.
- **Study notes:** Minimal TAP (`1..1`) smoke test focused on branch-tracking regression coverage.

## `sources/desktop/flatpak/tests/test-extensions.sh`

- **Purpose:** Validates runtime/app extension resolution rules: explicit `version`, `subdirectories=true`, multi-version matching, and non-matching exclusions.
- **Important symbols/configuration:** `add_extensions` writes many `[Extension ...]` stanzas (`versions=...`, `subdirectories=true`), `make_extension`, assertions for `/usr` then `/app`.
- **Dependencies:** `libtest.sh`, test runtime/app builders, Flatpak install/update/run.
- **Integration role:** Confirms extension mount layout and version selection logic used by deployed apps and runtimes.
- **Risks:** Many assumptions on extension naming/layout; can be noisy to debug when one extension rule changes.
- **Study notes:** Strong reference for precedence between branch names and `versions` list in subdir extension schemes.

## `sources/desktop/flatpak/tests/test-extra-data.sh`

- **Purpose:** Tests Extra Data downloads for OSTree and OCI installs, plus `[Extra Data] NoRuntime=true` flow when helper exists.
- **Important symbols/configuration:** `EXTRA_DATA_URL/SIZE/SHA256`, `--extra-data=...`, local HTTP server, OCI registry server/client, conditional `apply-extra-static` path.
- **Dependencies:** `libtest.sh`, `curl`, `sha256sum`, Python test servers, Flatpak OCI/bundle commands.
- **Integration role:** Verifies integrity-checked external payload retrieval and application during install.
- **Risks:** Network/timing sensitivity (local HTTP), optional branch (`NoRuntime`) skipped depending on build artifact presence.
- **Study notes:** Useful end-to-end example of generating exact extra-data tuple from live download metadata.

## `sources/desktop/flatpak/tests/test-history.sh`

- **Purpose:** Validates `flatpak history` records expected operations and excludes appstream-only updates.
- **Important symbols/configuration:** `HISTORY_START_TIME`, system installation config in `installations.d`, text and JSON output diffs with exact expected sequences.
- **Dependencies:** `libtest.sh`, systemd journal (`logger`, `journalctl`), revokefs/fuse and libsystemd availability.
- **Integration role:** Protects audit/history correctness for install/update/uninstall/remote operations.
- **Risks:** Depends on journal availability and deterministic ordering; one cleanup filename appears mismatched (`history-inst.conf` vs created `history-installation.conf`).
- **Study notes:** Strong template for idempotent history tests (`--since` + fixed columns).

## `sources/desktop/flatpak/tests/test-http-utils.sh`

- **Purpose:** Tests HTTP cache/revalidation/compression behavior of `httpcache` helper.
- **Important symbols/configuration:** `assert_ok/assert_cached/assert_304`, query flags (`max-age`, `no-cache`, `etag`, `modified-time`), xattr/no-xattr branches.
- **Dependencies:** `libtest.sh`, local HTTP test server, `httpcache` test binary, `setfattr`, `gunzip`.
- **Integration role:** Covers transport/cache correctness underpinning metadata/content fetch paths.
- **Risks:** Environment-dependent xattr support; cleanup trap likely buggy (`rm -rf xattrs_tempdir` literal instead of variable).
- **Study notes:** Good focused matrix for cache lifetime vs validator-based revalidation.

## `sources/desktop/flatpak/tests/test-info.sh`

- **Purpose:** Verifies `flatpak info` flags and output fields, including escaping/security regression (CVE-2023-28101).
- **Important symbols/configuration:** checks for `-rcos`, `--show-metadata`, permissions, location, runtime/sdk/extensions, `--file-access=home`.
- **Dependencies:** `libtest.sh`, installed test app/runtime.
- **Integration role:** Protects CLI output contracts consumed by users/scripts.
- **Risks:** Regex assertions tied to exact output text structure.
- **Study notes:** Compact checklist of high-value `info` modes.

## `sources/desktop/flatpak/tests/test-instance.c`

- **Purpose:** Tests instance garbage collection and secure claiming/reuse of per-app temp directories.
- **Important symbols/configuration:** `test_gc`, `hold-lock` subprocess, lock `.ref` files, `flatpak_instance_get_all`, `flatpak_instance_claim_per_app_temp_directory`.
- **Dependencies:** GLib, libglnx, flatpak instance private API, filesystem + symlink semantics.
- **Integration role:** Enforces stale-instance cleanup and temp-dir hardening against symlink/path attacks.
- **Risks:** Race/timing/file timestamp manipulation; some checks are conditional on host setup (root-owned path).
- **Study notes:** Security-oriented path validation cases are extensive and worth reusing for threat-model reviews.

## `sources/desktop/flatpak/tests/test-locale-utils.c`

- **Purpose:** Tests locale/language discovery utilities and normalization helpers.
- **Important symbols/configuration:** `flatpak_get_system_locales`, `flatpak_get_user_locales`, `flatpak_get_lang_from_locale`, accountsservice/localed DBus queries.
- **Dependencies:** GLib/GIO DBus, locale-utils private API, host DBus services.
- **Integration role:** Validates language list generation used for locale extension decisions.
- **Risks:** DBus-service availability variability; some tests informational/skip-heavy.
- **Study notes:** `lang_from_locale` table clearly documents accepted locale string forms and expected language extraction.

## `sources/desktop/flatpak/tests/test-metadata-validation.sh`

- **Purpose:** Security/regression tests for metadata integrity and validation during install (summary vs commit metadata).
- **Important symbols/configuration:** `create_app` modes (`hidden`, `invalid`, `mismatch`, `no-xametadata`, `no-cache-in-summary`), direct `ostree commit` with `xa.metadata`.
- **Dependencies:** `libtest.sh`, ostree CLI internals, Flatpak install path.
- **Integration role:** Prevents malicious/ambiguous metadata installs (includes CVE-2021-43860 coverage).
- **Risks:** Relies on specific error message text; custom malformed metadata generation could be fragile across parser changes.
- **Study notes:** Clear matrix of failure sources: missing metadata, invalid metadata, summary/commit mismatch.

## `sources/desktop/flatpak/tests/test-oci-registry.sh`

- **Purpose:** End-to-end OCI registry integration suite: listing, appstream/icons, install/update/delete, bundles, origin remotes, signatures.
- **Important symbols/configuration:** optional HTTPS+mTLS cert generation, fake OCI registry server/client, `remote-add oci+...`, detached icons, zstd layers, signature lookaside.
- **Dependencies:** `libtest.sh`, Python registry scripts, `openssl`, `jq`, Flatpak OCI support.
- **Integration role:** Core regression coverage for OCI remote lifecycle and trust model.
- **Risks:** Large, stateful flow with many external tools; susceptible to environmental flakiness and output-format drift.
- **Study notes:** Excellent reference for OCI signature scenarios (missing/wrong/correct key and update-time revalidation).

## `sources/desktop/flatpak/tests/test-oci.sh`

- **Purpose:** Basic OCI bundle export/import/install checks including `oci:` and `oci-archive:` installs.
- **Important symbols/configuration:** bundle layout assertions, digest extraction from `index.json`/manifest, `build-import-bundle --oci`.
- **Dependencies:** `libtest.sh`, ostree, Flatpak build/import/install commands.
- **Integration role:** Sanity test for offline OCI artifact handling.
- **Risks:** Parsing JSON via grep/sed is brittle.
- **Study notes:** Useful minimal path for validating OCI artifact correctness without registry complexity.

## `sources/desktop/flatpak/tests/test-override.sh`

- **Purpose:** Comprehensive tests for `flatpak override` semantics: sockets/devices/shares/features/env/filesystem/DBus policies/runtime flags.
- **Important symbols/configuration:** `reset_overrides`, `--env-fd`, filesystem reset semantics (`host:reset`), precedence tests with `flatpak run --nofilesystem`, leak checks via `/proc/1/cmdline`.
- **Dependencies:** `libtest.sh`, working bwrap/revokefs, runtime host capabilities (Wayland, `/dev/dri`).
- **Integration role:** Protects user/system override behavior and security-sensitive env/file access handling.
- **Risks:** Very broad and environment-dependent; numerous message-string assertions; duplicate `reset_overrides` call suggests minor script hygiene issue.
- **Study notes:** Best source for understanding override precedence and `--nofilesystem` cancellation rules.

## `sources/desktop/flatpak/tests/test-portal-impl.c`

- **Purpose:** Minimal mock portal implementation exposing `org.freedesktop.impl.portal.Access` for tests.
- **Important symbols/configuration:** hardcoded `AccessDialog` handler returns allow (`response=0`), manual `GDBusInterfaceInfo` descriptors, bus name `org.freedesktop.impl.portal.desktop.test`.
- **Dependencies:** GIO DBus main loop.
- **Integration role:** Test double for portal-dependent flows without real desktop portal stack.
- **Risks:** No shutdown path (runs main loop forever), intentionally narrow method coverage.
- **Study notes:** Good compact example of manual DBus interface registration in C without generated skeletons.

## `sources/desktop/flatpak/tests/test-portal.c`

- **Purpose:** Tests `flatpak-portal` process behavior: startup/help, DBus spawn API, fd passing, `--replace`.
- **Important symbols/configuration:** fixture with private test DBus daemon, `fixture_start_portal`, `portal_flatpak_call_spawn_sync`, spawn-exited signal checks, fd map gap tests.
- **Dependencies:** GLib/GIO, generated portal DBus client (`portal_flatpak_proxy_*`), mock-flatpak helper binary.
- **Integration role:** Validates portal API contract and process replacement semantics.
- **Risks:** Async/event-loop synchronization complexity; fd tests can be platform-fragile.
- **Study notes:** Strong reference for robust name-ownership waiting and fd-map validation strategy.

## `sources/desktop/flatpak/tests/test-preinstall.sh`

- **Purpose:** Tests `flatpak preinstall` policy processing from `/usr` + `/etc` preinstall snippets, including branch/collection overrides and sideload fallback.
- **Important symbols/configuration:** `.preinstall` files (`Install=false`, `Branch=devel`, `CollectionID=...`), preinstalled mark `xa.preinstalled`, multiple repos (`test`, `test2`), sideload repo with broken network URLs.
- **Dependencies:** `libtest.sh`, collections-enabled config, Flatpak repo/app builders.
- **Integration role:** Ensures declarative preinstall policy is applied idempotently and precedence rules are correct.
- **Risks:** Highly stateful multi-step script; depends on prior mark/unmark behavior and remote setup consistency.
- **Study notes:** Valuable for understanding preinstall override precedence (`/etc` over `/usr`) and “user-uninstalled but marked preinstalled” behavior.

## `sources/desktop/flatpak/tests/test-prune.sh`

- **Purpose:** Verifies prune behavior (`build-update-repo --prune`) for depth and reachability, including handling of `.commitmeta2`.
- **Important symbols/configuration:** recursive `create_commit`, object counting (`*.filez`, `*.dirtree`, `*.commit`, `*.dirmeta`, `*.commitmeta2`), comparisons across original vs incremental repos.
- **Dependencies:** `libtest.sh`, ostree repo internals and CLI.
- **Integration role:** Guards storage GC correctness and parity with `ostree prune`.
- **Risks:** Depends on object accounting assumptions and file pattern stability; shell counting can break if object layout changes.
- **Study notes:** Good quantitative model of object sharing/uniqueness per synthetic commit.

## `sources/desktop/flatpak/tests/test-repair.sh`

- **Purpose:** Tests `flatpak repair` recovering missing object files and preserving pin state during `--reinstall-all`.
- **Important symbols/configuration:** deliberate deletion of known object hash, dry-run vs actual repair, pin diff before/after.
- **Dependencies:** `libtest.sh`, Flatpak repo/object paths.
- **Integration role:** Ensures repair is safe, effective, and does not mutate unrelated policy state.
- **Risks:** Hardcoded object checksum depends on test artifact consistency.
- **Study notes:** Simple but high-value regression for data integrity and operational safety.

## `sources/desktop/flatpak/tests/test-repo.sh`

- **Purpose:** Large integration suite for repo/remotes lifecycle: GPG trust, appstream, install/update/uninstall, filters, flatpakref/repo parsing, EOL/EOL-rebase, redirect URL/key rotation, collection behaviors.
- **Important symbols/configuration:** many remote modes (`test`, no-gpg, wrong-gpg, alt key), `remote-*` command matrix, version requirement apps, filter backup behavior, EOL metadata flows, branch/runtime transitions.
- **Dependencies:** `libtest.sh`, ostree, GPG tooling/material, collections toggles, HTTP-served repos.
- **Integration role:** Central behavioral contract test for client-repo interactions and policy handling.
- **Risks:** Very broad and long; brittle against CLI text/output changes and subtle environmental differences.
- **Study notes:** Primary reference for expected Flatpak remote semantics and upgrade/rebase edge-case handling.

## `sources/desktop/flatpak/tests/test-run-custom.sh`

- **Purpose:** Tests `flatpak run` custom mount/input options (`--app-path/fd`, `--usr-path/fd`, `--bind-fd`, `--ro-bind-fd`) and parent-path visibility constraints.
- **Important symbols/configuration:** stable branch baseline plus custom repo artifacts (`CUSTOM` marker), command-path assertions (`/app`, `/usr`, `/run/parent/...`), fd leak audit via `/proc/self/fd`.
- **Dependencies:** `libtest.sh`, bwrap/revokefs, test app/runtime builders.
- **Integration role:** Validates advanced runtime override surfaces and fd-handling safety.
- **Risks:** File descriptor lifecycle sensitivity; path-based assertions assume specific mount topology.
- **Study notes:** Strong practical coverage of precedence between default deployment content and custom app/usr sources.

