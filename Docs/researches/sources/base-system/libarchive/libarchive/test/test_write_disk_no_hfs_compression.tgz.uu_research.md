# Research: sources/base-system/libarchive/libarchive/test/test_write_disk_no_hfs_compression.tgz.uu

Source group: `group-003672-b8140c19cbb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_hfs_compression.tgz.uu`
- **Purpose:** Uuencoded binary fixture (`begin 644 ...`) for an HFS+ compression write-to-disk test.
- **Important symbols/config:** Uuencode container naming target `test_write_disk_hfs_compression.tgz`; payload is opaque in-source.
- **Dependencies:** Test harness must decode `.uu` into `.tgz` before extraction; downstream test likely requires Apple-specific xattr/UF_COMPRESSED behavior.
- **Integration role:** Data source for regression coverage of macOS HFS compression restore paths.
- **Risks:** Fixture corruption is hard to review by diff; accidental whitespace/line-wrap changes can silently break decode/extract.
- **Study notes:** Pair with the matching C test (`test_write_disk_hfs_compression.c`) to map exact expected files/flags/xattrs.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_lookup.c`
- **Purpose:** Verifies `archive_write_disk` UID/GID lookup behavior, custom callback registration, deregistration, and cleanup invocation.
- **Important symbols/config:** `group_lookup/group_cleanup`, `user_lookup/user_cleanup`, magic sentinels `gmagic=0x13579`, `umagic=0x1234`, `archive_write_disk_set_*_lookup`, `archive_write_disk_set_standard_lookup`.
- **Dependencies:** libarchive write-disk API; platform user/group database for “standard lookup” branch; Windows has expected fallback differences.
- **Integration role:** Guards callback lifecycle and identity mapping semantics used during extraction ownership restoration.
- **Risks:** Uses `archive_read_free(a)` on an object created by `archive_write_disk_new()`; works if internals share free path, but it is API-surprising and brittle.
- **Study notes:** Confirm whether intentional cross-free is supported contractually or legacy tolerance.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_mac_metadata.c`
- **Purpose:** macOS-only test for restoring Mac metadata with and without HFS compression.
- **Important symbols/config:** Compile gate `__APPLE__ && UF_COMPRESSED && HAVE_SYS_XATTR_H && HAVE_ZLIB_H`; options `ARCHIVE_EXTRACT_MAC_METADATA` and `ARCHIVE_EXTRACT_NO_HFS_COMPRESSION`; helper `has_xattr`; ACL normalizer `clean_acl`.
- **Dependencies:** `listxattr`, ACL APIs, UF_COMPRESSED filesystem support, fixture `test_write_disk_mac_metadata.tar.gz`.
- **Integration role:** Validates metadata fidelity (flags, xattrs, ACL text) and behavioral toggle for disabling HFS compression.
- **Risks:** ACL string matching is environment-sensitive (`Guest` rewrite workaround); test can still be fragile across OS ACL formatting changes.
- **Study notes:** Good reference for expected interaction between decmpfs/resource fork xattrs and extract options.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_mac_metadata.tar.gz.uu`
- **Purpose:** Uuencoded gzip-tar fixture for `test_write_disk_mac_metadata`.
- **Important symbols/config:** Encodes `test_write_disk_mac_metadata.tar.gz`; consumed via `extract_reference_file`.
- **Dependencies:** Uu decode + gzip/tar decode path in test framework.
- **Integration role:** Provides a controlled archive containing macOS metadata cases (`file3` plus ACL/xattr expectations in test).
- **Risks:** Binary fixture is non-self-describing in review; difficult to audit semantic changes without decoding.
- **Study notes:** Decode locally when investigating ACL/xattr regressions to inspect actual stored headers/AppleDouble payloads.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_no_hfs_compression.c`
- **Purpose:** Tests default HFS compression behavior vs explicit `ARCHIVE_EXTRACT_NO_HFS_COMPRESSION`.
- **Important symbols/config:** Same macOS gate as above; `has_xattr`; compares `UF_COMPRESSED`, sizes, and `com.apple.ResourceFork`/`com.apple.decmpfs` across `hfscmp` and `nocmp`.
- **Dependencies:** macOS xattr/flags APIs; fixture `test_write_disk_no_hfs_compression.tgz`.
- **Integration role:** Ensures extraction option toggles compression decisions without altering final file contents.
- **Risks:** Expectations depend on filesystem and kernel compression heuristics represented in fixture; platform drift could invalidate assumptions.
- **Study notes:** Useful for understanding which files should auto-compress (e.g., README/Makefile) under default extraction.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_no_hfs_compression.tgz.uu`
- **Purpose:** Uuencoded tar-gzip fixture for no-HFS-compression test matrix.
- **Important symbols/config:** Encodes `test_write_disk_no_hfs_compression.tgz`; archive contains `file1`, `README`, `NEWS`, `Makefile` used by assertions.
- **Dependencies:** Test framework reference extraction; binary decode integrity.
- **Integration role:** Supplies deterministic metadata/content profile for compression/no-compression A/B extraction runs.
- **Risks:** Very large opaque payload; subtle corruption may only surface late during extraction/assertion.
- **Study notes:** If failures occur, first verify uu decode integrity and per-entry xattr state after unpack.

### FILE: `sources/base-system/libarchive/libarchive/test/test_write_disk_perms.c`
- **Purpose:** Broad permission/ownership restore regression test, including overwrite semantics, SUID/SGID corner cases, and owner/group failure modes.
- **Important symbols/config:** `UMASK 022`; effective-ID wrappers (`geteuid/getegid`); `searchgid()/altgid()/invalidgid()/defaultgid()` probing with `fchown`; options combos of `ARCHIVE_EXTRACT_PERM`, `ARCHIVE_EXTRACT_OWNER`, `ARCHIVE_EXTRACT_NO_OVERWRITE`.
- **Dependencies:** POSIX ownership/permission syscalls and semantics; excluded on native Win32.
- **Integration role:** Core safety/compatibility coverage for archive extraction privilege handling and “opportunistic” setid restoration logic.
- **Risks:** Behavior varies heavily by runtime privilege/group membership; root/non-root branches and group topology can skip or alter coverage.
- **Study notes:** This file documents intended policy decisions well (especially SGID without OWNER): drop unsafe setid silently unless owner restore was explicitly requested.

