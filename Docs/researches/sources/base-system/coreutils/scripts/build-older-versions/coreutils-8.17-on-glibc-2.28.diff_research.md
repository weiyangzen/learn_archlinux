# Research: sources/base-system/coreutils/scripts/build-older-versions/coreutils-8.17-on-glibc-2.28.diff

Source group: `group-001154-5a1b802c29ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/scripts/build-older-versions/.gitignore`
- Purpose: Ignore local build artifacts for this helper workflow.
- Important symbols/configuration: Single rule `build/`.
- Dependencies: Assumes script output is placed under `build/`.
- Integration role: Keeps generated tarballs, extracted trees, and logs out of VCS.
- Risks: If meaningful debug artifacts are only in `build/`, they can be missed unless copied elsewhere.
- Study notes: Confirms this directory is meant for reproducible, throwaway local builds.

## `sources/base-system/coreutils/scripts/build-older-versions/README.older-versions`
- Purpose: Explains why old coreutils fail on newer glibc and how to patch/build them.
- Important symbols/configuration: Version-to-patch matrix; `--program-suffix`; install target `$HOME/old-coreutils`; common symlink dir `$HOME/old-coreutils/bin`.
- Dependencies: GNU tar/wget/patch/make toolchain; glibc behavior changes (2.27 deprecation, 2.28 removal).
- Integration role: Human-facing contract for `build-older-versions.sh` behavior and expected outputs.
- Risks: Manual procedures can drift from script logic; warns about long `configure` hangs on very old versions.
- Study notes: Core breakages are from removed `libio` internals and symbol name collisions (`tee`, `eaccess`, `futimens`).

