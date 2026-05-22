# Research: sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/docker-build

## Purpose
Small helper script to build the CI container image from the local directory.

## Important Symbols / Config
- `prefix=kdave`: namespace prefix for produced image tag.
- `image=$(basename `pwd` | tr '[A-Z]' '[a-z]')`: image name derived from current directory, normalized to lowercase.
- `touch devel.tar.gz`: ensures Docker build context always contains the file expected by `COPY` in Dockerfile.
- `docker build -t "$prefix/$image" .`: creates image tag like `kdave/ci-opensuse-leap-16.0-x86_64`.

## Dependencies
- POSIX shell (`/bin/sh`).
- `basename`, `pwd`, `tr`, `touch`.
- Docker daemon/CLI.

## Integration Role
Entry point for local CI image creation before `docker-run`. It enforces a naming convention and avoids Dockerfile failure when `devel.tar.gz` is absent.

## Risks
- Directory-dependent naming means running from wrong location tags the wrong image.
- Backtick command substitution is legacy style; less robust than `$(...)` if script evolves.
- Hardcoded prefix may conflict with user/org registry conventions.

## Study Notes
- The `touch` behavior pairs with `test-build` logic: empty tarball is acceptable and later replaced by downloaded source if needed.
