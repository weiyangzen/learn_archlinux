# Research: sources/base-system/btrfs-progs/ci/ci-build-musl-i386

## Purpose
32-bit musl-oriented build wrapper that packages a selected branch and builds inside `ci-musl-i386` container.

## Important Symbols / Config
- `CIIMAGEDIR=ci/images/ci-musl-i386`.
- Standard branch resolution and tarball generation with `GITCOMMIT` provenance.
- Build command:
  - `./docker-run -- ./test-build devel --disable-documentation --disable-backtrace --disable-libudev "$@"`
- Shares feature disables with x86_64 musl variant, adding architecture coverage.

## Dependencies
- Git commands (`log`, `archive`).
- Tar/gzip and Docker runtime.
- i386 musl image helper scripts.

## Integration Role
Provides CI signal for both alternate libc and 32-bit architecture compatibility, aligning with README’s stated need for partial 32-bit coverage.

## Risks
- 32-bit container execution is commonly fragile on 64-bit hosts.
- Same disabled-feature blind spots as musl x86_64 target.
- No strict shell fail-fast setting.

## Study Notes
- High value for catching integer-size/ABI issues; low reliability environments may require reruns and host configuration checks.
