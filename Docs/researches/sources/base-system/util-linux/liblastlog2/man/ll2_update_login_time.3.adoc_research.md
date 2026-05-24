# Research: sources/base-system/util-linux/liblastlog2/man/ll2_update_login_time.3.adoc

Source group: `group-009256-293494de2eb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/liblastlog2/man/Makemodule.am`
- **Purpose:** Automake manifest for liblastlog2 manpage build/install packaging.
- **Important symbols/config:** `MANPAGES` lists generated/installable `.3` pages; `dist_noinst_DATA` lists source `.adoc` files shipped in tarball but not installed directly.
- **Dependencies:** Automake variables/conventions; generated manpages from AsciiDoc toolchain.
- **Integration role:** Ensures all liblastlog2 API docs are included in the util-linux docs pipeline and release artifacts.
- **Risks:** Manual duplication across two lists can drift (missing generated page or missing source in dist set).

## `sources/base-system/util-linux/liblastlog2/man/lastlog2.3.adoc`
- **Purpose:** Top-level library overview manpage for `liblastlog2`.
- **Important symbols/config:** `LL2_DEFAULT_DATABASE`; default DB path `/var/lib/lastlog/lastlog2.db`; `:firstversion: 2.40`.
- **Dependencies:** SQLite3 backend; data ingestion via PAM module; AsciiDoc includes (`man-common/*`).
- **Integration role:** Entry point documentation tying together all `ll2_*` APIs and migration intent from old `lastlog`.
- **Risks:** “compatible as possible” is non-strict wording; behavior differences vs legacy format may still appear.
- **Study notes:** Confirms main design goal: Y2038-safe storage with size scaling by user count, not max UID.

## `sources/base-system/util-linux/liblastlog2/man/ll2_get_journal_mode.3.adoc`
- **Purpose:** Documents reading current SQLite journal mode.
- **Important symbols/config:** `ll2_get_journal_mode(context, mode, error)`; uppercase mode output; `:firstversion: 2.43`.
- **Dependencies:** SQLite PRAGMA journal mode semantics; context lifecycle via `ll2_new_context`/`ll2_unref_context`.
- **Integration role:** Operational tuning/introspection API complementing `ll2_set_journal_mode`.
- **Risks:** Caller-owned heap strings (`mode`, maybe `error`) require disciplined frees; null `error` possible even on failure.
- **Study notes:** API supports default DB when `context == NULL`, consistent with rest of library.

## `sources/base-system/util-linux/liblastlog2/man/ll2_import_lastlog.3.adoc`
- **Purpose:** Documents import from legacy `/var/log/lastlog`.
- **Important symbols/config:** `ll2_import_lastlog(context, lastlog_file, error)`.
- **Dependencies:** Legacy `lastlog(8)` file format and readable source file path.
- **Integration role:** Migration bridge from old binary file store into SQLite-backed lastlog2.
- **Risks:** Import quality depends on legacy file integrity and parsing assumptions; error channel is optional/nullable.
- **Study notes:** Useful one-shot migration API for distro/system upgrade workflows.

## `sources/base-system/util-linux/liblastlog2/man/ll2_new_context.3.adoc`
- **Purpose:** Documents context allocation/configuration for all API calls.
- **Important symbols/config:** `ll2_new_context(const char *db_path)`; fallback to `LL2_DEFAULT_DATABASE`.
- **Dependencies:** Valid DB path and library internals that bind context to DB.
- **Integration role:** Central initialization primitive required before explicit-context operations.
- **Risks:** Manpage synopsis uses `ll2_context *` without visible `struct` typedef context here; consumers must rely on header for exact type.
- **Study notes:** Context ownership is explicit: must release with `ll2_unref_context`.

## `sources/base-system/util-linux/liblastlog2/man/ll2_read_all.3.adoc`
- **Purpose:** Documents full-table scan with per-entry callback.
- **Important symbols/config:** `ll2_read_all(context, callback, error)` callback signature includes `user`, `ll_time`, `tty`, `rhost`, `pam_service`, `cb_error`.
- **Dependencies:** Callback implementation by caller; DB presence (`ENOENT` behavior documented).
- **Integration role:** Bulk export/reporting interface for tools like `lastlog2` user-facing command behavior.
- **Risks:** Callback early-stop (`!=0`) can produce partial traversal by design; error handling split across return code, `errno`, and callback error text.
- **Study notes:** Treat callback as control-flow boundary; robust callers should define clear stop/error semantics.

