# Research: sources/base-system/polkit/meson_post_install.py

Source group: `group-004325-90d6d9c6f886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/polkit/.dir-locals.el`
- Purpose: Editor-local Emacs setting for this directory.
- Important symbols/configuration: `c-mode` sets `indent-tabs-mode` to `nil` (spaces, no tabs).
- Dependencies: Emacs `.dir-locals` support.
- Integration role: Keeps C formatting consistent across contributors.
- Risks: Non-Emacs users won’t get this enforcement; style can still drift.
- Study notes: Confirms historical project preference against tab indentation.

### `sources/base-system/polkit/.git`
- Purpose: Git metadata pointer file (submodule/worktree-style indirection).
- Important symbols/configuration: `gitdir: ../../../.git/modules/sources/base-system/polkit`.
- Dependencies: Parent repository’s `.git/modules/...` layout.
- Integration role: Indicates this directory is tracked as a nested Git module in the larger repo.
- Risks: Moving/copying this directory standalone breaks Git operations unless `.git/modules/...` exists.
- Study notes: Treat this tree as managed from the top-level repo, not as an independent clone.

### `sources/base-system/polkit/.gitignore`
- Purpose: Ignore generated/autotools/build/test artifacts.
- Important symbols/configuration: Extensive ignores for `Makefile*`, `configure*`, `autom4te.cache`, `po/*.mo`, tags, swap files, `*.gcda/gcno`, etc.
- Dependencies: Build tool outputs from autotools + gettext + testing tooling.
- Integration role: Keeps VCS clean during local builds and legacy tooling runs.
- Risks: Broad patterns can hide unexpectedly generated files worth reviewing.
- Study notes: Presence of many autotools ignores is historical; build is now Meson-driven.

### `sources/base-system/polkit/.gitlab-ci.yml`
- Purpose: GitLab CI pipeline for build/test/install and docs pages.
- Important symbols/configuration:
  - Fedora container image.
  - `DEPENDENCIES` includes compiler/toolchain, dbus, pam, systemd, introspection, mozjs/duktape.
  - `build_stable` runs `meson setup`, `compile`, `test`, `install` (including `DESTDIR` install).
  - `pages` builds gtk-doc HTML and publishes on tags.
  - Workflow runs on MR events and pushes.
- Dependencies: Fedora `dnf`; Meson/Ninja; system libraries (glib/dbus/systemd/pam/js engines).
- Integration role: CI quality gate and release-doc publishing path.
- Risks:
  - Dependency drift: CI lists `pkgconfig(mozjs-91)` while current build files reference newer mozjs series.
  - `fedora:latest` can cause non-reproducible breakage over time.
- Study notes: CI validates full install path, not just compilation.

### `sources/base-system/polkit/.packit.yaml`
- Purpose: Packit automation config for Fedora/Copr packaging.
- Important symbols/configuration:
  - `specfile_path: polkit.spec`.
  - Syncs `.packit.yaml` and `polkit.spec`.
  - `post-upstream-clone` downloads Rawhide `polkit.spec` and `polkit.sysusers`, strips `Patch*` lines via `sed`.
  - Copr build job triggers on pull requests for `fedora-all`.
- Dependencies: Packit service, `wget`, `sed`, Fedora dist-git URLs.
- Integration role: Bridges upstream repo state to downstream Fedora build/testing.
- Risks:
  - External URL dependency can fail or change format.
  - Removing all `Patch*` lines may drop downstream fixes unexpectedly.
- Study notes: Packaging flow is downstream-centric rather than keeping spec maintained in-tree.

### `sources/base-system/polkit/AUTHORS`
- Purpose: Traditional contributor list placeholder.
- Important symbols/configuration: Empty file.
- Dependencies: None.
- Integration role: Minimal; superseded by Git history/NEWS acknowledgements.
- Risks: Attribution expectations may be unmet if consumers rely on this file.
- Study notes: Contributor credits appear in `NEWS.md` instead.

### `sources/base-system/polkit/COPYING`
- Purpose: Project license text.
- Important symbols/configuration: GNU Library General Public License v2 (LGPL-2.0-or-later style language).
- Dependencies: Legal/distribution compliance workflows.
- Integration role: Governs redistribution, linking, modification obligations.
- Risks: Any mismatch with source headers/spec metadata would be a compliance issue.
- Study notes: Check packaging metadata and headers for license consistency with this canonical text.

### `sources/base-system/polkit/ChangeLog`
- Purpose: Legacy change log placeholder.
- Important symbols/configuration: Empty file.
- Dependencies: None.
- Integration role: Effectively replaced by `NEWS.md` + VCS history.
- Risks: Tools expecting GNU-style ChangeLog entries get no data.
- Study notes: For release history, use `NEWS.md`.

### `sources/base-system/polkit/HACKING.md`
- Purpose: Contributor workflow and coding guidance.
- Important symbols/configuration:
  - Git usage conventions (clone/pull/push/diff).
  - Commit message format rules (lowercase first line, body expectations).
  - Style guidance: follow existing style, document APIs with gtk-doc.
  - Security-minded parsing guidance and CoC link.
