# Research: sources/graphics/wlroots/CONTRIBUTING.md

Source group: `group-022267-52f79013f5a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/.editorconfig`
- Purpose: Repository-wide editor formatting policy.
- Important symbols/configuration: `indent_style=tab`, `indent_size=4`, `max_line_length=100`, LF endings, UTF-8, trim trailing whitespace, final newline; XML override uses 2-space indentation; `/.git/**` unsets line length.
- Dependencies: Consumed by editors/IDEs with EditorConfig support.
- Integration role: Aligns contributor formatting with style guidance in `CONTRIBUTING.md`.
- Risks: Tooling mismatch (formatters ignoring tabs/line length) can create noisy diffs.
- Study notes: Confirms hard preference for tabs in C code, with XML exception only.

## `sources/graphics/wlroots/.git`
- Purpose: Marks this directory as a Git submodule worktree.
- Important symbols/configuration: `gitdir: ../../../.git/modules/sources/graphics/wlroots`.
- Dependencies: Parent repository Git metadata layout.
- Integration role: Ensures wlroots history/state is tracked as a nested module.
- Risks: Submodule pointer drift or missing module init breaks local operations.
- Study notes: Treat wlroots as independently versioned upstream source.

## `sources/graphics/wlroots/.gitignore`
- Purpose: Ignore vendored Meson wrap checkouts under `subprojects`.
- Important symbols/configuration: Ignore `/subprojects/*`, but keep `!/subprojects/*.wrap`.
- Dependencies: Meson wrap/fallback mechanism.
- Integration role: Keeps lock/descriptor files versioned while excluding downloaded sources.
- Risks: Missing `.wrap` updates can make dependency resolution non-reproducible.
- Study notes: Matches project `wrap_mode=nodownload` posture in build config.

## `sources/graphics/wlroots/.gitlab-ci.yml`
- Purpose: CI pipeline entrypoint for freedesktop GitLab.
- Important symbols/configuration: Includes external template `dalligi` multi config; defines `alpine`, `archlinux`, `freebsd` jobs extending `.dalligi`; Alpine enables `pages`.
- Dependencies: Remote CI template URL and `.dalligi` job contract.
- Integration role: Delegates most CI logic to shared template while selecting target environments.
- Risks: External template changes can alter CI behavior unexpectedly.
- Study notes: Platform coverage is explicitly cross-distro/OS via template-driven jobs.

## `sources/graphics/wlroots/.mailmap`
- Purpose: Canonicalizes contributor identities in Git history views.
- Important symbols/configuration: Maps alternate emails for Isaac Freund and Kirill Primak.
- Dependencies: Git tools (`shortlog`, `blame`, stats) honoring `.mailmap`.
- Integration role: Keeps contributor attribution clean across email changes.
- Risks: Incomplete mappings fragment contribution stats.
- Study notes: Relevant to release note generation via `git shortlog`.

## `sources/graphics/wlroots/CONTRIBUTING.md`
- Purpose: Full contribution workflow and project coding conventions.
- Important symbols/configuration: Linear “recipe-style” history; feature-branch flow; commit subject guidance (~50 chars); explicit review process; C11/POSIX preference; style rules (tabs, braces, ~100 columns); naming prefixes (`wlr_*`), constructor/destructor semantics (`init/create`, `finish/destroy`), Wayland resource lifecycle/inert-resource patterns.
- Dependencies: GitLab MR workflow, freedesktop CoC, Wayland/libwayland semantics, linked external references.
- Integration role: Social/technical contract for patches, API hygiene, and protocol-correct behavior.
- Risks: Noncompliance leads to review churn; resource-lifecycle mistakes can cause leaks/UAF in compositor protocol handling.
- Study notes: Critical doc for understanding intended object ownership and teardown rules.

## `sources/graphics/wlroots/LICENSE`
- Purpose: Project license terms.
- Important symbols/configuration: MIT license grant with warranty/liability disclaimer; copyrights include Drew DeVault, Jari Vetoniemi, contributors.
- Dependencies: None at build time.
- Integration role: Defines redistribution/modification legal boundaries for downstream compositors.
- Risks: Must preserve notice in substantial copies to remain compliant.
- Study notes: Confirms permissive reuse expectations.