## `sources/base-system/coreutils/scripts/build-older-versions/build-older-versions.sh`
- Purpose: Automates download, patch, build, install, and cross-version symlink setup for old coreutils.
- Important symbols/configuration: `PREFIX` defaulting to `$HOME/old-coreutils`; `get_patch_file`; `get_url`; patch apply with `--forward`; configure with `--program-suffix` and per-version `--prefix`.
- Dependencies: `wget`, `tar`, `patch`, `make`, POSIX shell; patch files colocated with script.
- Integration role: Operational entrypoint tying README policy to executable workflow.
- Risks: Patch failures can be silent because patch exit is intentionally ignored; summary message references `share/man` while symlink path uses `$PREFIX/man`; version pattern matching must be kept aligned with available patch files.
- Study notes: Script is idempotent-ish for existing tarballs/source dirs and symlinks, but not a strict clean-room rebuild tool.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-5.0-on-glibc-2.28.diff`
- Purpose: Make coreutils 5.0 compile/link on modern glibc.
- Important symbols/configuration: Adds `-lm` to `seq_LDADD`; renames internal functions `tee` -> `tee_FOO`, `eaccess` -> `eaccess_FOO`.
- Dependencies: Old source layout (`src/Makefile.in`, `src/tee.c`, `src/test.c`).
- Integration role: Special-case patch for earliest supported version.
- Risks: Manual renames can miss callsites in future rebases; `_FOO` naming is a local hack, not upstream semantic fix.
- Study notes: Addresses both link failure risk and symbol collision with newer libc exports.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-5.97-on-glibc-2.28.diff`
- Purpose: Resolve `futimens` naming conflict for 5.97–6.9 line.
- Important symbols/configuration: Renames `futimens` -> `futimens_FOO` in implementation, header, and callsites (`copy.c`, `touch.c`).
- Dependencies: gnulib time APIs in old coreutils tree.
- Integration role: Version-band patch to avoid glibc symbol conflict.
- Risks: ABI/API divergence from upstream naming; must patch all direct users to avoid unresolved refs.
- Study notes: Narrow-scope collision fix, unlike later patches that also touch stdio internals.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-6.10-on-glibc-2.28.diff`
- Purpose: Restore glibc detection logic after libc internals changed.
- Important symbols/configuration: Preprocessor checks widened to `defined _IO_EOF_SEEN || defined _IO_ferror_unlocked`.
- Dependencies: Internal `FILE` layout assumptions in `freadahead.c` and `fseterr.c`.
- Integration role: Transitional compatibility patch for 6.10 only.
- Risks: Continues reliance on private libc internals; compile-time macro heuristics may break on non-glibc/libc variants.
- Study notes: Minimal delta patch, targeted at macro guard failure rather than algorithm change.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-6.11-on-glibc-2.28.diff`
- Purpose: Adapt 6.11 to hidden `_IO_IN_BACKUP` and changed glibc internals.
- Important symbols/configuration: Local fallback `#define _IO_IN_BACKUP 0x100` when `_IO_EOF_SEEN` exists; broader glibc condition checks.
- Dependencies: `freadahead.c`, `fseterr.c` internal stdio assumptions.
- Integration role: Fixes compile-time breakages from glibc 2.28 header/internal churn.
- Risks: Hardcoded bitmask for private flag is fragile across libc versions/architectures.
- Study notes: Patch itself flags this with `FIXME: Do not rely on glibc internals.`

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-6.12-on-glibc-2.28.diff`
- Purpose: Extend 6.11-style fixes across more gnulib stdio helper files in 6.12.
- Important symbols/configuration: `_IO_EOF_SEEN` guard additions in `freadahead`, `freadptr`, `freadseek`, `fseterr`; `_IO_IN_BACKUP` fallback in `stdio-impl.h`.
- Dependencies: Multiple FILE-structure-accessing helpers that must stay consistent.
- Integration role: Baseline patch for 6.12 (and fallback guidance in script for adjacent unsupported versions).
- Risks: Coupled edits across sync-sensitive files can drift; private stdio access remains brittle.
- Study notes: Comments explicitly say “Keep this code in sync,” highlighting maintenance hazard.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-7.2-on-glibc-2.28.diff`
- Purpose: Compatibility patch for 7.2–8.3 generation (example diff against 7.6 tree).
- Important symbols/configuration: `_IO_EOF_SEEN` added to glibc detection in `freadahead/freadptr/freadseek/fseeko/fseterr`; `_IO_IN_BACKUP` fallback in `stdio-impl.h`.
- Dependencies: gnulib stdio internals and libc-specific branches.
- Integration role: Main patch bucket for early 7.x and early 8.x versions.
- Risks: File list breadth increases chance of partial-apply issues across minor versions.
- Study notes: Pattern matches later patch families almost exactly, indicating recurring upstream gnulib fix backport.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-8.13-on-glibc-2.28.diff`
- Purpose: Fix glibc 2.28 build failures for 8.13–8.16 line.
- Important symbols/configuration: Same `_IO_EOF_SEEN` and `_IO_IN_BACKUP` adjustments; disables `_GL_WARN_ON_USE(gets, ...)` in `stdio.in.h`.
- Dependencies: gnulib stdio portability layer and warning macros.
- Integration role: Mid-8.x patch family with one extra warning-suppression tweak.
- Risks: Commenting out `gets` warning may hide unsafe API usage during compile-time diagnostics.
- Study notes: Indicates some old headers/macros trigger modern toolchain friction beyond pure glibc internals.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-8.17-on-glibc-2.28.diff`
- Purpose: Same class of portability fixes for version 8.17.
- Important symbols/configuration: `_IO_EOF_SEEN` condition broadening; `_IO_IN_BACKUP` fallback; `gets` warning macro commented out.
- Dependencies: gnulib stdio implementation files and generated-like `stdio.in.h`.
- Integration role: Single-version patch split likely due to small source drift from 8.13 band.
- Risks: Security-warning suppression repeated; private-internal macro usage still unresolved technically.
- Study notes: Content is near-isomorphic with 8.18 patch, implying tight version-specific patch maintenance.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-8.18-on-glibc-2.28.diff`
- Purpose: Patch 8.18–8.23 versions for modern glibc compatibility.
- Important symbols/configuration: `_IO_EOF_SEEN` guards, `_IO_IN_BACKUP` fallback, `gets` warning suppression; keeps `HAVE___FREADPTRINC` branch intact in `freadseek.c`.
- Dependencies: libc feature-detection matrix including musl and BSD-family branches.
- Integration role: Larger compatibility band for late pre-8.24 releases.
- Risks: Mixed libc paths increase regression surface; preserving behavior across glibc/musl/BSD relies on fragile macro logic.
- Study notes: Demonstrates careful “surgical” edits that avoid changing non-glibc branches.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-8.24-on-glibc-2.28.diff`
- Purpose: Patch 8.24–8.29; adds one non-stdio fix required by newer headers.
- Important symbols/configuration: Same stdio macro/back-compat changes; adds `#include <sys/sysmacros.h>` in `mountlist.c`.
- Dependencies: Device-number macros moved/strictly declared in newer libc headers.
- Integration role: Final patch family before upstream coreutils versions build unpatched (8.30+).
- Risks: Header include fixes can be libc-specific; still depends on private stdio fields.
- Study notes: `mountlist.c` include addition shows failures were not only in gnulib stdio internals.

## `sources/base-system/coreutils/scripts/build-older-versions/coreutils-8.4-on-glibc-2.28.diff`
- Purpose: Patch 8.4–8.12 line for glibc 2.28+.
- Important symbols/configuration: `_IO_EOF_SEEN` guard updates across stdio helper files; `_IO_IN_BACKUP` fallback; disables `gets` warning macro.
- Dependencies: gnulib stdio internals and portability headers.
- Integration role: Early 8.x compatibility bucket referenced by script case mapping.
- Risks: Same private-libc dependency and warning-suppression caveats as adjacent 8.x patches.
- Study notes: This patch establishes the recurring template used by later 8.x patch files.

