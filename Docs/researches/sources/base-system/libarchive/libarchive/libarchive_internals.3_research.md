# Research: sources/base-system/libarchive/libarchive/libarchive_internals.3

Source group: `group-003641-cc8090425198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/libarchive-formats.5`
- **Purpose:** Reference manpage enumerating archive/container formats libarchive can read/write, with per-format limits and compatibility behavior.
- **Important symbols/configuration:** Format names and variants (`gnutar`, `pax`, `restricted pax`, `ustar`, `v7`, cpio variants, shar/shardump, ISO9660, zip, ar, mtree, 7z/CAB/LHA/RAR/WARC/XAR). Notes about pax keys (`SCHILY.*`, `LIBARCHIVE.*`), zip features (Zip64, AES read, streaming vs seeking), ISO9660 extension precedence (Joliet over Rockridge).
- **Dependencies:** Tied to `libarchive(3)` APIs and related tools/manpages (`tar(5)`, `mtree(5)`, `cpio(5)`); operational behavior depends on optional crypto/compression support.
- **Integration role:** Canonical capability matrix for consumers deciding which formats/options to enable and what edge cases to expect.
- **Risks:** Several sections are explicitly incomplete (`TODO` for 7-Zip/CAB/LHA/Warc/XAR); can mislead if treated as exhaustive. Some behavior is compatibility-sensitive (e.g., restricted pax extracting `PaxHeader`, ISO9660 Joliet hardlink/symlink loss, zip streaming limitations).
- **Study notes:** Use this as “what is supported and with what caveats,” then verify exact behavior in specific format reader/writer source files.

## `sources/base-system/libarchive/libarchive/libarchive.3`
- **Purpose:** Top-level public API overview for libarchive read/write streaming model and companion disk APIs.
- **Important symbols/configuration:** Core object types (`struct archive`, `struct archive_entry`), API families (`archive_read_*`, `archive_write_*`, `archive_read_disk_*`, `archive_write_disk_*`), return codes (`ARCHIVE_OK`, `ARCHIVE_WARN`, `ARCHIVE_FATAL`), error retrieval (`archive_errno`, `archive_error_string`).
- **Dependencies:** Relies on format/filter modules plus system locale/charset handling and possible external decompressors.
- **Integration role:** Entry point documentation for application integration and control flow assumptions (serial iteration, no random/in-place mutation).
- **Risks:** Manpage timestamp is old (2012) and includes known limitations/bugs that may have changed; treat as conceptual baseline, not guaranteed current behavior. Locale-dependent charset conversion can create cross-platform filename issues.
- **Study notes:** Pair this page with `archive_read(3)`, `archive_write(3)`, and `archive_entry(3)` when tracing caller-visible semantics.

## `sources/base-system/libarchive/libarchive/libarchive_changes.3`
- **Purpose:** Migration/change log for libarchive 2→3 interface changes.
- **Important symbols/configuration:** Filter stack transition (`*_set_compression_*` → `*_add_filter_*`), type widening to `int64_t`, deprecation/replacement map for functions/macros.
- **Dependencies:** Compile-time version checks (`ARCHIVE_VERSION_NUMBER`) for compatibility shims in downstream code.
- **Integration role:** Upgrade guide for ABI/API transition and symbol replacement.
- **Risks:** Document is scoped to libarchive3 introduction (2011-era); useful for legacy maintenance but not full current deprecation status. Type-width changes can create truncation/security bugs if callers cast to narrow platform types.
- **Study notes:** If auditing legacy consumers, this file is the authoritative mapping table for renamed/removed symbols.

## `sources/base-system/libarchive/libarchive/libarchive_internals.3`
- **Purpose:** Internal architecture note for libarchive’s layered design and handler lifecycle.
- **Important symbols/configuration:** Layer model (API/format/filter/I-O), bidder mechanism, callback contracts (`read`, `skip`, `read_ahead`, `consume`), internal registration concept (`__archive_read_register_compression`), decompressor/format lifecycle stages.
- **Dependencies:** Strongly tied to internal structs/function pointers and client callback behavior.
- **Integration role:** Design guidance for implementing/extending readers/filters and understanding stream-first constraints.
- **Risks:** Partially incomplete (`XXX` placeholders for write/API sections), so not a full internal spec. Also references historical behavior changes (pre-2.4.0 bidding strategy) that matter when reading old code.
- **Study notes:** Best used as architectural intent; confirm exact contracts in current header/source implementations before modifying internals.

