# Research: sources/graphics/wayland/git-blame-ignore-revs

Source group: `group-022173-440e92885417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland/.editorconfig`
- Purpose: Repository-wide editor behavior for whitespace, encoding, and line-length consistency.
- Important symbols/configuration: `indent_style=tab`, `indent_size=8`, `max_line_length=80`; XML/XSL override to 2 spaces; Python 4 spaces; YAML 2 spaces and `max_line_length=off`.
- Dependencies: Editor/IDE support for EditorConfig.
- Integration role: Enforces formatting that matches documented Wayland C style (tabs, 80-column discipline) while allowing language-specific exceptions.
- Risks: Contributors without EditorConfig support may introduce style drift; YAML no line limit can reduce readability in large CI/config files.
- Study notes: Cross-check with `CONTRIBUTING.md` style rules; tabs-for-C is intentional even though Markdown file itself uses spaces.

## `sources/graphics/wayland/.git`
- Purpose: Declares this directory as a Git submodule worktree pointer.
- Important symbols/configuration: `gitdir: ../../../.git/modules/sources/graphics/wayland`.
- Dependencies: Parent repository’s `.git/modules/...` structure.
- Integration role: Binds this source snapshot to superproject submodule management.
- Risks: Broken relative path if repo layout changes; tooling that assumes normal `.git/` directory may misbehave.
- Study notes: Treat Wayland as independently versioned upstream inside larger tree.

## `sources/graphics/wayland/.git-blame-ignore-revs`
- Purpose: Defines revisions to ignore in `git blame`.
- Important symbols/configuration: One hash `77b9eb...` for protocol reindent.
- Dependencies: Git config `blame.ignoreRevsFile`.
- Integration role: Keeps blame useful after mass reformatting.
- Risks: Must be configured locally; otherwise historical noise remains.
- Study notes: Same content appears again as `git-blame-ignore-revs` (non-dotfile); likely compatibility/discoverability duplication.

## `sources/graphics/wayland/.gitignore`
- Purpose: Excludes generated/release/editor artifacts.
- Important symbols/configuration: Ignores `*.announce`, `*.sig`, `*.tar.xz`, logs, swap files, `cscope.out`, `ctags`.
- Dependencies: Git ignore mechanics.
- Integration role: Prevents accidental commits from release workflow and local tooling.
- Risks: Broad globs may hide files unexpectedly if naming overlaps legitimate artifacts.
- Study notes: Patterns align with `release.sh` output (`.tar.xz`, signatures, announce email).

## `sources/graphics/wayland/.gitlab-ci.yml`
- Purpose: Full CI pipeline definition for build/test across Debian and FreeBSD, multiple arches, sanitizer modes, and release-like configurations.
- Important symbols/configuration: Includes `freedesktop/ci-templates` at pinned ref; staged pipeline (`Merge request checks`, `Base container`, `Build and test`, `Other build configurations`); container tags (`FDO_DISTRIBUTION_TAG`), Meson flags with `-Dwerror=true`, sanitizers, qemu flow for FreeBSD.
- Dependencies: GitLab CI, freedesktop CI templates, Meson/Ninja toolchain, architecture runners (`aarch64` tags), qemu VM tooling (`/app/vmctl`), ci-fairy.
- Integration role: Primary quality gate; standardizes build matrix and artifact/test report publication.
- Risks: Pinned template SHA can become stale; sanitizer exceptions (`detect_leaks=0` on AArch64) reduce bug-detection coverage; container tag bumps required when base deps change; qemu path introduces VM-specific fragility.
- Study notes: Strong separation between container prep and build jobs optimizes cache reuse; strict warnings and tests suggest high API/ABI stability expectations.

## `sources/graphics/wayland/.mailmap`
- Purpose: Normalizes contributor identity across historical email/name variants.
- Important symbols/configuration: Maps multiple Faith/Jason addresses to canonical `faith@gfxstrand.net`.
- Dependencies: Git mailmap support.
- Integration role: Keeps shortlog/blame/authorship statistics coherent.
- Risks: Incomplete mappings can fragment contributor history.
- Study notes: Useful for release notes (`git shortlog`) and attribution consistency.

