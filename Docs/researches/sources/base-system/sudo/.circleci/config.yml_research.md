# Research: sources/base-system/sudo/.circleci/config.yml

Source group: `group-008227-4ed716e569f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/.circleci/config.yml`

**Purpose**
- Defines CircleCI pipeline for `sudo` build+test on Linux and macOS.
- Exercises multiple Linux feature variants (Kerberos, LDAP, wolfSSL, static sudoers, no logsrvd, intended no intercept) and then runs `make check` against each built workspace.

**Important symbols / configuration**
- `version: 2.1` with reusable parameterized job `build_linux`.
- `build_linux` parameters toggle configure flags passed to `./scripts/mkpkg` via CircleCI template expressions:
  - `<<# ... >>` include-on-true
  - `<<^ ... >>` include-on-false
- Hardening flags enabled in Linux builds: `--enable-warnings --enable-werror --enable-sanitizer`.
- `test_linux` sets `ASAN_OPTIONS=detect_leaks=0` due ptrace limits in CI.
- macOS jobs pin `xcode: 26.2.0`.
- Workspace handoff uses `persist_to_workspace` / `attach_workspace`.

**Dependencies**
- External build environments:
  - Docker image: `docker.io/sudoproject/ubuntu:latest` (Linux)
  - CircleCI macOS executor with Xcode 26.2.0
- Repo tooling:
  - `./scripts/mkpkg`
  - `make check`
- Feature libs implied by flags (Kerberos/LDAP/SSSD/wolfSSL) must exist in CI image.

**Integration role**
- Acts as the CI compatibility matrix for optional sudo features and platform support.
- Ensures each variant is built first, then tested in a dependent job (`requires`), preventing test/build drift.

**Risks / anomalies**
- Likely config bug: `build-linux-nointercept` sets `logsrvd: false` instead of `intercept: false`, so intercept-disabled path may never be tested.
- `:latest` Docker tag is mutable, reducing reproducibility.
- Persisting workspace path `.` can be heavy and may retain unnecessary artifacts.
- Main-branch filters are only on build jobs; downstream behavior on non-main depends on CircleCI skip semantics and can obscure intent.

**Study notes**
- Verify `scripts/mkpkg` option names (`--with-kerb5`, `--disable-intercept`, etc.) match expected configure switches.
- Confirm whether the `krb5` path intentionally adds `--without-pam`.
- Check CI history for whether any job actually validates intercept-disabled builds.

