# Research: sources/base-system/libarchive/configure.ac

Source group: `group-003593-ed623dc11741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/configure.ac`

**Purpose**
- Top-level Autoconf/Automake script for libarchive and companion tools (`bsdtar`, `bsdcat`, `bsdcpio`, `bsdunzip`).
- Defines project/tool versions, computes libtool ABI triplet, probes platform/compiler/library capabilities, and emits `config.h`, `Makefile`, and pkg-config data.

**Important symbols and configuration**
- Version macros: `LIBARCHIVE_VERSION_S`, `LIBARCHIVE_VERSION_N` and mirrored tool version strings.
- ABI/versioning: `ARCHIVE_INTERFACE`, `ARCHIVE_REVISION`, `ARCHIVE_LIBTOOL_VERSION`.
- Build toggles: `--enable/disable-{bsdtar,bsdcat,bsdcpio,bsdunzip}`, static/shared selection via `AM_CONDITIONAL`.
- Platform conditionals: `INC_WINDOWS_FILES`, `INC_CYGWIN_FILES`, `PLATFORMCPPFLAGS`, Windows API level defines (`_WIN32_WINNT`, `WINVER`, `NTDDI_VERSION`).
- Feature defines generated into `config.h`: compression, crypto backends, ACL/xattr mode, type/function availability, visibility support (`__LIBARCHIVE_ENABLE_VISIBILITY`).
- Crypto probe framework: custom macros `CRYPTO_CHECK` and `CRYPTO_CHECK_WIN` that compile-link test digest implementations via backend-specific macros.

**Dependencies detected/probed**
- Build/tooling: Autoconf 2.71+, Automake, Libtool, pkg-config.
- Compression/checksum: `zlib`, `bz2`, `libb2`, `lz4`, `zstd`, `liblzma`, optional `lzo2`.
- Charset/XML/regex: `iconv` (+ possibly `libcharset`), `libxml2` or fallback `expat`, regex via libc/libregex/PCRE/PCRE2 POSIX wrappers.
- Metadata/security: xattr libs/APIs, ACL stacks (`libacl`, `librichacl`, Solaris/FreeBSD/Darwin variants).
- Crypto backends: libc/libsystem, OpenSSL, mbedTLS, nettle, libmd, Windows CNG/CryptoAPI paths.
- Extensive POSIX/system header/function/type probes across Linux/BSD/macOS/Solaris/Windows-like hosts.

**Integration role**
- Central capability gate for the whole source tree: determines which code paths compile, which binaries are built, and what `Makefile` conditionals/`config.h` macros downstream C files rely on.
- Feeds packaging metadata (`build/pkgconfig/libarchive.pc`) and affects link flags (`DEAD_CODE_REMOVAL`, optional libs in `LIBS`, `LIBSREQUIRED`).

**Risks / review flags**
- High complexity and many nested conditionals increase maintenance and portability regression risk.
- Potential typo risk: bsdcpio shared check uses `enabled_shared` (not `enable_shared`), which may bypass intended validation.
- Potential probe-variable mismatch risk in PCRE2 retry branch (`pcre2_regexec` probed but condition checks `ac_cv_lib_pcre2_pcre_exec`).
- `CRYPTO_CHECK` compiles embedded `archive_digest.c` during configure; sensitive to CPPFLAGS/include ordering and can fail in cross/strict toolchains.
- Repeated version propagation (m4 macro, shell var, `AC_DEFINE`, `AC_SUBST`) is error-prone if one path is updated and another is missed.

**Study notes**
- Read this file in layers: `versioning -> target conditionals -> optional libs -> ACL/xattr -> crypto -> output`.
- When debugging feature absence, inspect `config.log` for the specific `AC_CHECK_*`/`AC_LINK_IFELSE` probe named here.
- For packaging changes, track interactions among `LIBS`, `LIBSREQUIRED`, and `PKG_CHECK_MODULES` branches.

