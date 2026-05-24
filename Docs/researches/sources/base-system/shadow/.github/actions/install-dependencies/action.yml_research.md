# Research: sources/base-system/shadow/.github/actions/install-dependencies/action.yml

Source group: `group-004422-45ebf9e66de0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/.github/actions/install-dependencies/action.yml`

### Purpose
Composite GitHub Action that prepares an Ubuntu runner to build `shadow-utils` by enabling source repositories, upgrading the base system, and installing both explicit toolchain packages and `shadow` build dependencies.

### Important symbols / configuration
- `name`, `description`: Metadata for reusable CI action.
- `runs.using: composite`: This action is invoked as a local reusable step, not a Docker/JS action.
- Single `bash` step with distro-conditional source setup:
  - Checks `/etc/apt/sources.list.d/ubuntu.sources` (new-style Ubuntu sources format).
  - Else edits `/etc/apt/sources.list` (legacy format).
- Environment exports:
  - `DEBIAN_PRIORITY=critical`
  - `DEBIAN_FRONTEND=noninteractive`
  These suppress interactive prompts during package operations.
- Package flow:
  - `apt purge -y man-db`
  - `apt-mark hold grub-efi-amd64-bin grub-efi-amd64-signed`
  - `apt-get update`
  - `apt-get -y dist-upgrade`
  - `apt-get -y install ...` (tooling/libs)
  - `apt-get -y build-dep shadow`

### Dependencies
- Assumes Ubuntu-like runner with `apt`, `sudo`, and either new or legacy sources-list layout.
- Relies on Debian source repositories (`deb-src`) being enabled before `apt-get build-dep shadow`.
- Explicit package deps include build/autotools stack (`automake`, `autopoint`, `libtool`, `gettext`, `xsltproc`, `expect`), packaging/dev helpers (`ubuntu-dev-tools`, `pkgconf`), and library dev headers (`libbsd-dev`, `libltdl-dev`, `libsystemd-dev`, `libcmocka-dev`).

### Integration role
- Central CI bootstrap step for the `shadow` source tree’s workflows.
- Standardizes build environment before compile/test/package jobs, reducing per-workflow duplication.

### Risks
- `dist-upgrade` in CI can introduce non-reproducibility over time (runner state drifts with archive updates).
- Editing system apt source config in-place is fragile if Ubuntu source file formats change.
- Purging `man-db` and holding grub EFI packages are workaround-style mutations that may mask broader image issues.
- Requires elevated privileges; fails in restricted runners.

### Study notes
- This action encodes practical CI hardening for Ubuntu runner quirks (bootloader package holds, prompt suppression).
- If reproducibility is a goal, pinning package versions or using a fixed container image would reduce drift versus `dist-upgrade`.
- The `deb-src` enablement logic is key to understanding why `build-dep shadow` succeeds in CI.

