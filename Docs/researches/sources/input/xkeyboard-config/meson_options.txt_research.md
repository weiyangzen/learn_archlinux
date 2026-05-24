# Research: sources/input/xkeyboard-config/meson_options.txt

Source group: `group-022794-e7e213cc8de5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/.git`
- **Purpose:** Gitdir pointer; this directory is a linked working tree/submodule-like checkout backed by `../../../.git/modules/sources/input/xkeyboard-config`.
- **Important symbols/config:** `gitdir:` path is the only field.
- **Dependencies:** Parent repo’s `.git/modules/...` layout must exist.
- **Integration role:** Connects this source snapshot to the parent monorepo’s Git metadata.
- **Risks:** Moving/copying the folder without preserving relative `.git` structure breaks Git operations.
- **Study notes:** Treat as repository plumbing, not project logic.

## `sources/input/xkeyboard-config/.gitattributes`
- **Purpose:** Marks selected repo-control files as `export-ignore`.
- **Important symbols/config:** `.gitattributes export-ignore`, `.gitignore export-ignore`, `.gitlab-ci* export-ignore`, `.mailmap export-ignore`.
- **Dependencies:** Git archive/export behavior.
- **Integration role:** Keeps release tarballs cleaner by excluding VCS/CI metadata files.
- **Risks:** If a file is needed downstream but export-ignored, release artifacts may miss it.
- **Study notes:** Cross-check with release process (`meson dist`, release tar expectations).

## `sources/input/xkeyboard-config/.gitignore`
- **Purpose:** Ignore editor swap/backup files.
- **Important symbols/config:** `*.swp`, `*~`.
- **Dependencies:** Git ignore engine.
- **Integration role:** Prevents accidental commits of transient edit artifacts.
- **Risks:** Minimal; narrowly scoped.
- **Study notes:** Standard hygiene file.

## `sources/input/xkeyboard-config/.gitlab-ci.yml`
- **Purpose:** Full CI/CD pipeline for build, test, lint, packaging, and scheduled triage.
- **Important symbols/config:**
  - Includes freedesktop CI templates pinned by SHA.
  - Global vars: `FDO_DISTRIBUTION_TAG`, `XKEYBOARD_CONFIG_MAJOR_VERSION=2`, `XKB_CONFIG_ROOT`, xkbcommon artifact paths.
  - Stages: `sanity`, `prep`, `build`, `dist`, `test`, `gitlab`.
  - Jobs: `container-prep`, Meson build/test/dist, `xkbcommon build`, XML/yaml/keymap checks, pre-commit, scheduled triage.
- **Dependencies:** GitLab CI templates, Arch/Debian images, Meson/Ninja, Python tooling, `xkbcommon`, `xorgproto`, `yq`, `xmllint`, `pre-commit`, Ruby gem `gitlab-triage`.
- **Integration role:** Primary quality gate; validates keymap correctness against both packaged and freshly built xkbcommon.
- **Risks:** External dependency drift (template SHA, cloned upstream heads), long-running matrix complexity, allow-failure checks possibly masking debt.
- **Study notes:** Map `needs`/artifact flow first; especially `xkbcommon build -> meson_test/layout_tests/keymap_tests`.

## `sources/input/xkeyboard-config/.mailmap`
- **Purpose:** Canonicalize contributor identities across historical aliases.
- **Important symbols/config:** Alias mappings for key maintainers/contributors.
- **Dependencies:** Git tooling (`git shortlog`, blame/reporting).
- **Integration role:** Improves attribution consistency in logs/statistics.
- **Risks:** Incomplete mappings can fragment contribution history.
- **Study notes:** Administrative metadata; no runtime effect.

## `sources/input/xkeyboard-config/.pre-commit-config.yaml`
- **Purpose:** Local/CI formatting and lint hooks.
- **Important symbols/config:**
  - `pre-commit-hooks` (`end-of-file-fixer`, `trailing-whitespace`).
  - `ruff` for import sorting (`--select I --fix`) with `E402` ignored.
  - `ruff-format` line length 88.
