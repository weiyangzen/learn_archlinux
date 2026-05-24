# Research: sources/desktop/xdg-desktop-portal/.github/workflows/build-and-test.yml

Source group: `group-017742-7f65932989b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal/.github/workflows/Containerfile`

- **Purpose:** Defines the baseline CI container image used by multiple workflows (build, test, docs, release).
- **Important symbols/config:** `FROM ubuntu:latest`; layered `apt install` groups; `pip install --break-system-packages`; explicit note to bump `IMAGE_TAG` in `container.yml` when this file changes.
- **Dependencies:** Toolchain (`gcc`, `clang`, `llvm`), Meson/Ninja ecosystem, GLib/GStreamer/PipeWire/systemd dev headers, Qt tool `qdbusxml2cpp`, Python test/doc tooling (`pytest`, `python-dbusmock`, `sphinx`, `pre-commit`), container runtime needs (`fuse3`, `libcap2-bin`).
- **Integration role:** Supplies all jobs that run with `container.image: ${{ inputs.image }}`, ensuring consistent build/test/docs/release environment.
- **Risks:** `ubuntu:latest` and unpinned apt/pip packages reduce reproducibility; `apt upgrade -y` can introduce sudden breakage; mixing system Python packages with `pip --break-system-packages` may create subtle dependency conflicts.
- **Study notes:** Compare installed package set with Meson options actually used in CI to trim unused deps; consider pinning base image digest and key pip versions for deterministic CI.

## FILE: `sources/desktop/xdg-desktop-portal/.github/workflows/build-and-test.yml`

- **Purpose:** Reusable workflow for static analysis, style checks, compile/test matrix, install tests, and artifact upload.
- **Important symbols/config:** `TESTS_TIMEOUT=10`; jobs `goblint`, `checks`, `build-and-test`; matrix `compiler: [gcc, clang]`, `sanitizer: [address]`; Meson flags `-Dinstalled-tests=true -Dtests=enabled -Db_sanitize=... -Dwerror=true`.
- **Dependencies:** Reusable inputs `image`, `image_options`; GitHub Actions (`checkout`, `upload-artifact`, SARIF upload action); tools expected in container (`pre-commit`, `qdbusxml2cpp`, `gnome-desktop-testing-runner`, Meson).
- **Integration role:** Core validation workflow called by `main.yml`; enforces lint/format/translatability checks and runtime tests before merge confidence.
- **Risks:** Timeout may be tight for slower runners; hard `-Dwerror=true` can fail on warning changes; `if: always()` on checks ensures execution even after prior failures (good coverage, but longer failing runs); container privilege assumptions are externalized in `image_options`.
- **Study notes:** Confirm whether sanitizer coverage should expand beyond `address`; verify test logs are sufficient to debug flaky failures.

## FILE: `sources/desktop/xdg-desktop-portal/.github/workflows/check-potfiles.sh`

- **Purpose:** Validates `po/POTFILES.in` completeness, correctness, and sorting for translatable sources.
- **Important symbols/config:** `srcdirs="src document-portal"`; detection patterns for gettext in C/header/UI/XML/desktop/policy files; checks for `missing`, `invalid`, `sorted`; exits non-zero on any issue.
- **Dependencies:** POSIX shell tools (`grep`, `find`, `sort`, `awk`), project files `po/POTFILES.in` and optional `po/POTFILES.skip`.
- **Integration role:** Invoked from CI `checks` job to prevent translation catalog drift.
- **Risks:** Pattern-based detection can miss edge cases or include false positives; operator precedence in `find ... -name '*.xml.in*' -o -name '*.gschema.xml'` can behave unexpectedly without grouping; script relies on whitespace-splitting file lists (fragile for unusual filenames).
- **Study notes:** If translation-related CI failures appear noisy, first inspect detection regexes and `find` expression grouping.

## FILE: `sources/desktop/xdg-desktop-portal/.github/workflows/container.yml`

- **Purpose:** Reusable workflow that resolves/builds/pushes the CI container image and exports image metadata to downstream workflows.
- **Important symbols/config:** `IMAGE_TAG: 2025-07-21.3`; outputs `image` and fixed privileged `image_options`; check step probes GHCR manifests for owner/actor namespace fallback.
- **Dependencies:** `docker/login-action@v3`, `docker/build-push-action@v5`, GHCR auth via `${{ github.token }}`.
- **Integration role:** Central image producer/locator; `main.yml` and `release.yml` depend on it before running containerized jobs.
- **Risks:** Manual `IMAGE_TAG` bump policy is easy to forget; emitted options include `--privileged` + `SYS_ADMIN` + AppArmor unconfined (broad attack surface, though common for FUSE testing); namespace fallback can hide ownership/publishing inconsistencies.
- **Study notes:** Track when image rebuilds are expected vs skipped; consider documenting why each privileged flag is required.

## FILE: `sources/desktop/xdg-desktop-portal/.github/workflows/main.yml`

- **Purpose:** Top-level CI orchestration on `push` and `pull_request`.
- **Important symbols/config:** Jobs `build-container` → `build-and-test` and `pages`; forwards `image`/`image_options` outputs; explicit permissions per job.
- **Dependencies:** Local reusable workflows `container.yml`, `build-and-test.yml`, `pages.yml`.
- **Integration role:** Entry point for routine validation and docs/site build pipeline.
- **Risks:** All major jobs depend on container workflow output, so container issues block broad CI surface; security permissions are scoped but still include package write on container job.
- **Study notes:** Confirm branch protection requires `build-and-test` (and possibly `pages`) as intended.

## FILE: `sources/desktop/xdg-desktop-portal/.github/workflows/pages.yml`

- **Purpose:** Reusable docs+website build and conditional deployment to GitHub Pages.
- **Important symbols/config:** `concurrency.group: "pages"` with `cancel-in-progress: false`; build in container; Meson docs via `-Ddocumentation=enabled`; deploy only on `push` to `refs/heads/main`.
- **Dependencies:** `actions/checkout@v4`, `actions/jekyll-build-pages@v1`, `actions/upload-pages-artifact@v3`, `actions/deploy-pages@v4`; Python user-site path export for doc dependencies.
- **Integration role:** Produces and publishes project docs/website as a CI side pipeline fed by same build image.
- **Risks:** No cancellation means queued page builds can pile up; docs and Jekyll output are merged by moving generated HTML into `_site/docs` (path/layout coupling); deploy gate depends strictly on branch/ref naming.
- **Study notes:** Verify docs path conventions in published site and whether PR previews are intentionally excluded.

## FILE: `sources/desktop/xdg-desktop-portal/.github/workflows/release.yml`

- **Purpose:** Tag-triggered release pipeline that builds dist artifacts and publishes a GitHub release.
- **Important symbols/config:** Trigger tag regex `'[0-9]+.[0-9]+.[0-9]+'`; uses reusable container workflow; extracts `releaseVersion` from Meson introspection; changelog slice from `NEWS.md`; prerelease heuristic `minor % 2 == 1`.
- **Dependencies:** Meson, `jq`, Perl one-liner, `ncipollo/release-action@v1.15.0`, container image outputs.
- **Integration role:** Automates packaging and release publication tied to semantic-like version tags.
- **Risks:** Tag regex uses unescaped `.` (matches any char) and may match unintended tags; prerelease logic assumes GNOME-style odd/even minor semantics; changelog extraction regex is format-sensitive to `NEWS.md`; release tag value comes from Meson version, which must align with pushed git tag.
- **Study notes:** Validate tag/version alignment policy and harden tag pattern/changelog parsing if release automation has ever misfired.

