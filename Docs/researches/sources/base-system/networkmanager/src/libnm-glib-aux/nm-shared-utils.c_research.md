# Research: sources/base-system/networkmanager/src/libnm-glib-aux/nm-shared-utils.c

Source group: `group-004037-b38465619719`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-glib-aux/nm-shared-utils.c`

### Purpose
Large shared utility implementation for NetworkManager’s GLib-facing core (`libnm-glib-aux`). It centralizes low-level helpers used across modules: string/buffer handling, `GVariant`/`GBytes` conversions, hash/array/list comparisons, path/interface-name validation, fd polling/read loops, UTF-8-safe escaping, async main-context scheduling, and misc process/user/crypto helpers.

### Important symbols and configuration
- Compile-time contracts:
  - `G_STATIC_ASSERT(...)` on struct sizes/alignment (`NMEtherAddr`, `ether_addr`, named-value layouts).
- Shared constants/singletons:
  - `_nm_hexchar_table_lower/upper`, `_NM_PTRARRAY_EMPTY`.
  - `nm_g_variant_singleton_*()` and array-singleton macros for common immutable variants.
- Thread/process helpers:
  - `nm_utils_gettid()`, `_nm_assert_on_main_thread()` (assert-only main-thread check with fork-aware reset).
- Buffer/string append primitives:
  - `nm_strbuf_append_*`, `nm_strbuf_seek_end`, `nm_strquote`.
- Numeric parsing wrappers:
  - `nm_g_ascii_strtoll/strtoull/strtod` retry around odd errno behavior; strict range-checked wrappers `_nm_utils_ascii_str_to_*`.
- `GVariant` utilities:
  - deep comparisons (`nm_g_variant_cmp`), type comparisons, vardict filtering, strdict↔variant converters.
- Tokenization/escaping:
  - `nm_strsplit_set_full` (+ flags for preserve-empty/escaping/strip), quoted split, escaped token encode/decode.
- UTF-8 safety boundary:
  - `nm_utils_buf_utf8safe_escape/unescape` (+ str/strv wrappers), supports binary/NUL and “secret” memory behavior.
- Event-loop and async integration:
  - `nm_g_*_source_new` wrappers, timeout rescheduling, inner/outer `GMainContext` integration source, generic poll framework (`nm_utils_poll`).
- Validation and identity helpers:
  - Interface name validation (`nm_utils_ifname_valid*`), hostname checks, sysctl path builders/checkers.
- Binary/text codec helpers:
  - hex encode/decode, strict base64 decode (`nm_unbase64mem_full`), path normalization/compare helpers (systemd-derived).
- Error/quark and GObject property helpers:
  - `nm_utils_error_*`, robust `nm_g_object_set_property*` without GLib warning-based failure mode.

### Dependencies
- Heavy GLib/GObject/GIO usage (`GVariant`, `GHashTable`, `GSource`, `GTask`, `GCancellable`, `GParamSpec`, atomics).
- POSIX/Linux APIs: `syscall(SYS_gettid)`, `ppoll/read`, `getpwuid_r/getpwnam_r`, `/proc`, `sysconf`, pthread TLS keys.
- Network/system headers: IPv6/ethernet/ifname constants and parsing.
- Internal NM infra:
  - `nm-errno.h`, `nm-time-utils.h`, `nm-str-buf.h`, compare/assert/hash/string macros, secret-memory utilities, `c-list`.

### Integration role
This file is an infrastructure layer used by many higher-level NM components. It standardizes tricky behavior (parsing, escaping, comparators, ownership, async lifecycle), reducing duplication and keeping behavior consistent across daemon/core/settings/plugins.

### Risks and footguns
- Ownership conventions vary by API (borrowed vs allocated vs singleton ref); easy to leak/ref-mismanage.
- `nm_strsplit_set_full()` semantics intentionally differ from `g_strsplit_set()` (`""` often returns `NULL`), can surprise callers.
- Some comparisons are expensive (`nm_g_variant_cmp` fallback pretty-print; unsorted duplicate checks are O(n²)).
- Main-context integration source assumes careful context ownership; misuse across threads can deadlock/assert.
- `nm_utils_poll` cancellation/timeout paths are subtle; probe callbacks must obey async contract exactly.
- Hostname validation is partially conservative and partially incomplete (`FIXME` note in `_nm_utils_check_hostname`).
- Interface-name validation differs by target (`kernel` vs `OVS` vs combined) and rejects `%` for safety beyond kernel rules.
- Parsing wrappers depend on errno discipline; callers must check return+errno correctly.

### Study notes
- Read this file as thematic clusters, not linearly:
  1. buffer/string primitives
  2. variant/hash/list comparators
  3. tokenization/escaping
  4. async/main-loop infrastructure
  5. validation/path/process/user helpers
- Pay attention to helper naming patterns:
  - `*_full` usually exposes full control/ownership knobs,
  - `_nm_*` often internal stricter contract,
  - `*_cp` variants force copy semantics.
- Many functions encode explicit policy choices (NULL-as-empty, never-return-empty-array in some APIs, strict numeric formatting rules); these are integration-critical behavioral contracts.

