# Research: sources/base-system/btrfs-progs/autogen.sh

## Purpose
Bootstrap script that generates autotools build system files from SCM checkout.

## Important Symbols/Config
- Validates top-level invocation by checking `btrfs.c` presence.
- Checks required tools: `autoconf`, `autoheader`, `automake`, optional `pkg-config` warning.
- Runs `aclocal`, `autoconf`, `autoheader` with optional env opts (`AL_OPTS`, `AC_OPTS`, `AH_OPTS`).
- Copies helper files (`config.guess`, `config.sub`, `install-sh`) into `config/` from automake/libtool locations.

## Dependencies
- Depends on GNU autotools stack and filesystem layout under `config/`.

## Integration Role
Required first step for git-based builds before `./configure` exists.

## Risks
- Tool version mismatches or missing helper files cause bootstrap failure.
- Assumes traditional automake install paths as fallback search locations.

## Study Notes
Script intentionally prefers installed helper files over maintaining generated copies in git tree.
