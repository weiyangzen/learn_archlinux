# Research: sources/base-system/bash/NOTES

## Purpose
Platform-specific build and runtime notes, explicitly marked “very dated.” It records historical portability issues, toolchain caveats, and workaround recipes across many Unix-like systems.

## Important Symbols and Config
- Frequent configure/build guidance:
  - `--without-gnu-malloc`, `--disable-multibyte`, `--enable-static-link`.
  - Tool/env overrides (`CC=`, `AR=`, `RANLIB=`, `STATIC_LD=`, `LOCAL_LIBS=`).
- Troubleshooting guidance for locale collation (`LC_COLLATE=C`) and library/linker behavior (Solaris `-ldl`, `-lnsl`, static/dynamic mixes).
- Contains historically sensitive security note around setuid behavior and `-p`/`sh` invocation patching.

## Dependencies
- Depends on historical OS/compiler/linker behavior (AIX, Solaris, IRIX, NetBSD, Minix, Interix, Cygwin/BeOS cross builds, etc.).
- References external build tools and versions (`bison`, `make`, `yacc`, GNU utils) that can affect successful build outputs.

## Integration Role
- Acts as institutional memory for edge-case platforms and nonstandard build environments.
- Useful when modern build failures resemble old linker/allocator/locale/toolchain faults.

## Risks
- High staleness risk: many items target obsolete OS versions and toolchains.
- Workarounds can be unsafe or obsolete (e.g., setuid/system(3)-related patch note).
- Blindly applying notes may conflict with current autoconf logic or modern security expectations.

## Study Notes
- Treat as fallback diagnostics, not baseline guidance.
- Validate each recommendation against current `configure --help`, current platform behavior, and current security posture before adoption.
