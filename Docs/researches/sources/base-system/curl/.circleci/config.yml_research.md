# Research: sources/base-system/curl/.circleci/config.yml

Source group: `group-001306-4e66daf61e08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/.circleci/config.yml`

**Purpose**
- Defines CircleCI CI pipelines for curl across multiple build variants (default OpenSSL, no-proxy, c-ares, libssh, and ARM).
- Standardizes build/test flow using reusable commands to catch configuration- and platform-specific regressions early.

**Important Symbols / Configuration**
- `version: 2.1`: CircleCI config schema.
- Reusable `commands`:
  - Dependency installers: `install-deps`, `install-cares`, `install-libssh`.
  - Configure variants: `configure`, `configure-no-proxy`, `configure-libssh`, `configure-cares`, `configure-cares-debug`.
  - Build/test stages: `build`, `test`.
- Common configure flags:
  - Strictness: `--enable-option-checking=fatal`, `--enable-werror`, `--enable-warnings` (most variants).
  - Build behavior: `--enable-unity`, `--disable-dependency-tracking`.
  - TLS baseline: `--with-openssl`.
- Executor:
  - `ubuntu-2204:2025.09.1` machine image.
  - ARM jobs use `resource_class: arm.medium`.
- Test tuning:
  - Python venv from `tests/requirements.txt`.
  - `make test-ci TFLAGS='-j14'`.
  - SSH config override (`StrictHostKeyChecking yes`) to normalize test 1459 result codes.

**Dependencies**
- System packages: `libpsl-dev`, `libbrotli-dev`, `libzstd-dev`, `zlib1g-dev`, `python3-pip`, optional `libc-ares-dev`, `libssh-dev`.
- Toolchain/runtime assumptions: autotools (`autoreconf`), GNU make, OpenSSL dev availability on image.
- Python test dependencies installed via pip into per-job virtualenv.

**Integration Role**
- Acts as one CI entrypoint among likely multiple CI systems, focused on Linux/OpenSSL coverage.
- Provides matrix-like coverage through separate workflows/jobs rather than dynamic matrix expansion.
- Validates both feature-enabled and feature-disabled paths (`--disable-proxy`, `--enable-ares`, `--with-libssh`) and architecture parity (x86/ARM).

**Risks / Fragility**
- Pin to dated machine image may drift or disappear; package availability changes can break installs.
- `apt-get update && apt-get install` in each job increases network-related flakiness and runtime.
- `--enable-werror` can cause failures on new compiler warnings unrelated to functional regressions.
- High parallel test flag (`-j14`) may expose nondeterministic failures on smaller/contended runners.
- Manual SSH config mutation in CI home dir is a hidden test prerequisite that may surprise maintainers.

**Study Notes**
- Good example of composable CI via reusable command blocks.
- Notable quality gate pattern: fail-fast configure with `tail config.log` for diagnostics.
- Variant-specific configure commands map directly to feature-surface testing strategy; useful when auditing curl option coverage in CI.

