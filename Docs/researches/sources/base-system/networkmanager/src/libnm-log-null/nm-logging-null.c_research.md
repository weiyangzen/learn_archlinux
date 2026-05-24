# Research: sources/base-system/networkmanager/src/libnm-log-null/nm-logging-null.c

Source group: `group-004043-68721f592f53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-log-null/README.md`

**Purpose**
- Documents `libnm-log-null` as a no-op logging backend for `libnm-glib-aux`’s forward-declared logging API.

**Important symbols/configuration**
- Explains the contract: users calling the logging API must link a concrete implementation.
- Identifies two implementations: `libnm-log-null` (dummy) and `libnm-log-core` (real logging).

**Dependencies**
- Conceptual dependency on `libnm-glib-aux` logging forward declarations.
- Build/link-time selection of logging backend.

**Integration role**
- Acts as a drop-in implementation satisfying linker symbols while intentionally discarding logs.

**Risks**
- Silent loss of diagnostics if this backend is linked unintentionally.
- Harder runtime debugging/observability in production or tests.

**Study notes**
- Track where backend choice is made in Meson/targets to ensure expected logging behavior per build profile.

---

## `sources/base-system/networkmanager/src/libnm-log-null/meson.build`

**Purpose**
- Defines build target for the null logging library.

**Important symbols/configuration**
- Creates static library: `libnm_log_null = static_library('nm-log-null', ...)`.
- Source: `nm-logging-null.c`.
- Include dirs: `src_inc`, `top_inc`.
- Dependency: `glib_dep`.

**Dependencies**
- GLib (`glib_dep`) and project include roots.
- Consumed by higher-level targets needing logging symbol resolution.

**Integration role**
- Provides linkable artifact (`nm-log-null`) for components using `nm-logging-fwd` API without enabling real logging.

**Risks**
- Static linkage can make backend choice “sticky” per final binary; misconfiguration may silently disable logs.
- No explicit feature flag shown here; backend selection logic likely elsewhere.

**Study notes**
- Follow Meson target graph to see when `nm-log-null` vs `libnm-log-core` is selected.

---

## `sources/base-system/networkmanager/src/libnm-log-null/nm-logging-null.c`

**Purpose**
- Implements no-op versions of logging/timestamp hooks required by forward-declared API.

**Important symbols/configuration**
- `_nm_log_enabled_impl(...)` returns `FALSE` unconditionally.
- `_nm_log_impl(...)` accepts full logging metadata/varargs but does nothing.
- `_nm_utils_monotonic_timestamp_initialized(...)` is an empty stub.

**Dependencies**
- Includes:
  - `libnm-glib-aux/nm-default-glib-i18n-lib.h`
  - `libnm-glib-aux/nm-logging-fwd.h`
- Uses GLib types (`gboolean`, `guint`, `gint64`) and POSIX `timespec` in signatures.

**Integration role**
- Satisfies expected exported/internal symbols so callers compile/link unchanged while all logging paths are effectively disabled.

**Risks**
- Complete suppression of log side effects can hide faults.
- If callers rely on timestamp-init hook side effects, this stub provides none.
- Potential false confidence in code paths guarded by “log enabled” checks since it is always disabled.

**Study notes**
- Compare symbol list and signatures with `libnm-log-core` to confirm ABI/API parity.
- Verify no functional logic depends on logging callbacks beyond diagnostics.

