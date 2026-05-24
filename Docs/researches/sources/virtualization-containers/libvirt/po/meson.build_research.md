# Research: sources/virtualization-containers/libvirt/po/meson.build

Source group: `group-029569-c8aaeaa4ee56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/po/LINGUAS`

- **Purpose**: Declares the set of enabled translation locales for libvirt’s gettext pipeline.
- **Important symbols/configuration**:
  - One locale code per line (e.g., `fr`, `ja`, `zh_CN`, `sr@latin`, `zh_Hant`).
  - Includes both language-only and region/script variants, so packaging can build/install multiple locale catalogs.
- **Dependencies**:
  - Consumed by gettext/meson i18n flow (implicitly alongside `.po` files in `po/`).
  - Must stay consistent with actual `.po` files available in the translation workflow.
- **Integration role**:
  - Acts as the authoritative language allowlist for translation build artifacts.
  - Coordinates with Weblate-managed translation updates (see `README.rst`).
- **Risks**:
  - Locale listed but missing/invalid `.po` can cause build/update friction.
  - Duplicate or inconsistent locale naming conventions (`zh_TW` vs `zh_Hant`) can create maintenance confusion.
- **Study notes**:
  - Treat as policy/config, not code logic.
  - Verify locale normalization rules in tooling before adding/removing entries.

---

### `sources/virtualization-containers/libvirt/po/POTFILES`

- **Purpose**: Master extraction manifest for translatable strings; tells gettext exactly which source files to scan.
- **Important symbols/configuration**:
  - Large newline-separated file list spanning core daemons, drivers, utilities, tests, and CLI tools.
  - Includes generated/header-like paths and policy/template inputs (`*.policy.in`, `*.h`, shell scripts, etc.).
- **Dependencies**:
  - Direct input to `xgettext` via Meson (`--files-from=.../POTFILES`).
  - Coupled to repository layout: path changes/renames must be mirrored here.
- **Integration role**:
  - Central bridge between source tree and `libvirt.pot`.
  - Ensures user-facing strings across subsystems enter translation workflow.
- **Risks**:
  - Missing files silently reduce translation coverage.
  - Stale paths can break extraction/check targets.
  - Inclusion of generated interfaces requires correct generation ordering (handled in `meson.build` via `potfiles_dep`).
- **Study notes**:
  - Any new user-facing command/error path should be checked for inclusion.
  - During refactors, add POTFILES validation to rename/move checklist.

---

### `sources/virtualization-containers/libvirt/po/README.rst`

- **Purpose**: Defines translation process governance and contributor rules.
- **Important symbols/configuration**:
  - Translation platform: Fedora Weblate (`translate.fedoraproject.org`).
  - Explicit policy: `.po` content must be updated only via Weblate merge requests.
  - `libvirt.pot` refresh timing: at feature freeze.
  - Storage hygiene: `.po` files sorted alphabetically and stripped of source locations.
- **Dependencies**:
  - Depends on Weblate automation (`msgmerge`, daily commits, rebase behavior).
  - Relies on project release cadence/feature-freeze workflow.
- **Integration role**:
  - Social/process contract that prevents merge conflicts and preserves translation automation.
  - Explains why translation diffs look non-source-ordered and compact.
- **Risks**:
  - Direct manual edits to `.po` in normal MRs can conflict with Weblate and create churn.
  - Delayed merge timing may defer translation fixes until freeze windows.
- **Study notes**:
  - For translation bugs: fix in Weblate UI, not by editing repo `.po` directly.
  - Keep this doc aligned with any future change in translation hosting or release process.

---

### `sources/virtualization-containers/libvirt/po/meson.build`

- **Purpose**: Implements i18n extraction/check targets in Meson.
- **Important symbols/configuration**:
  - `i18n.gettext(meson.project_name(), args: [...])` with key extraction flags:
    - encoding: `--from-code=UTF-8`
    - keywords: `--keyword=_`, `--keyword=N_`
    - translator comments: `--add-comments=TRANSLATORS:`
    - source roots: both project source/build dirs
    - file manifest: `--files-from=.../POTFILES`
    - metadata: bug URL + package version
    - deterministic output: `--sort-output`
  - `potfiles_dep`: generated-source prerequisites (`access_generated`, `remote_*_generated`, etc.).
  - `alias_target('libvirt-pot-dep', potfiles_dep)` and `run_target('libvirt-pot-check', ...check-pot.py ...)`.
- **Dependencies**:
  - Meson i18n module and project-level generated targets.
  - `scripts/check-pot.py` and `po/libvirt.pot`.
  - `POTFILES` content correctness.
- **Integration role**:
  - Ensures extraction sees both checked-in and generated message sources.
  - Adds CI/developer validation hook for POT quality/consistency.
- **Risks**:
  - Missing `potfiles_dep` entries can omit strings from generated code.
  - Wrong path roots or manifest drift can produce incomplete/broken POT updates.
  - Keyword list limits extraction to `_`/`N_`; alternate macros would be missed unless added.
- **Study notes**:
  - When adding new translation macros, update `--keyword` args.
  - When introducing generated translatable sources, wire them into `potfiles_dep`.
  - `--sort-output` supports stable diffs and aligns with README policy.

