# Research: sources/desktop/mutter/check-style.py

Source group: `group-011524-fe430ee96723`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/.editorconfig`
- **Purpose:** Repository-wide editor normalization for text/C/C/XML/Meson/Markdown.
- **Important symbols/config:** `root=true`; UTF-8, LF endings, trailing whitespace trim; C headers/sources use 2-space indent with `tab_width=8` for legacy tabs; Markdown line length capped at 80.
- **Dependencies:** Consumed by editor tooling that supports EditorConfig.
- **Integration role:** Keeps formatting consistent with style checks (notably `check-style.py`/`uncrustify`) and CI expectations.
- **Risks:** Contributors without EditorConfig support may introduce style drift.
- **Study notes:** C/Vala autoformat policy is partly encoded here and partly in `tools/uncrustify.cfg`.

## `sources/desktop/mutter/.git`
- **Purpose:** Declares this directory as a Git submodule working tree.
- **Important symbols/config:** `gitdir: ../../../.git/modules/sources/desktop/mutter`.
- **Dependencies:** Parent repo’s `.git/modules/...` storage layout.
- **Integration role:** Enables mutter to be tracked as nested repo in the larger research workspace.
- **Risks:** Broken/missing module metadata in superproject will make this checkout unusable.
- **Study notes:** Treat mutter history/branches as submodule state, not regular in-tree files.

## `sources/desktop/mutter/.gitignore`
- **Purpose:** Ignore local build/editor/runtime artifacts.
- **Important symbols/config:** Ignores swap files, tags, subproject dirs (`gvdb`, `sysprof`), Python cache, build dirs (`build`, `_build`, `builddir`), runtime dirs, VSCode config.
- **Dependencies:** Git ignore engine only.
- **Integration role:** Prevents noisy diffs and accidental commits from CI/dev outputs.
- **Risks:** Broad patterns like `build*` variants can hide unexpected generated state if naming overlaps.
- **Study notes:** Subproject directories are expected vendored/generated paths during builds.

## `sources/desktop/mutter/.gitlab-ci.yml`
- **Purpose:** Full GitLab CI pipeline definition for build/test/analyze/docs/deploy across architectures.
- **Important symbols/config:**
  - Includes freedesktop CI templates and GNOME components (release-service, gnomeos sysext).
  - Stages: `review -> prepare -> code-review -> build -> test -> analyze -> docs -> deploy`.
  - Core variables: `FDO_UPSTREAM_REPO`, `TARBALL_ARTIFACT_PATH`, Fedora image version/taging.
  - Reusable anchors/jobs: `.mutter.git-clone`, `.mutter.fedora@common`, `.build-mutter`, `.test-mutter-base`.
  - Extensive Meson options in build jobs (xwayland/native/kvm/profiler/etc).
- **Dependencies:** GitLab CI, freedesktop template jobs, Fedora container images, Meson/Ninja, GNOME infra scripts, external tools (`gcovr`, `ruff`, `mypy`, Coverity uploader).
- **Integration role:** Governs quality gates (style, python lint/type, compile matrix, tests incl. KVM), artifacts (coverage/docs/tarball), and release/documentation publishing.
- **Risks:**
  - High infra coupling (template refs, container tags, remote scripts) can break pipelines when external components change.
  - Complex clone/bootstrap logic increases fragility.
  - Manual/conditional rules can hide failures if jobs are skipped.
- **Study notes:** The CI file is also a build feature contract: Meson options used here indicate supported production/test modes.

## `sources/desktop/mutter/COPYING`
- **Purpose:** Repository license text (GNU GPL v2, with “or later” usage indicated elsewhere).
- **Important symbols/config:** Standard GPLv2 terms, redistribution/modification requirements, warranty disclaimer.
- **Dependencies:** Legal distribution/compliance processes.
- **Integration role:** Legal basis for source/binary redistribution and derivative work obligations.
- **Risks:** Compliance risk if downstream packaging omits source-offer obligations for binaries.
- **Study notes:** README states “GPL-2.0-or-later”; this file is canonical legal text body.

## `sources/desktop/mutter/README.md`
- **Purpose:** High-level project overview, contribution entry points, docs/API links.
- **Important symbols/config:** Defines mutter as Wayland display server/compositor with Xwayland support; points to key docs and API refs (`Meta`, `Clutter`, `Cogl`, `Mtk`).
- **Dependencies:** External documentation and GNOME infrastructure links.
- **Integration role:** Onboarding map connecting architecture, contribution workflow, and generated references.
- **Risks:** Drift vs current implementation (README claims can lag behind Meson/CI reality).
- **Study notes:** Mentions standalone run mainly for debugging; reinforces GNOME Shell as primary integration target.

## `sources/desktop/mutter/check-style.py`
- **Purpose:** Differential style checker/rewriter for changed C/H/Vala lines using `uncrustify`.
- **Important symbols/config:**
  - `Action` enum: `WRITE`, `PRINT`, `FILTER`.
  - `uncrustify_cfg = 'tools/uncrustify.cfg'`.
  - Diff parsing via `git diff -U0 --function-context`.
  - Chunk-level formatting by injecting/removing `INDENT-ON/OFF` markers.
  - Supports `--dry-run`, `--sha`, `--rewrite`.
- **Dependencies:** `git`, `uncrustify`, `diff`, `patch`; optional history rewrite flow uses `git add -p`, squash commit, hard reset.
- **Integration role:** Used in CI (`check-c-code-style`) and local rebases to enforce style on changed regions instead of whole files.
- **Risks:**
  - Mutates list while iterating (`chunks.remove(chunk)`), which is error-prone.
  - `--rewrite` path performs destructive git operations (`reset --hard`) if used carelessly.
  - Assumes Unix tools and patch applicability.
- **Study notes:** Script `chdir`s to its own directory, so config lookup is stable regardless of invocation path.

## `sources/desktop/mutter/config.h.meson`
- **Purpose:** Template for generated `config.h` compile-time feature macros.
- **Important symbols/config:** `#mesondefine` placeholders for package metadata, install paths, backend/features (`HAVE_*`), Xwayland capability flags, syscall/probing results.
- **Dependencies:** Populated by top-level `meson.build` via `configuration_data()`.
- **Integration role:** Central compile-time contract consumed by C sources for conditional code paths.
- **Risks:** Macro mismatch with real runtime/toolchain capabilities can cause feature miscompiles.
- **Study notes:** Especially important for Xwayland capability gates (`INITFD`, `LISTENFD`, `TERMINATE_DELAY`, byteswapped clients, EI portal).

