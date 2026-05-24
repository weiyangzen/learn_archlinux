# Folder Research: sources/base-system/bash/cross-build

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/cross-build/cygwin32.cache`

- Status: `OK`
- Pre-seeded Autoconf/Bash configure cache for cross-building Bash targeting `i686-pc-cygwin`. It avoids running probe binaries on the target by hardcoding feature-test outcomes.
- - Target identity: `ac_cv_build`, `ac_cv_host` set to `i686-pc-cygwin`.

### `sources/base-system/bash/cross-build/msys32.cache`

- Status: `OK`
- Autoconf/Bash cache preset for cross-building Bash to `i686-pc-msys`, pre-answering platform tests for MSYS32 environments.
- - Target triplet: `ac_cv_build`, `ac_cv_host` are `i686-pc-msys`.

### `sources/base-system/bash/cross-build/opennt.cache`

- Status: `OK`
- Cross-build configure cache for Bash on OpenNT/Interix-like environment, capturing a narrower and older UNIX-compatibility surface than Cygwin/MSYS presets.
- - Dynamic loading unavailable: `ac_cv_func_dlopen=no`, `ac_cv_func_dlsym=no`, `ac_cv_header_dlfcn_h=no`.

### `sources/base-system/bash/cross-build/qnx.cache`

- Status: `OK`
- Minimal Bash cross-build cache for QNX target, containing only Bash-specific `bash_cv_*` overrides rather than full Autoconf `ac_cv_*` matrix.
- - Integer conversion declarations forced present: `bash_cv_decl_strto*` family all `yes`.

### `sources/base-system/bash/cross-build/x86-beos.cache`

- Status: `OK`
- Small, hand-curated configure cache for cross-compiling Bash to x86 BeOS; comments document rationale for several forced results.
- - Explicit platform model: little-endian, 32-bit pointer/int/long (`ac_cv_c_bigendian=no`, `ac_cv_sizeof_char_p=4`, `ac_cv_sizeof_long=4`).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
