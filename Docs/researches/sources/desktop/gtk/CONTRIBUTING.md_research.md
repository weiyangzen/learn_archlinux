# Research: sources/desktop/gtk/CONTRIBUTING.md

Source group: `group-010363-ea54074aeda9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/.clang-format`
- Purpose: Project-wide C/C++ formatting policy for `clang-format`, aligned to Apertis/GNU style with GTK-specific overrides.
- Important configuration:
  - `BasedOnStyle: GNU`
  - `AlwaysBreakAfterDefinitionReturnType: All`
  - `BinPackParameters: false`
  - `PointerAlignment: Right`
  - `ColumnLimit: 0` (intentional; avoids formatter’s undesirable line-wrap decisions)
- Dependencies: `clang-format` tooling; developers/CI scripts that enforce formatting.
- Integration role: Keeps patch style consistent across contributors while allowing manual line wrapping.
- Risks:
  - `ColumnLimit: 0` can reduce automatic readability enforcement and may increase style drift.
  - GNU base style may conflict with editor defaults if local tooling ignores this file.
- Study notes: Check any CI style-check scripts (e.g., `.gitlab-ci/run-style-check-diff.sh`) for exact enforcement behavior.

### `sources/desktop/gtk/.editorconfig`
- Purpose: Cross-editor whitespace/newline/indent defaults across source and metadata files.
- Important configuration:
  - Global: UTF-8, LF, trim trailing whitespace.
  - `*.[ch]`: 2-space indent, final newline, `tab_width = 8` for legacy tabs.
  - `*.ui`, `*.xml`, `meson.build`: 2-space indentation.
  - `*.md`: `max_line_length = 80`.
- Dependencies: EditorConfig-compatible editors/IDEs/plugins.
- Integration role: Baseline hygiene independent of language-specific formatters.
- Risks:
  - Legacy tabs in C files can still cause mixed-indentation confusion.
  - `max_line_length` applies only to Markdown here, not C.
- Study notes: Compare with `.clang-format` to avoid conflicting auto-format behaviors.

### `sources/desktop/gtk/.flake8`
- Purpose: Minimal Python lint policy.
- Important configuration: `ignore = E501` (line-length warnings disabled).
- Dependencies: `flake8` in local/CI Python lint steps.
- Integration role: Prevents noisy failures on long lines in scripts/docs tooling.
- Risks:
  - Disabling E501 may hide readability issues in Python utilities.
- Study notes: No other flake8 rules defined here; defaults apply unless overridden elsewhere.

### `sources/desktop/gtk/.git`
- Purpose: Marks this directory as a Git submodule working tree.
- Important symbol: `gitdir: ../../../.git/modules/sources/desktop/gtk`
- Dependencies: Parent repository’s `.git/modules/...` structure.
- Integration role: Links GTK source snapshot into a larger mono-repo/research repo layout.
- Risks:
  - Broken relative gitdir path breaks submodule operations.
  - Submodule state drift (detached HEAD, unsynced commit) can affect reproducibility.
- Study notes: Treat GTK directory as independently versioned content when auditing changes.

### `sources/desktop/gtk/.gitignore`
- Purpose: Ignore generated/local-only build and IDE artifacts.
- Important patterns:
  - `/subprojects/*/` and `subprojects/*.wrap`
  - `.flatpak-builder/`
  - `.vscode/`
- Dependencies: Git ignore engine; Meson subprojects and Flatpak workflows.
- Integration role: Keeps vendored/downloaded deps and local environment noise out of commits.
- Risks:
  - Ignoring all `subprojects/*/` can mask accidental local dependency edits.
  - `subprojects/*.wrap` ignore may hide intentional wrap updates unless force-added.
- Study notes: CI appears to recreate/link subprojects, so this ignore policy matches ephemeral dependency strategy.

### `sources/desktop/gtk/.gitlab-ci.yml`
- Purpose: Full multi-platform CI/CD pipeline for GTK: build/test, analysis, docs, Android, Flatpak, publish/release.
- Important symbols/configuration:
  - Includes upstream templates (`freedesktop-ci-templates`, GNOME `citemplates`, release-service, goblint).
  - Stages: `prepare -> check -> build -> analysis -> docs -> android -> flatpak -> publish -> deploy -> release`.
  - Core flags: `COMMON_MESON_FLAGS`, backend/feature flags, test timeout/process controls.
  - Container jobs (`container:fedora`, `container:android`) prepare reproducible images and subprojects.
  - Build matrix across Linux/Fedora, GNOME OS, clang, MinGW/MSYS2, macOS ARM64, MSVC, Android cross-build.
  - Artifact-heavy `test-runner` captures logs, junit, screenshots, GIRs, dist tarballs.
  - Docs pipeline builds/reference packages and triggers external docs project publish.
