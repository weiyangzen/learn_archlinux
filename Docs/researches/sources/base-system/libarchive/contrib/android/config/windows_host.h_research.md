# Research: sources/base-system/libarchive/contrib/android/config/windows_host.h

Source group: `group-003609-5dac2ee246da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/contrib/android/config/android.h`

**Purpose**
- Static platform feature map for building libarchive on Android targets.
- Acts like a hand-maintained `config.h` equivalent, enabling/disabling code paths via `HAVE_*` and related macros.

**Important symbols/configuration**
- Include guard and marker: `ARCHIVE_PLATFORM_H_ANDROID_INCLUDED`, `__LIBARCHIVE_CONFIG_H_INCLUDED`.
- API-gated capabilities via `__ANDROID_API__ > 20`: enables `HAVE_FSTATVFS`, `HAVE_STATVFS`, `HAVE_TIMEGM`, `HAVE_SYS_XATTR_H`, `HAVE_LINUX_FIEMAP_H`, `HAVE_SYS_STATVFS_H`.
- Core FS/process feature toggles: `HAVE_OPENAT`, `HAVE_FSTATAT`, `HAVE_UTIMENSAT`, `HAVE_FORK`, with explicit negatives like `HAVE_CLOSEFROM 0`, `HAVE_CLOSE_RANGE 0`.
- Compression/crypto linkage assumptions: `HAVE_LIBLZMA`, `HAVE_LIBZ`, `HAVE_ZLIB_H`.
- ABI/behavior assumptions: `SIZEOF_WCHAR_T 4`, `STRERROR_R_CHAR_P 1`, `LSTAT_FOLLOWS_SLASHED_SYMLINK 1`.

**Dependencies**
- Direct dependency on `<android/api-level.h>`.
- Implies Bionic/libc and Linux-kernel-header availability for enabled headers/features.
- Expects build to provide zlib/lzma when corresponding code is compiled.

**Integration role**
- Consumed by libarchive portability layer to select Android-safe implementations at compile time.
- Reduces configure-time probing in Android/cross-build contexts.

**Risks**
- API-level gating is coarse (`> 20` only for a subset), so newer/older NDK mismatches can slip through.
- Hardcoded positives may drift from real toolchain/sysroot capabilities.
- Duplicate define appears (`HAVE_SYS_TIME_H` twice), harmless but indicates manual-maintenance risk.

**Study notes**
- Compare with upstream generated `config.h` for the specific NDK/API level to detect stale toggles.
- Validate any macro used in security/metadata paths (`xattr`, `fiemap`, time functions) against current target API matrix.

---

## `sources/base-system/libarchive/contrib/android/config/linux_host.h`

**Purpose**
- Feature map for building Android-related libarchive components when build host is Linux.
- Similar to `android.h` but assumes richer host-side libc/kernel support.

**Important symbols/configuration**
- Enables host-specific capabilities absent in Android target config: `HAVE_CLOSEFROM 1`, `HAVE_CLOSE_RANGE 1`, `HAVE_FUTIMENS 1`, `HAVE_POSIX_SPAWNP 1`, `HAVE_SPAWN_H 1`.
- Locale/iconv and metadata features enabled: `HAVE_ICONV`, `HAVE_ICONV_H`, `HAVE_LANGINFO_H`, `HAVE_NL_LANGINFO`, `HAVE_SYS_XATTR_H`.
- Linux specifics: `HAVE_LINUX_FIEMAP_H`, `HAVE_STATVFS`, `HAVE_FSTATVFS`, `HAVE_SYS_STATVFS_H`.
- Build behavior knobs: `_GNU_SOURCE 1`, `ICONV_CONST`, `SIZEOF_WCHAR_T 4`, `STRERROR_R_CHAR_P 1`.

**Dependencies**
- GNU/Linux userspace and headers are assumed.
- Depends on libz and liblzma availability.
- Relies on GNU extensions because `_GNU_SOURCE` is forced.

**Integration role**
- Provides host capability declarations for tooling or host-built libarchive pieces in Android contrib workflows.
- Ensures host binaries use optimized/available Linux code paths.

**Risks**
- `_GNU_SOURCE` can subtly alter API visibility and function signatures; must stay consistent across compilation units.
- Hardcoded modern features (`close_range`) may break on older host distros/kernels if headers/runtime mismatch.
- Potential divergence from actual CI/build-host matrices if not regenerated.

**Study notes**
- Check where this header is selected vs `android.h` to avoid host/target macro leakage in cross-compiles.
- Audit features with runtime dependencies (`close_range`, spawn, xattr) for fallback handling in libarchive code.

---

## `sources/base-system/libarchive/contrib/android/config/windows_host.h`

**Purpose**
- Large configure-generated `config.h` variant for Windows host builds in the Android contrib area.
- Captures Windows capability gaps and substitutes for POSIX-oriented libarchive code.

**Important symbols/configuration**
- Windows crypto backend explicitly enabled: `ARCHIVE_CRYPTO_*_WIN` for MD5/SHA1/SHA256/SHA384/SHA512.
- Windows API targeting pinned old: `WINVER 0x0500`, `_WIN32_WINNT 0x0500`.
- File/ABI knobs: `_FILE_OFFSET_BITS 64`, `SIZEOF_WCHAR_T 2`.
- Many POSIX APIs intentionally absent (`HAVE_FORK`, `HAVE_OPENAT`, `HAVE_SYMLINK`, `HAVE_XATTR*` mostly undefined).
- Windows-specific availability: `HAVE_WINDOWS_H`, `HAVE_WINIOCTL_H`, `HAVE_BCRYPT_H`, `HAVE_STRNCPY_S`, `HAVE_CTIME_S`, `HAVE_LOCALTIME_S`.
- Workarounds/quirks: `HAVE_LSTAT_EMPTY_STRING_BUG`, `HAVE_STAT_EMPTY_STRING_BUG`, `gid_t/uid_t` typedef fallbacks.

**Dependencies**
- Generated from autotools (`configure`/`autoheader`) and tied to that probe environment.
- Depends on Windows headers/libs, notably BCrypt for hashing paths.
- Likely assumes mingw/cygwin-style portability layer depending on toolchain.

**Integration role**
- Drives conditional compilation so libarchive can compile on Windows hosts despite POSIX-heavy codebase.
- Selects Windows-native crypto/time/string/file APIs and disables unsupported Unix branches.

**Risks**
- Stale generated header can misrepresent current Windows SDK/toolchain capabilities.
- Old API target (`0x0500`) may suppress newer secure/modern APIs and behavior.
- Typedef overrides (`gid_t`, `uid_t`) can conflict with other headers if include order shifts.
- Large undef matrix increases risk of accidental dead code or untested fallback branches.

**Study notes**
- Verify which build path consumes this header (native Windows host vs cross-host utility) before changing macros.
- If modernizing, reassess `_WIN32_WINNT`, crypto backend choice, and long-path/file-time behavior together.
- Compare against current upstream Windows config output to identify drift.

