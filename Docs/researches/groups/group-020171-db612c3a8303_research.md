## FILE: `sources/gaming/wine/libs/mpg123/src/include/fmt123.h`

- **Purpose**
  - Defines libmpg123/libout123 PCM encoding constants and tiny format utilities, intentionally decoupled from decoder internals.
  - Serves as the shared “audio format vocabulary” used by higher-level APIs.

- **Important symbols / configuration**
  - `enum mpg123_enc_enum`: bit-flag design for encoding families and concrete encodings (`MPG123_ENC_SIGNED_16`, `..._24`, `..._FLOAT_32`, etc.) plus `MPG123_ENC_ANY`.
  - `MPG123_SAMPLESIZE(enc)`: macro computing bytes/sample from encoding flags.
  - `MPG123_ZEROSAMPLE(enc, siz, off)`: macro defining per-byte silence representation (including special A-law/u-law cases).
  - `struct mpg123_fmt { long rate; int channels; int encoding; }`: compact format tuple for lists/selection flows.

- **Dependencies**
  - No external headers required here.
  - Consumed by `mpg123.h` and likely output/input layers that negotiate PCM formats.

- **Integration role**
  - Central contract between decoder output selection and client playback/buffering code.
  - Enables bitmask-based format capability tables and API calls that accept combined encoding sets.

- **Risks / gotchas**
  - All encodings are **native-endian**; byte-order conversion is caller responsibility unless other flags/API paths override behavior.
  - Macro logic depends on specific flag layout; custom/nonstandard encoding values can return `0` size.
  - `MPG123_ZEROSAMPLE` requires correct `siz/off` handling by caller; endian mistakes will produce non-silent output.
  - 24-bit note: comments indicate practical handling is derived from 32-bit output truncation, so quality/rounding expectations matter.

- **Study notes**
  - Treat encoding values as bitmasks, not strict enum domain values.
  - Prefer API helpers (`mpg123_encsize`) at runtime when available; macros are compile-time convenience.

---

## FILE: `sources/gaming/wine/libs/mpg123/src/include/mpg123.h`

- **Purpose**
  - Main public C API for libmpg123: lifecycle, decoding, format negotiation, seeking, metadata, equalizer/volume, custom I/O, and advanced parameter objects.
  - Includes ABI-compatibility and symbol-renaming machinery for enum safety and large-file variants.

- **Important symbols / configuration**
  - Versioning: `MPG123_API_VERSION 49`, `MPG123_PATCHLEVEL 3`.
  - Export/import: `MPG123_EXPORT` with `BUILD_MPG123_DLL` / `LINK_MPG123_DLL`.
  - Enum ABI mapping (default): function names remapped to `*2` non-enum signatures unless `MPG123_ENUM_API` is defined.
  - Large-file name mapping: `_FILE_OFFSET_BITS` + `MPG123_LARGENAME(...)` macro remaps functions (unless opted out).
  - Portable API split: many `off_t` APIs are conditionally excluded by `MPG123_PORTABLE_API`; explicit `...64` variants exist.
  - Core opaque types: `mpg123_handle`, `mpg123_pars`.
  - Key enums/groups:
    - Parameters and flags: `mpg123_parms`, `mpg123_param_flags`, `mpg123_param_rva`.
    - Feature probes: `mpg123_feature_set`.
    - Return/error protocol: `mpg123_errors` (`MPG123_OK`, `MPG123_ERR`, `MPG123_NEW_FORMAT`, `MPG123_NEED_MORE`, etc.).
    - Format and channel controls: `MPG123_MONO`, `MPG123_STEREO`, encoding APIs.
    - Metadata encodings and tag structs: `mpg123_string`, `mpg123_id3v1`, `mpg123_id3v2`, `mpg123_picture`, etc.

- **Dependencies**
  - Includes `"fmt123.h"`.
  - Uses `<stddef.h>`, `<stdint.h>`, and optionally `<sys/types.h>` for `off_t` / `ssize_t` paths.
  - Relies on build-system defines (`MPG123_PORTABLE_API`, `MPG123_ENUM_API`, large-file macros, DLL macros).

- **Integration role**
  - Acts as the full boundary between Wine-side consumers and bundled mpg123 decoder implementation.
  - Provides both “simple decode” flows (`open`/`read`) and advanced integration hooks (feed mode, index/seek control, custom reader callbacks, metadata extraction).
  - Maintains backward compatibility through symbol aliasing/remapping and dual APIs.

- **Risks / gotchas**
  - **ABI mismatch risk**: differing use of `MPG123_ENUM_API` or large-file macros between compile/link targets can select different symbols.
  - **Return-code handling**: many decode calls emit negative non-error control codes (`NEW_FORMAT`, `NEED_MORE`, `DONE`); treating all negatives as fatal breaks flows.
  - **Format negotiation complexity**: `mpg123_format*()` controls allowed output table, not immediate forced live switch; misused expectations cause bugs.
  - **Seek semantics drift**: historical `SEEK_END` sign behavior changed (documented); mixed-version assumptions can mis-seek.
  - **Thread-safety caveat**: decoder list query mentions static storage and non-concurrent use.
  - **Metadata pointer lifetime**: tag/string pointers can change on subsequent decode/read calls; callers must copy if persistence is needed.
  - **Custom I/O contract strictness**: callback semantics and close/cleanup behavior must be consistent to avoid leaks or invalid offsets.

- **Study notes**
  - Read API by layers: lifecycle → format table setup → decode loop → control/message handling → metadata/seek extras.
  - Prefer explicit `...64` functions for stable large-offset behavior across toolchains.
  - For robust clients, centralize code-path handling for `MPG123_NEW_FORMAT` and buffer sizing (`mpg123_outblock`, `mpg123_safe_buffer`).
