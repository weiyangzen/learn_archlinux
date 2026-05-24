# Research: sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-id128/id128-util.h

Source group: `group-004057-56fc78f51fdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-id128/id128-util.c`

- **Purpose**: Local utility layer around `sd_id128_t` parsing/reading for system IDs. In this NetworkManager-imported variant, only a small subset is active; many upstream helpers are compiled out with `#if 0 /* NM_IGNORED */`.
- **Important symbols/configuration**:
  - `id128_from_string_nonzero(const char *s, sd_id128_t *ret)`: parse + reject all-zero ID (`-ENXIO`).
  - `id128_read_fd(int fd, Id128Flag f, sd_id128_t *ret)`: strict file parser for ID text.
  - `id128_read_at(int dir_fd, const char *path, Id128Flag f, sd_id128_t *ret)`: open+read wrapper.
  - `Id128Flag` behavior used here: `ID128_FORMAT_PLAIN`, `ID128_FORMAT_UUID`, `ID128_REFUSE_NULL`.
  - `id128_read_fd()` maps sentinel content and format errors to specific errno:
    - empty -> `-ENOMEDIUM`
    - `"uninitialized"` -> `-ENOPKG`
    - invalid text/length/format -> `-EUCLEAN`
- **Dependencies**:
  - Core parser: `sd_id128_from_string()` from `sd-id128.c`.
  - I/O/open helpers: `loop_read`, `xopenat`.
  - Macros/utilities: `FLAGS_SET`, `STRLEN`, `strneq`, `_fallthrough_`.
- **Integration role**:
  - Provides the low-level file parsing backend used by higher-level getters (`sd_id128_get_machine`, `id128_get_boot` in other file).
  - Centralizes accepted on-disk encodings (32-hex and UUID with optional newline).
- **Risks / edge cases**:
  - Accepts optional trailing newline only; extra bytes fail (`-EUCLEAN`), which is strict and good for integrity but can reject loosely formatted files.
  - Error-code semantics are nuanced; callers must preserve/interpret them correctly.
  - Large portions of upstream functionality are disabled in this fork; header/API surface can look broader than implementation.
- **Study notes**:
  - Read this file together with `Id128Flag` enum in header to understand format gating.
  - `id128_read_fd()` is the key behavior contract for machine/boot ID loading paths.

---

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-id128/id128-util.h`

- **Purpose**: Public/internal interface for ID128 utility operations and error/flag conventions.
- **Important symbols/configuration**:
  - `Id128Flag` enum:
    - `ID128_FORMAT_PLAIN` (32 hex)
    - `ID128_FORMAT_UUID` (RFC UUID string with dashes)
    - `ID128_FORMAT_ANY`
    - `ID128_SYNC_ON_WRITE`
    - `ID128_REFUSE_NULL`
  - Read/write declarations: `id128_read_fd/at`, `id128_write_fd/at`, convenience inline wrappers.
  - Higher-level declarations: machine/product/boot getters, hashing helpers, UUID shaping (`id128_make_v4_uuid`), digest helper.
  - Error helper macro: `ERRNO_IS_NEG_MACHINE_ID_UNSET(r)` for `-ENOENT/-ENOMEDIUM/-ENOPKG`.
- **Dependencies**:
  - Type/contracts from `sd-id128.h`.
  - Shared utility headers: `errno-util.h`, `hash-funcs.h`, `macro.h`.
- **Integration role**:
  - Defines a common API used by `sd-id128.c` and other libsystemd-core consumers.
  - Encodes policy knobs (format/null/sync) without hardcoding caller behavior.
- **Risks / edge cases**:
  - Declares functions that may be compiled out in this NM-adapted tree (`NM_IGNORED` blocks), so declaration/implementation parity must be checked during linkage/integration.
- **Study notes**:
  - Treat this header as the semantic map; then verify which APIs are actually enabled in `.c` files for this fork.

---

### `sources/base-system/networkmanager/src/libnm-systemd-core/src/libsystemd/sd-id128/sd-id128.c`

- **Purpose**: Core `sd-id128` implementation: string parsing/equality and retrieval of machine/boot IDs with lightweight caching.
- **Important symbols/configuration**:
  - `sd_id128_from_string(const char *s, sd_id128_t *ret)`: accepts plain hex or UUID-with-dashes; validates exact length and terminator.
  - `sd_id128_string_equal(const char *s, sd_id128_t id)`: parse + compare helper.
  - `sd_id128_get_machine(sd_id128_t *ret)`: reads `/etc/machine-id` via `id128_read(... PLAIN|REFUSE_NULL ...)`, cached in `static thread_local`.
  - `id128_get_boot(sd_id128_t *ret)`: reads `/proc/sys/kernel/random/boot_id` via `id128_read(... UUID|REFUSE_NULL ...)`; maps missing `/proc` to `-ENOSYS`.
  - `sd_id128_get_boot(sd_id128_t *ret)`: thread-local cached wrapper around `id128_get_boot`.
  - Most advanced upstream APIs (randomize, app-specific IDs, invocation ID, etc.) are disabled via `NM_IGNORED`.
- **Dependencies**:
  - Utility read path from `id128-util.c`.
  - Hex decode helper `unhexchar`.
  - `proc_mounted()` for procfs availability check.
- **Integration role**:
  - Exposes the active public behavior used by consumers needing stable machine/boot identity.
  - Relies on utility-layer parsing rules and errno mapping from `id128_read_fd`.
- **Risks / edge cases**:
  - `thread_local` caches avoid repeated I/O but do not react to runtime file changes (expected tradeoff).
  - `sd_id128_string_equal()` returns negative errno on parse failure (not just boolean), so callers must not treat it as pure bool.
  - GUID parsing logic is permissive only at standard dash positions; malformed mixed formats fail hard (`-EINVAL`).
- **Study notes**:
  - For behavior tracing, follow call chain:
    - `sd_id128_get_machine` -> `id128_read` -> `id128_read_at` -> `id128_read_fd` -> `sd_id128_from_string`.
  - Distinguish public `_public_` APIs from internal helpers when mapping ABI surface.