- **Dependencies:** pre-commit, ruff hook repos/versions.
- **Integration role:** Enforces Python code consistency before commit and in CI (`pre-commit` job).
- **Risks:** Version pin drift vs local environments; E402 ignore can hide import-position issues intentionally.
- **Study notes:** Keep aligned with Python scripts under `.gitlab-ci/` and `scripts/`.

## `sources/input/xkeyboard-config/.triage-policies.yml`
- **Purpose:** GitLab triage bot policy rules for issues/MRs via labels.
- **Important symbols/config:** Rule anchors for `bugbot::*` labels; actions include comments, label changes, and optional `status: close`.
- **Dependencies:** `gitlab-triage` execution and label conventions in project.
- **Integration role:** Maintainer workflow automation (template enforcement, info requests, closure policies, translation redirect).
- **Risks:** Misapplied labels can auto-close/report incorrectly; template text must stay policy-accurate.
- **Study notes:** Compare with scheduled CI triage job and stale-policy file usage.

## `sources/input/xkeyboard-config/AUTHORS`
- **Purpose:** Human-readable contributor acknowledgments.
- **Important symbols/config:** Categorized sections (initiator/major/substantial contributors).
- **Dependencies:** None technical.
- **Integration role:** Project provenance/history.
- **Risks:** May become stale or incomplete vs actual Git history.
- **Study notes:** Complementary to `.mailmap`.

## `sources/input/xkeyboard-config/CONTRIBUTING.md`
- **Purpose:** Contributor onboarding, build/test instructions, and acceptance rules for models/layouts/options.
- **Important symbols/config:**
  - Meson + pre-commit workflows.
  - Testing via Xorg tools and `xkbcli`.
  - Detailed policy constraints (single-group layouts, country-based symbols files, naming conventions, exotic criteria, registration in `rules/base.xml`, etc.).
- **Dependencies:** Meson, pre-commit, Xorg/xkbcommon tooling, project docs links.
- **Integration role:** Normative governance for incoming changes; reduces review ambiguity.
- **Risks:** Explicit “work in progress/obsolete rules possible” warning; policy-doc drift from actual maintainer practice.
- **Study notes:** High-value for understanding why CI/policies enforce specific structure.

## `sources/input/xkeyboard-config/COPYING`
- **Purpose:** License and copyright notices from multiple historical sources.
- **Important symbols/config:** MIT/X11-style permissive grants plus author-specific clauses.
- **Dependencies:** Legal/compliance processes.
- **Integration role:** Defines redistribution/modification terms for packaged data.
- **Risks:** Mixed notice blocks require careful preservation in downstream redistribution.
- **Study notes:** Treat as canonical legal artifact; don’t “simplify” without legal review.

## `sources/input/xkeyboard-config/ChangeLog.md`
- **Purpose:** Release notes (2.42–2.47 shown) documenting breaking/new/fix items.
- **Important symbols/config:** Version headers with release dates, categorized sections, issue/MR links.
- **Dependencies:** Maintainer release workflow; towncrier output configuration.
- **Integration role:** Primary historical record for behavior changes and migration impact.
- **Risks:** “Older versions no detailed changelog”; consumers may miss pre-2.42 nuance.
- **Study notes:** Key source for regression triage and compatibility breakpoints (e.g., versioned install dirs in 2.45).

## `sources/input/xkeyboard-config/README.md`
- **Purpose:** Project overview, XKB context, docs index, minimal build/test instructions.
- **Important symbols/config:** Explains component model (symbols/geometry/keycodes/compat/types + rules), Meson usage, local test commands.
- **Dependencies:** Meson, Xorg tools, libxkbcommon tools.
- **Integration role:** Entry point for new users/integrators.
- **Risks:** Must stay synchronized with CONTRIBUTING (explicit note exists).
- **Study notes:** Use for quick orientation, then jump to deeper docs.

