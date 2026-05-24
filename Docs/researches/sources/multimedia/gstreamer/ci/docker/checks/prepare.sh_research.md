# Research: sources/multimedia/gstreamer/ci/docker/checks/prepare.sh

Source group: `group-023694-056c29353b8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/ci/docker/checks/prepare.sh`

### Purpose
Provision a CI Docker image for repository checks by installing formatter/lint tooling (`dotnet-format`, `pre-commit`, `gitlint`) plus Rust toolchain components needed for build/check workflows, then removing temporary build dependencies to keep image leaner.

### Important symbols and configuration
- Shell safety/debug:
  - `set -e`: abort on error.
  - `set -x`: command trace enabled.
- Microsoft package setup for .NET:
  - Imports Microsoft GPG key into `/etc/apt/trusted.gpg.d/`.
  - Adds `prod.list` from Debian 11 feed (`/etc/apt/sources.list.d/microsoft-prod.list`).
  - Installs `dotnet-sdk-7.0`.
  - Installs global `dotnet-format`, symlinked to `/usr/local/bin/dotnet-format`.
- Debian source repos:
  - Appends `deb-src ... bookworm main` to `/etc/apt/sources.list`.
- Python/pip:
  - `PIP_BREAK_SYSTEM_PACKAGES=1` allows pip installs into system Python context.
  - Pins `pre-commit==3.6.0`; installs `gitlint` unpinned.
- Rust:
  - `RUSTUP_VERSION=1.28.1`
  - `RUST_VERSION=1.94.0`
  - `RUST_ARCH=x86_64-unknown-linux-gnu`
  - `RUSTUP_HOME=/usr/local/rustup`, `CARGO_HOME=/usr/local/cargo`
  - Installs `cargo-c` pinned to `0.10.21+cargo-0.95` (`--locked`).

### Dependencies
- System/Apt: `gnupg`, `apt-transport-https`, `dotnet-sdk-7.0`, `devscripts`, `build-essential`, `dpkg-dev`, `wget`, `meson`, `ninja-build`, `pkg-config`, `libssl-dev`.
- Network fetches:
  - Microsoft key/repo metadata.
  - Rustup installer from `static.rust-lang.org`.
- Python packages:
  - `pre-commit`, `gitlint`.
- Rust cargo package:
  - `cargo-c`.

### Integration role
This script is a CI image bootstrap step under `ci/docker/checks`, so downstream check jobs can rely on consistent tool availability across style/lint/format and Rust-related build support.

### Risks / fragility
- Repo mismatch note in script (`bullseye` feed while image is bookworm) may cause package compatibility issues.
- `pip` installs into system environment (`PIP_BREAK_SYSTEM_PACKAGES=1`) can conflict with distro Python packaging.
- `gitlint` is unpinned, reducing reproducibility.
- Script mutates `/etc/apt/sources.list` by appending `deb-src` (non-idempotent if rerun).
- Broad `chmod -R a+w` on Rust dirs weakens filesystem permissions.
- Cleanup removes build tools; later layers expecting them may fail if ordering changes.

### Study notes
- Check whether `.NET 7` and pinned Rust versions align with current project/toolchain policy.
- Validate why `cargo-c` is required in checks image (likely C ABI/cargo integration in build paths).
- Consider pinning `gitlint` and making apt source edits idempotent for reproducibility.