## `sources/graphics/wlroots/README.md`
- Purpose: High-level project positioning and build prerequisites.
- Important symbols/configuration: Describes modular backends/renderers/protocol implementations; optional feature deps (GLES2, Vulkan, libinput, X11 stack, libseat, hwdata, libdisplay-info, libliftoff); Meson/Ninja build commands.
- Dependencies: Documents runtime/build dependency matrix.
- Integration role: Entry point for adopters deciding which wlroots modules to enable.
- Risks: Dependency version drift vs actual `meson.build` constraints can confuse packagers.
- Study notes: Frames wlroots as composable modules, not an opinionated compositor.

## `sources/graphics/wlroots/meson.build`
- Purpose: Primary build graph and feature wiring for wlroots library.
- Important symbols/configuration:  
  - Project: `version: 0.21.0-dev`, `werror=true`, `wrap_mode=nodownload`, C standard fallback `c23,c11` or `c11`.  
  - Compile defs: `_POSIX_C_SOURCE=200809L`, `WLR_USE_UNSTABLE`, `WLR_PRIVATE=`, endianness macros.  
  - Warning policy: extensive `-W...` set with selected suppressions.  
  - Path hygiene: uses `-fmacro-prefix-map` when available, fallback `_WLR_REL_SRC_DIR`.  
  - Feature maps: `features`/`internal_features` booleans exported to pkg-config variables.  
  - Core deps: `wayland-server >=1.24.0`, `libdrm >=2.4.129`, `xkbcommon >=1.8.0`, `pixman >=0.43.0`, plus `m`, `rt`.  
  - Build composition: subdirs `protocol`, `render`, `backend`, `types`, `util`, `xcursor`, `xwayland`, `include`.  
  - Link visibility: version script `wlroots.syms`; `declare_dependency`; `meson.override_dependency`.
- Dependencies: Meson (>=1.3), C toolchain, optional dependencies resolved in subdirs/options.
- Integration role: Central orchestrator controlling ABI naming (`wlroots-<major>.<minor>`), symbol exports, optional modules, pkg-config metadata.
- Risks: `werror=true` makes toolchain warning differences build-breaking; `wrap_mode=nodownload` requires pre-provisioned deps; symbol script mistakes can break ABI.
- Study notes: Key file for understanding feature gating and downstream linkage contract.

## `sources/graphics/wlroots/meson.options`
- Purpose: Declares user-configurable build options.
- Important symbols/configuration: Feature toggles for `xwayland`, `session`, `color-management`, `libliftoff`, `xcb-errors`; arrays for `renderers`, `backends`, `allocators`; booleans for `examples`, `tests`; `icon_directory` string.
- Dependencies: Interpreted by Meson and consumed by subdir build logic.
- Integration role: Surface area for distro/package and developer customization.
- Risks: Inconsistent combinations (e.g., enabling feature without deps) depend on downstream checks; defaults (`auto`) can vary by environment.
- Study notes: Pairs directly with `features` reporting in `meson.build` summary/pkg-config variables.

## `sources/graphics/wlroots/release.sh`
- Purpose: Release automation script for tagging, archiving, signing, and publishing.
- Important symbols/configuration:  
  - Reads previous tag via `git describe`.  
  - Reads next version from Meson project metadata (`meson rewrite ... | jq`).  
  - Blocks `*-dev` releases and unchanged/uncommitted `meson.build`.  
  - Builds annotated signed tag with `git shortlog` body.  
  - Produces `wlroots-$next.tar.gz` via `git archive` and detached GPG sig.  
  - Pushes tags and creates GitLab release via `glab release create`.
- Dependencies: `git`, `meson`, `jq`, `gpg`, `glab`, configured signing credentials/auth.
- Integration role: Enforces release preconditions and standard artifact pipeline.
- Risks: Missing tooling/auth keys breaks release; relies on tag/version discipline in `meson.build`.
- Study notes: Good checkpoint for understanding project release governance.

## `sources/graphics/wlroots/wlroots.syms`
- Purpose: ELF symbol version-script export policy.
- Important symbols/configuration: Exports only `wlr_*` and `_wlr_*`; marks all other symbols `local`.
- Dependencies: Linker support for `--version-script` (wired in `meson.build`).
- Integration role: Controls public ABI surface and hides internal symbols.
- Risks: Accidental prefix usage can expose unintended APIs; missing export can break downstream linking.
- Study notes: Core ABI-hardening mechanism for shared library boundaries.

