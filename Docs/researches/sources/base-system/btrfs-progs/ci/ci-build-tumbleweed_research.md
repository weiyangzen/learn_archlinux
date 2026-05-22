# Research: sources/base-system/btrfs-progs/ci/ci-build-tumbleweed

## Purpose
Build wrapper for openSUSE Tumbleweed container, validating current/selected branch on a rolling distribution profile.

## Important Symbols And Config
- `CIIMAGEDIR=ci/images/ci-openSUSE-tumbleweed-x86_64`.
- Standard source archive flow with embedded branch/hash metadata.
- Invocation: `./test-build devel --disable-documentation "$@"`.

## Dependencies
- Git, tar, gzip.
- Docker and image-local `docker-build`/`docker-run`/`test-build` scripts.

## Integration Role
Provides rolling-release compatibility signal, complementing fixed-release targets like Leap/EL variants.

## Risks
- Rolling distro package churn can introduce intermittent breakage not related to project code.
- Wrapper has no explicit pinning or retries for environment volatility.

## Study Notes
- Functionally one of the least constrained wrappers (fewer disable flags), useful for broader feature-path validation.