## `sources/input/xkeyboard-config/RELEASING.md`
- **Purpose:** End-to-end release playbook including translation freeze/update and announcement.
- **Important symbols/config:** Branch naming (`release/MAJOR.MINOR`), version bumping, `meson dist`, Translation Project handoff, changelog update, tagging conventions.
- **Dependencies:** GitLab workflow, Translation Project, CI green status, mailing list.
- **Integration role:** Operational control for predictable releases.
- **Risks:** Manual, multi-step process prone to typo/order mistakes; checklist includes minor typos (`buildddir`, `suject`) indicating potential doc drift.
- **Study notes:** Cross-reference with `towncrier.toml`, `ChangeLog.md`, and CI gating.

## `sources/input/xkeyboard-config/VERSIONING.md`
- **Purpose:** Explains shift to versioned install format and compatibility policy.
- **Important symbols/config:** Major version denotes file format version; currently format `2`; compatibility table references xkbcomp/libxkbcommon.
- **Dependencies:** Packaging/install layout and compiler capabilities.
- **Integration role:** Conceptual basis for install paths and symlink compatibility strategy in build scripts.
- **Risks:** Policy section marked WIP/TODO; future-breaking-change criteria not fully formalized.
- **Study notes:** Read alongside `meson.build` versioned paths/symlinks and changelog 2.45 breaking notes.

## `sources/input/xkeyboard-config/meson.build`
- **Purpose:** Main build/install/test orchestration.
- **Important symbols/config:**
  - Project version `2.47.99`; major extracted for path namespace.
  - Versioned install roots (`xkeyboard-config-<major>`), legacy symlinks (`X11/xkb`, unversioned `.pc`, manpage).
  - Installs core dirs (`compat`, `geometry`, `keycodes`, `types`), delegates `rules/`, `symbols/`, `po/`.
  - Optional manpage generation via `xsltproc`.
  - Optional non-Latin layout list generation (`non-latin-layouts-list` option).
  - Optional pytest suite with compat mapping args and optional xdist parallelization.
- **Dependencies:** Meson modules (`i18n`, `pkgconfig`, `python`, `fs`), Python modules (`pytest`, `yaml`, optional `xdist`), `xkbcli`, helper scripts.
- **Integration role:** Authoritative mapping from source tree to installed artifacts and test hooks; encodes backward compatibility symlink policy.
- **Risks:** Assumes single active format guard (`xkc_version_major == '2'`) for unversioned symlinks; optional-tool discovery can silently skip tests/manpages if missing.
- **Study notes:** Central file for packaging behavior and CI reproducibility.

## `sources/input/xkeyboard-config/meson_options.txt`
- **Purpose:** Defines user-facing Meson toggles.
- **Important symbols/config:** `compat-rules` (default true), `xorg-rules-symlinks` (false), `nls` (true), `non-latin-layouts-list` (false).
- **Dependencies:** Consumed by `meson.build` and subdir scripts.
- **Integration role:** Build-time feature gating for compatibility artifacts, translations, and generated layout lists.
- **Risks:** Option defaults affect distro outputs; turning off compat rules can impact downstream expectations/tests.
- **Study notes:** Pair each option with corresponding conditionals in build scripts.

## `sources/input/xkeyboard-config/towncrier.toml`
- **Purpose:** Configures Towncrier-based changelog generation into `ChangeLog.md`.
- **Important symbols/config:**
  - Output target `ChangeLog.md`, single file, custom release title format with GitLab tag URL.
  - Sections: Models, Layouts, Options, Miscellaneous, Build system.
  - Fragment types: `breaking`, `feature`, `bugfix` mapped to display names.
- **Dependencies:** Towncrier tool and `changes/` fragment workflow.
- **Integration role:** Standardizes release-note structure used by maintainers.
- **Risks:** Misfiled fragments or wrong section/type directories degrade changelog quality.
- **Study notes:** Understand this before editing release notes manually or adjusting release automation.