## `sources/base-system/libarchive/libarchive/module.modulemap`
- **Purpose:** Clang module map defining importable module `CArchive`.
- **Important symbols/configuration:** 
  - `module CArchive { header "archive.h"; header "archive_entry.h"; }`
- **Dependencies:** Clang modules / Objective-C `@import` / Swift C module import pipeline.
- **Integration role:** Controls public header exposure for module-based consumers; does not affect traditional `#include` builds.
- **Risks:** If new public headers are added but not listed, module consumers may miss APIs despite C headers existing.
- **Study notes:** Keep synchronized with installed public headers and packaging layout.

## `sources/base-system/libarchive/libarchive/mtree.5`
- **Purpose:** Formal textual format spec for mtree hierarchy description files.
- **Important symbols/configuration:** Line classes (blank/comment/special/relative/full), commands (`/set`, `/unset`), escaping rules (backslash + 3 octal digits), keyword catalog (`type`, `mode`, `uid/gid`, hashes, `contents`, `optional`, `nochange`, etc.).
- **Dependencies:** Related tools (`mtree(8)`, `cksum(1)`, `find(1)`), filesystem semantics (device formats, flags, links).
- **Integration role:** Input/output contract for libarchive mtree reader/writer behavior and interoperability with BSD mtree tooling.
- **Risks:** Multiple lines per file and relative/full path constraints can be mishandled by simplistic parsers. Hash algorithm fields include legacy digests (MD5/SHA-1), with security implications if used for trust decisions.
- **Study notes:** Useful when debugging mtree parsing defaults/inheritance (`/set`) and metadata verification mismatches.

## `sources/base-system/libarchive/libarchive/tar.5`
- **Purpose:** Detailed tar format and variant specification, including historical and vendor extensions.
- **Important symbols/configuration:** Header structs (`header_old_tar`, `header_posix_ustar`, `header_gnu_tar`), typeflags (`0..7`, `x/g`, GNU `L/K/S/...`, Solaris/AIX extensions), pax key semantics (`path`, `linkpath`, `SCHILY.*`, `LIBARCHIVE.*`), numeric encoding extensions (base-256, no terminator).
- **Dependencies:** POSIX/pax standards context; interoperability with GNU tar, star, Solaris/AIX/macOS behaviors.
- **Integration role:** Ground truth for understanding parser/writer edge cases, especially path length, sparse files, ACL/xattr transport, and extension precedence.
- **Risks:** Contains explicit uncertain markers (`XXX check this`, `XXX More Details Needed`), so some vendor-history details are provisional. Hardlink-with-data pax rule and nonstandard GNU records are common interoperability pitfalls.
- **Study notes:** Essential for format-level debugging; correlate with `libarchive-formats.5` for “supported by libarchive” vs “exists in tar ecosystem”.

## `sources/base-system/libarchive/libarchive/xxhash.c`
- **Purpose:** Embedded xxHash32 implementation wrapper used by libarchive when LZ4 support is enabled.
- **Important symbols/configuration:** Compile gate `#ifdef HAVE_LIBLZ4`; exported dispatch table `const struct archive_xxhash __archive_xxhash`; core functions `XXH32`, `XXH32_init/update/digest`; tuning macros (`XXH_USE_UNALIGNED_ACCESS`, `XXH_FORCE_NATIVE_FORMAT`).
- **Dependencies:** `archive_platform.h`, `archive_xxhash.h`, standard C runtime; build-time LZ4 feature macro.
- **Integration role:** Provides hash function pointers to libarchive components expecting `archive_xxhash` abstraction; supplies null function pointers when LZ4 is absent.
- **Risks:** Old vendored snapshot (2012–2014 era comments/URL) may lag upstream fixes/perf changes. Behavior differs by architecture alignment/endian paths; misconfiguration could affect performance portability. Null table in non-LZ4 builds requires callers to handle absent hash ops safely.
- **Study notes:** Audit call sites of `__archive_xxhash` for null-check discipline and feature-flag assumptions.