- Dependencies:
  - GitLab CI features (`include`, `component`, `rules`, matrix).
  - Meson/Ninja/clang/gcc toolchains.
  - External repos/scripts (`gtk-android-builder`, `mini-studio`, GNOME infra images/runners).
  - Platform runners (`win32-ps`, `macos arm64`, flatpak runners).
- Integration role:
  - Central quality gate for merge requests and branch/tag workflows.
  - Defines release artifact generation and downstream docs/flatpak publishing.
  - Encodes supported platform surface and expected build configurations.
- Risks:
  - Significant external coupling (template refs, container tags, third-party branches) can break pipelines when upstream changes.
  - Some jobs are manual/allow_failure, creating uneven coverage.
  - Complex per-platform bootstrap steps (especially macOS/Android) are brittle and expensive.
  - Security/maintainability risk from pinning mix (some refs pinned, some `@master`).
- Study notes:
  - Start debugging via stage boundaries and `needs`.
  - Track reusable anchors/extends (`.container.*`, `.distribution.*`, `.test-runner`) before editing specific jobs.
  - Validate Meson flag interactions first when failures appear cross-job.

### `sources/desktop/gtk/AUTHORS`
- Purpose: Historical contributor attribution and origin acknowledgments for major GTK eras/components.
- Important content:
  - Teams segmented by GTK generations (original, GTK2, GTK3, current GTK4).
  - Notes additional independent-project origins (IME, macOS backend, GtkInspector roots).
- Dependencies: Documentation only.
- Integration role: Project provenance/history, not build/runtime.
- Risks:
  - Can become stale as team evolves.
  - Contains direct emails; text explicitly asks users not to contact listed authors for support.
- Study notes: For current maintainership routing, prefer active governance files (e.g., CODEOWNERS) over AUTHORS.

### `sources/desktop/gtk/CONTRIBUTING.md`
- Purpose: Canonical contributor workflow: reporting, proposing, coding, reviewing, commit norms, governance, and AI policy.
- Important symbols/configuration:
  - Support channels (Matrix/Discourse/Stack Overflow) vs issue tracker scope.
  - Bug report checklist (version/OS/drivers/reproducer/backtrace).
  - First contribution flow: fork, branch, Meson build, MR submission.
  - Commit message format and issue-closing syntax (`Closes #1234`, `Fixes #1234`).
  - Repository rules: no direct push to `main`; use MR + CI + review.
  - AI Contribution Policy: disclosure required, narrow verified changes, no fabricated outputs, stricter maintainer review.
- Dependencies:
  - GNOME GitLab infrastructure/process docs.
  - Toolchain expectations (Python3, Meson, Ninja, C99 compiler, etc.).
- Integration role:
  - Social/quality contract for all incoming changes.
  - Reduces review friction by standardizing evidence, scope, and message quality.
- Risks:
  - Drift from actual CI/review practices if not maintained.
  - Strict AI rules may block contributions if disclosure/verification discipline is weak.
- Study notes:
  - Treat as policy source when evaluating MR compliance.
  - Cross-read with `docs/CODEOWNERS` and CI config for practical enforcement points.

### `sources/desktop/gtk/COPYING`
- Purpose: License text for GNU Library General Public License v2 (LGPL-2.0 era wording).
- Important symbols/configuration:
  - Defines redistribution/modification/linking terms, source-offer obligations, warranty disclaimer.
  - Includes option to apply ordinary GPL to copies under stated conditions.
- Dependencies: Legal/distribution process; downstream packagers/compliance tooling.
- Integration role:
  - Legal baseline for using, modifying, and distributing GTK/library-linked binaries.
  - Guides compliance expectations for source/object distribution and relinking rights.
- Risks:
  - Compliance mistakes in binary distribution (especially relink/object/source obligations).
  - Potential mismatch if per-file SPDX headers or newer dual-licensing nuances exist elsewhere.
- Study notes:
  - Pair this with per-file license headers and project metadata when doing full license audits.
  - For modern compliance automation, map to SPDX identifiers and packaging manifests.