## `sources/graphics/wayland/.triage-policies.yml`
- Purpose: Automation policy for bugbot-driven issue/MR triage.
- Important symbols/configuration: Issue rule on label `bugbot::not-wayland` removes label, posts redirect guidance, closes issue; MR rules empty.
- Dependencies: gitlab-triage/bugbot label automation.
- Integration role: Reduces maintainer load for out-of-scope reports.
- Risks: Mislabeling can close valid issues; message depends on user correctly re-filing upstream/downstream.
- Study notes: Explicitly scope-guards project as protocol + low-level library, not compositor/app/kernel bugs.

## `sources/graphics/wayland/CONTRIBUTING.md`
- Purpose: End-to-end contribution policy: submission path, commit hygiene, coding style, review standards, release-stage behavior, commit rights.
- Important symbols/configuration: Linear “recipe-style” history; Signed-off-by strongly recommended; tabs width 8 for code; ≤80 cols; review requirements (`Reviewed-by` and commit-access `Acked-by` fallback); release phase version semantics (`#. #.91/.92/.93+/.0`).
- Dependencies: GitLab MR workflow, project governance norms, Contributor Covenant.
- Integration role: Social/technical contract that aligns code quality, review throughput, and release stability.
- Risks: Contributors used to squash/no-rebase workflows may conflict with history policy; strict style/review expectations can slow first-time contributions.
- Study notes: Document is architecture-significant: it encodes compatibility and layering expectations, not just formatting.

## `sources/graphics/wayland/COPYING`
- Purpose: License text (MIT Expat form used by X.org context).
- Important symbols/configuration: Permission grant + warranty disclaimer; copyright holders.
- Dependencies: Legal inclusion in distributions and derived works.
- Integration role: Defines redistribution/modification terms for whole project.
- Risks: New files must carry compatible headers; mismatch with contributed code licenses is a review blocker (per CONTRIBUTING).
- Study notes: CONTRIBUTING explicitly directs new files to MIT Expat boilerplate.

## `sources/graphics/wayland/README.md`
- Purpose: High-level project overview and minimal build instructions.
- Important symbols/configuration: Describes protocol scope (input/buffer mgmt, compositor-mediated interactions) and non-scope (rendering).
- Dependencies: Meson/Ninja; mentions `libffi` as key dependency.
- Integration role: Entry point for newcomers and packagers.
- Risks: Build snippet is intentionally minimal and may omit optional/test/doc deps.
- Study notes: Conceptual model helps interpret why repo splits scanner/protocol/libs/tests.

## `sources/graphics/wayland/git-blame-ignore-revs`
- Purpose: Non-hidden duplicate blame-ignore file.
- Important symbols/configuration: Same ignored reindent commit as dotfile version.
- Dependencies: Git blame ignore config can target this path too.
- Integration role: Possible compatibility with tooling/conventions expecting either filename.
- Risks: Divergence risk if one file is updated and the other is not.
- Study notes: Track both files in future maintenance to avoid inconsistent blame guidance.

## `sources/graphics/wayland/meson.build`
- Purpose: Top-level build system definition and feature detection for Wayland project components.
- Important symbols/configuration: `project('wayland', version '1.25.90')`; C99; warning flags and hidden symbol visibility; OS-conditional `_POSIX_C_SOURCE`; header/function probes populating `config.h`; FreeBSD-specific `MSG_CMSG_CLOEXEC` correctness probe; optional subdirs by Meson options (`libraries/tests/documentation/scanner`).
- Dependencies: Meson >=0.64, C compiler checks, `libffi`, `epoll-shim` on *BSD, optional `rt` for `clock_gettime`.
- Integration role: Central coordinator for compilation, feature toggles, install-time data (`wayland.xml`, DTD, scanner make/m4 helpers).
- Risks: Platform probe logic can fail on unusual toolchains; strict symbol checks intentionally hard-fail unsupported environments; version here drives release automation checks.
- Study notes: `config.h` feature macros are a key ABI/portability seam; scanner install data supports external protocol codegen consumers.

