# Research: sources/base-system/bash/lib/intl/config.charset
- Purpose: Shell generator for OS-specific charset alias tables used by locale/encoding canonicalization workflows.
- Important symbols/config: `case "$os"` dispatch emits `ALIAS CANONICAL` pairs; handles many historical targets (aix, hpux, solaris, freebsd, djgpp, etc.).
- Dependencies: POSIX shell + `sed`; host triplet argument parsing.
- Integration role: Build/install-time data source for charset alias resolution in gettext toolchain/runtime support.
- Risks: Statically curated mappings can age badly; wrong mapping yields mojibake or failed conversion.
- Study notes: Linux/glibc branch intentionally minimal for modern iconv-capable systems.
