# Research: sources/desktop/xdg-desktop-portal-gtk/.github/workflows/build-and-test.yml

Source group: `group-017669-31da8bff77a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/.github/workflows/Containerfile`

- **Purpose:** Defines the reusable CI container image used by GitHub workflows; comment ties rebuild policy to `IMAGE_TAG` in `container.yml`.
- **Important symbols/config:** Base `ubuntu:latest`; full `apt update/upgrade`; installs build/test stack (compilers, Meson, GTK/GStreamer/Flatpak/PipeWire/DBus dev libs); clones and installs `xdg-desktop-portal` pinned to `1.20.0`.
- **Dependencies:** Ubuntu APT packages, Meson toolchain, GitHub source for `flatpak/xdg-desktop-portal`.
- **Integration role:** Produces runtime environment expected by `build-and-test.yml` and `release.yml` containers.
- **Risks:** `ubuntu:latest` + `apt upgrade -y` reduce reproducibility; duplicate package entry (`libglib2.0-dev` appears twice); external `git clone` at build time introduces network/supply-chain dependency despite tag pinning.
- **Study notes:** This image intentionally preinstalls upstream `xdg-desktop-portal`, implying portal-gtk tests depend on a known portal version not guaranteed on runner hosts.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/.github/workflows/build-and-test.yml`

- **Purpose:** Reusable workflow for compile/test/install/dist validation.
- **Important symbols/config:** `TESTS_TIMEOUT=10`; matrix over `CC={gcc,clang}`; container env `CFLAGS=-Wp,-D_FORTIFY_SOURCE=2`, `XDP_TEST_IN_CI=1`, `G_MESSAGES_DEBUG=all`; sets `XDG_DATA_DIRS` to include test data path.
- **Dependencies:** Requires container image/options from caller; uses `actions/checkout@v4`, `actions/upload-artifact@v4`, Meson commands.
- **Integration role:** Called by `main.yml`; consumes outputs from `container.yml`; acts as main CI gate for PR/push.
- **Risks:** Hard kill timeout (`timeout --signal=KILL`) can hide graceful failure diagnostics; artifact name references `matrix.sanitizer` though no sanitizer axis exists (likely empty/misleading label); no explicit caching so build time depends on container freshness.
- **Study notes:** Sequence validates multiple lifecycle stages (`compile`, `test`, `install`, `dist`), which is stronger than compile-only CI.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/.github/workflows/container.yml`

- **Purpose:** Reusable workflow that resolves/builds/publishes the CI container image and returns image metadata to callers.
- **Important symbols/config:** `IMAGE_TAG=20250321-1`; workflow outputs `image` and privileged `image_options` (`--device /dev/fuse --cap-add SYS_ADMIN --security-opt apparmor:unconfined --privileged`).
- **Dependencies:** `docker/login-action@v3`, `docker/build-push-action@v5`, GHCR permissions (`packages: write` from callers), Docker manifest inspection.
- **Integration role:** Upstream dependency for both CI and release workflows; centralizes container lifecycle and tagging policy.
- **Risks:** Privileged runtime options are high-trust and broaden attack surface; image existence lookup falls back across actor/owner namespaces, which is flexible but can blur provenance; manual tag bump policy can leave stale environments if forgotten.
- **Study notes:** Efficiently avoids rebuild when image already exists, improving CI latency and cost.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/.github/workflows/main.yml`

- **Purpose:** Top-level CI entrypoint on `push` and `pull_request`.
- **Important symbols/config:** Two jobs via reusable workflows: `build-container` then `build-and-test`; passes container outputs through `needs`.
- **Dependencies:** Local reusable workflows (`container.yml`, `build-and-test.yml`); package write permission needed only for container job.
- **Integration role:** Orchestrator that composes image provisioning with test pipeline.
- **Risks:** CI correctness depends heavily on reusable workflow contracts (output names/types); any break in `container.yml` blocks all testing.
- **Study notes:** Clean separation of concerns: infra image management vs source build/test.

## FILE: `sources/desktop/xdg-desktop-portal-gtk/.github/workflows/release.yml`

- **Purpose:** Tag-triggered release pipeline to build dist artifacts and publish a GitHub Release.
- **Important symbols/config:** Trigger on tag pattern `'[0-9]+.[0-9]+.[0-9]+'`; uses same container workflow; extracts `releaseVersion` via `meson introspect` + `jq`; extracts changelog segment from `NEWS.md` via Perl; publishes with `ncipollo/release-action@v1.15.0`.
- **Dependencies:** Reusable container workflow, `actions/checkout@v4`, Meson/JQ/Perl tooling in container.
- **Integration role:** Production publishing path reusing CI build environment for consistency.
- **Risks:** `meson setup . _build` argument order appears inconsistent with common Meson usage and may misconfigure/fail release builds; tag filter syntax may not behave as intended under GitHub tag-pattern matching semantics; changelog regex extraction is brittle to `NEWS.md` format drift.
- **Study notes:** Good practice to derive version from build metadata instead of duplicating it in workflow config.