## `sources/desktop/mutter/logo.svg`
- **Purpose:** Project/logo artwork asset.
- **Important symbols/config:** Gradient background (`#C061CB` to `#ffa348`), embedded child SVG glyph scaled by matrix transform, alpha-to-white filter.
- **Dependencies:** SVG renderers/tooling; includes Inkscape metadata.
- **Integration role:** Branding/documentation/UI asset, not build logic.
- **Risks:** Embedded nested SVG/filter usage may render differently in minimal SVG engines.
- **Study notes:** Asset is self-contained; no external image refs.

## `sources/desktop/mutter/meson.build`
- **Purpose:** Primary build orchestration for Mutter (project metadata, deps, feature checks, subdirs, summaries).
- **Important symbols/config:**
  - Project: `version: 50.1`, `license: GPL-2.0-or-later`, API version `libmutter_api_version = '18'`.
  - Large dependency matrix across GL/Wayland/X11/input/media/testing/profiling.
  - Feature gating logic for `xwayland`, `native_backend`, `udev`, `logind`, `remote_desktop`, `devkit`, tests, profiler.
  - Generates `config.h` from `config.h.meson`.
  - Sets strict compiler/linker flags and function/syscall capability probes.
  - Builds subdirs: `mtk`, `cogl`, `clutter`, `data`, `tools`, `src`, optional `mdk`, docs/man/reference.
- **Dependencies:** Meson >=1.5, C toolchain, GNOME/Wayland/X11 libs, optional sysprof/libadwaita/pipewire/etc, subproject `gvdb` (and sysprof fallback).
- **Integration role:** Single source of truth for what gets compiled and under which feature constraints; directly aligned with CI job options.
- **Risks:**
  - High feature-combinatorics complexity; subtle option combos can fail late.
  - Strict `-Werror` style flags increase portability friction across compilers.
  - Runtime behavior depends on detected external Xwayland capability flags.
- **Study notes:** `summary()` output at configure time is useful for diagnosing which feature path a given build actually took.

## `sources/desktop/mutter/meson.options`
- **Purpose:** Defines user-configurable Meson options and defaults.
- **Important symbols/config:** Options for rendering stack (`opengl/gles2/egl`), backends (`xwayland/logind/native_backend/udev`), features (`remote_desktop`, `profiler`, `fonts`, `devkit`), test toggles (`tests`, `mutter_tests`, `kvm_tests`, `tty_tests`, installed tests), and Xwayland behavior (`xwayland_path`, `xwayland_initfd`, grab rules).
- **Dependencies:** Consumed by `meson.build` for dependency resolution and compile-time macro generation.
- **Integration role:** External interface for packagers/CI/devs to shape build footprint and capabilities.
- **Risks:** Incompatible option combinations are possible; guarded in `meson.build` but still a common source of configure failures.
- **Study notes:** Defaults are generally feature-rich; minimal builds require deliberate option disabling.

## `sources/desktop/mutter/mutter.doap`
- **Purpose:** DOAP metadata for project identity, description, maintainers, and resources.
- **Important symbols/config:** Project name/desc, support/forum/download/bug URLs, language (`C`), authors and maintainers with GNOME user IDs.
- **Dependencies:** RDF/DOAP consumers in GNOME ecosystem tooling.
- **Integration role:** Discovery/metadata file, useful for catalogs and project governance visibility.
- **Risks:** Maintainer/contact info can go stale if not updated.
- **Study notes:** Descriptive text emphasizes historical Metacity/Clutter lineage and plugin extensibility.