## `sources/base-system/util-linux/liblastlog2/man/ll2_read_entry.3.adoc`
- **Purpose:** Documents reading one user entry.
- **Important symbols/config:** `ll2_read_entry(context, user, ll_time, tty, rhost, pam_service, error)`.
- **Dependencies:** User key lookup semantics in DB.
- **Integration role:** Point-query API for per-user “last login” retrieval.
- **Risks:** “Reads the first entry” implies multiple records may exist; ordering/selection criteria are not specified here.
- **Study notes:** Output strings are returned via pointers; ownership/free expectations should be validated in header/source.

## `sources/base-system/util-linux/liblastlog2/man/ll2_remove_entry.3.adoc`
- **Purpose:** Documents deleting all entries for a user.
- **Important symbols/config:** `ll2_remove_entry(context, user, error)`.
- **Dependencies:** DB write permissions and user-name matching.
- **Integration role:** Account lifecycle cleanup primitive (e.g., user removal).
- **Risks:** Bulk deletion semantics are broad (“all entries”); misuse can irreversibly remove audit history.
- **Study notes:** Pair with rename/update operations carefully in account management tooling.

## `sources/base-system/util-linux/liblastlog2/man/ll2_rename_user.3.adoc`
- **Purpose:** Documents renaming user ownership for records.
- **Important symbols/config:** `ll2_rename_user(context, user, newname, error)`.
- **Dependencies:** DB update/delete behavior.
- **Integration role:** Username migration support.
- **Risks:** Explicitly states one entry renamed and all other old-name entries deleted; this is potentially surprising and high-impact.
- **Study notes:** Consumers must not assume full historical records are preserved across rename.

## `sources/base-system/util-linux/liblastlog2/man/ll2_set_journal_mode.3.adoc`
- **Purpose:** Documents setting SQLite journal mode.
- **Important symbols/config:** `ll2_set_journal_mode(context, mode, error)`; modes (`WAL`, `DELETE`, `TRUNCATE`, `PERSIST`, `MEMORY`, `OFF`); persistent setting; `:firstversion: 2.43`.
- **Dependencies:** SQLite PRAGMA support and DB write access.
- **Integration role:** Performance/concurrency tuning knob for high-login environments.
- **Risks:** Unsafe mode choices (`OFF`) can reduce durability; environment-specific tuning required.
- **Study notes:** WAL recommendation aligns with concurrent reader/writer login workloads.

## `sources/base-system/util-linux/liblastlog2/man/ll2_unref_context.3.adoc`
- **Purpose:** Documents context deallocation.
- **Important symbols/config:** `ll2_unref_context(context)`.
- **Dependencies:** Prior allocation by `ll2_new_context`.
- **Integration role:** Completes lifecycle/ownership contract for library contexts.
- **Risks:** Synopsis appears inconsistent (`context * ll2_unref_context(ll2_context *context);`) and may be a doc typo; verify true signature in `lastlog2.h`.
- **Study notes:** Important doc/API consistency checkpoint for maintainers and bindings authors.

## `sources/base-system/util-linux/liblastlog2/man/ll2_update_login_time.3.adoc`
- **Purpose:** Documents adding a new record with updated timestamp for an existing user context.
- **Important symbols/config:** `ll2_update_login_time(context, user, ll_time, error)`.
- **Dependencies:** Existing entry presence for non-time fields (tty/rhost/service are reused from existing entry).
- **Integration role:** Convenience API for timestamp refresh without resupplying all metadata fields.
- **Risks:** Behavior is append-style (“writes a new entry”), not in-place mutation; can increase duplicate/history records.
- **Study notes:** Semantics differ from name “update”; callers should model this as insert-with-derived-fields.

## `sources/base-system/util-linux/liblastlog2/man/ll2_write_entry.3.adoc`
- **Purpose:** Documents creating new login records.
- **Important symbols/config:** `ll2_write_entry(context, user, ll_time, tty, rhost, pam_service, error)`; optional `pam_service`.
- **Dependencies:** DB write path and supplied login metadata.
- **Integration role:** Core ingestion API likely used by PAM/logging integration paths.
- **Risks:** `pam_service` optionality can reduce attribution quality if omitted; caller manages error-string memory.
- **Study notes:** This is the baseline write primitive; many other APIs are read/delete/update variants around it.

## `sources/base-system/util-linux/liblastlog2/man/meson.build`
- **Purpose:** Meson-side list of liblastlog2 manpage AsciiDoc inputs.
- **Important symbols/config:** `lib_lastlog2_manadocs = files(...)` with 12 `.3.adoc` files.
- **Dependencies:** Meson documentation generation pipeline.
- **Integration role:** Mirrors Automake manifest for Meson builds; ensures docs are packaged/generated in Meson environments.
- **Risks:** Dual build-system lists (`Makemodule.am` and `meson.build`) can diverge; note variable name typo-like form `manadocs` (harmless if consistently referenced, but readability risk).
- **Study notes:** Good target for automated consistency checks between build systems.