## `sources/graphics/wayland/meson_options.txt`
- Purpose: User-configurable build feature switches.
- Important symbols/configuration: Booleans for `libraries`, `scanner`, `tests`, `documentation`, `docbook_validation`, `dtd_validation`; string `icon_directory`.
- Dependencies: Meson option plumbing consumed in `meson.build` and subdirs.
- Integration role: Allows packagers/CI to trim build scope or harden validation.
- Risks: Disabling tests/docs can hide regressions; custom `icon_directory` can cause runtime lookup mismatches if packaging paths are wrong.
- Study notes: Defaults are mostly “on”, matching CI’s broad coverage posture.

## `sources/graphics/wayland/release.sh`
- Purpose: Automated release cut script (build dist tarball, sign, tag, publish via GitLab CLI, draft announce email).
- Important symbols/configuration: Requires `glab`; branch guard (`main` or stable pattern); upstream-clean check; version bump check vs last tag; `ninja dist`; detached GPG sig; SHA256/SHA512 generation; interactive confirmation; signed git tag push + `glab release create`.
- Dependencies: `git`, `meson`, `ninja`, `jq`, `gpg`, `sha256sum`, `sha512sum`, `glab`.
- Integration role: Operational bridge between source versioning and public release artifacts.
- Risks: Tool dependency failures (`jq/glab/gpg`); assumes upstream tracking is configured; announcement template may need manual curation.
- Study notes: Script enforces anti-footgun checks (branch, unpushed commits, version bump) before irreversible release actions.

## `sources/graphics/wayland/releasing.txt`
- Purpose: Human release procedure and policy supplement to automation.
- Important symbols/configuration: Steps for testing, version bump commit, running `release.sh`, signed announcement, website update, stable branch creation, versioning rules (`master` should be `x.y.90+`).
- Dependencies: `wayland-web` repo/process for `releases.html` and deploy.
- Integration role: Captures tasks outside script scope (communication and website updates).
- Risks: Manual steps are error-prone (announcement quality, website update omission); terminology uses `master` while active branch names may vary.
- Study notes: Explains branch strategy for stable backports: land on main first, cherry-pick to stable.

## `sources/graphics/wayland/wayland-scanner.m4`
- Purpose: Autoconf macro to integrate `wayland-scanner` into autotools projects.
- Important symbols/configuration: `WAYLAND_SCANNER_RULES`; `PKG_CHECK_MODULES([wayland-scanner >= 1.14.0])`; exports `wayland_scanner`, `wayland_scanner_rules`, `wayland_protocoldir`.
- Dependencies: Autoconf + pkg-config + installed `wayland-scanner`.
- Integration role: Backward-compat build integration for downstreams not using Meson.
- Risks: Version floor may block older distros; pkg-config metadata must be present/correct.
- Study notes: Complements installed `wayland-scanner.mk` rules for code/header generation.

## `sources/graphics/wayland/wayland-scanner.mk`
- Purpose: Makefile pattern rules invoking scanner to generate protocol C and headers from XML.
- Important symbols/configuration: Targets `%-protocol.c`, `%-server-protocol.h`, `%-client-protocol.h`; commands `wayland_scanner code|server-header|client-header`.
- Dependencies: `wayland_scanner` binary variable and `wayland_protocoldir` path provided by build system.
- Integration role: Standard generation contract for autotools/Make consumers of protocol XML.
- Risks: Incorrect protocol dir or scanner path breaks codegen; generated artifacts can become stale if dependency tracking is bypassed.
- Study notes: This is a thin adapter layer; actual protocol semantics come from XML and scanner binary behavior.