- Dependencies: Git workflow, mailing-list review culture, gtk-doc practices.
- Integration role: Maintainer expectations for contributions.
- Risks: Contains legacy freedesktop hosting references; may not match current repo hosting flow.
- Study notes: Useful for commit hygiene expectations even if SCM URLs are outdated.

### `sources/base-system/polkit/NEWS.md`
- Purpose: Release notes and historical changelog (security + build/runtime changes).
- Important symbols/configuration:
  - Newest documented release shown: `polkit 124` (Jan 17, 2024).
  - Repeated build requirement blocks (glib/gio/gobject, JS engine choices, pam/session tracking, meson).
  - Major security history includes multiple CVE fixes and behavior hardening.
  - Documents transitions: autotools removal, JS engine updates, systemd/sysusers/pidfd work.
- Dependencies: Reflects upstream release and security process.
- Integration role: Primary narrative for version evolution and migration decisions.
- Risks:
  - Very long file with mixed formatting eras; easy to miss critical compatibility/security notes.
  - Versioning mismatch risk with build metadata (see `meson.build` version 125).
- Study notes: High-value for threat modeling and upgrade impact analysis.

### `sources/base-system/polkit/README.md`
- Purpose: Repository status notice.
- Important symbols/configuration: Declares migration to `https://github.com/polkit-org/polkit` and states this instance is archived.
- Dependencies: Upstream hosting move.
- Integration role: Signals this tree may be historical snapshot/vendor mirror.
- Risks: Local edits here may not reflect active upstream unless manually synced.
- Study notes: For active development context, consult the migrated upstream repo.

### `sources/base-system/polkit/meson.build`
- Purpose: Top-level Meson build configuration for polkit.
- Important symbols/configuration:
  - Project: `version: '125'`, `license: 'LGPL2+'`, C project with C++17 default option.
  - Core dirs/paths: `pk_api_name` (`polkit-1`), install dirs, private lib dir.
  - Feature toggles: JS engine (`duktape`/`mozjs`), `libs-only`, `authfw`, session tracking, docs/tests/examples/introspection.
  - Dependency checks: glib/gio/gobject, expat, dbus, pam/shadow, systemd/elogind, JS backend.
  - Generates `config.h` and runs `meson_post_install.py` unless `libs-only`.
- Dependencies: Meson, C toolchain, GLib stack, dbus, expat, PAM/crypt, systemd/elogind/ConsoleKit, selected JS engine.
- Integration role: Central build orchestration feeding all subdirs (`actions`, `data`, `src`, `docs`, `po`, optional `test`).
- Risks:
  - Potential logic bug: `systemd_sysusers_dir` uses `systemd_dep` even in non-`libsystemd-login` branch where it may be unset.
  - Option surface mismatch: `authfw` includes `bsdauth` in options but build logic only handles `pam`/`shadow`.
  - Metadata drift: bug-report URL still points to GitLab while README says repo migrated.
- Study notes: This file is the key entry point for portability/security feature gates; read with `meson_options.txt` together.

### `sources/base-system/polkit/meson_options.txt`
- Purpose: Defines user-facing Meson configuration options.
- Important symbols/configuration:
  - Session tracking combo: `libsystemd-login|libelogind|ConsoleKit`.
  - Security/runtime knobs: `polkitd_user`, `polkitd_uid`, `authfw`, `js_engine`.
  - Build scope knobs: `libs-only`, `examples`, `tests`, `introspection`, `gtk_doc`, `man`.
  - PAM path/module options and distro `os_type`.
- Dependencies: Consumed by `meson.build`; user/distributor build invocations.
- Integration role: Contract between packagers/build CI and actual build behavior.
- Risks:
  - Option choices can outpace implementation (e.g., `bsdauth` not clearly implemented in top-level logic).
- Study notes: This is the quickest map of supported build permutations.

### `sources/base-system/polkit/meson_post_install.py`
- Purpose: Post-install privilege/ownership fixups for security-sensitive files.
- Important symbols/configuration:
  - Resolves paths correctly with `DESTDIR` + `MESON_INSTALL_DESTDIR_PREFIX`.
  - Sets `pkexec` owner/mode to setuid root (`04755`).
  - Ensures `rules.d` exists with mode `0750`, owner `root`, group `polkitd` (when possible).
  - Sets `polkit-agent-helper-1` to setuid root (`04755`).
- Dependencies: Python 3 stdlib (`os`, `pwd`, `sys`), root privileges for effective chmod/chown.
- Integration role: Enforces post-install runtime security invariants not handled by plain install metadata alone.
- Risks:
  - Non-root installs only print warnings; package scripts must enforce final permissions.
  - Relies on `polkitd` user existing for group assignment.
- Study notes: Critical security file; incorrect packaging around this script can create privilege or functionality failures.

