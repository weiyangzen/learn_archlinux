# Research: sources/desktop/flatpak/common/flatpak-zstd-decompressor-private.h

Source group: `group-009663-4fb884a8d498`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/flatpak/common/flatpak-uri.c`
- **Purpose:** Compatibility/backport URI layer (mainly for GLib `< 2.66`) plus shared URI/HTTP helper routines used by Flatpak code.
- **Important symbols/config:** `GUri` struct backfill, parse/join APIs (`flatpak_g_uri_parse[_relative]`, `flatpak_g_uri_to_string_partial`), RFC3986 path normalization (`remove_dot_segments`), scheme/port normalization (`G_URI_FLAGS_SCHEME_NORMALIZE`, `default_scheme_port()`, `normalize_port()`), HTTP helpers (`flatpak_uri_encode_query_arg`, `flatpak_parse_http_header_param_list`, `flatpak_format_http_date`, `flatpak_parse_http_time`).
- **Dependencies:** GLib/GIO (`GString`, `GDateTime`, `GHashTable`, hostname helpers, URI flags), i18n (`_()`), RFC-style parsing logic implemented locally.
- **Integration role:** Core plumbing for URI parsing/normalization and HTTP header/date handling; consumed by HTTP/cache code and likely other modules needing stable URI behavior across GLib versions.
- **Risks:** Complex parser behavior under relaxed flags (`G_URI_FLAGS_PARSE_RELAXED`) can accept malformed inputs; percent-decoding and normalization paths are subtle and easy to regress; security-sensitive for host/userinfo interpretation.
- **Study notes:** Track behavior differences between encoded/non-encoded flags and relaxed mode; confirm how callers expect default-port normalization and IPv6 zone-id parsing.

### FILE: `sources/desktop/flatpak/common/flatpak-usb-private.h`
- **Purpose:** Internal data model/API for parsing and rendering Flatpak USB query rules.
- **Important symbols/config:** `FlatpakUsbRule`, `FlatpakUsbQuery`, enums `UsbRuleType` and `UsbDeviceClassType`, parser/print/free/copy function declarations.
- **Dependencies:** GLib container types (`GPtrArray`, `GHashTable`, `GError`, `GString`), fixed-width integers (`uint16_t`).
- **Integration role:** Contract between USB parsing implementation and consumers that need structured USB allow/deny query sets.
- **Risks:** Header is private/internal, so ABI assumptions are local; union layout correctness depends on consistent `rule_type`.
- **Study notes:** Useful to read with `flatpak-usb.c` to understand exact accepted grammar and normalization.

### FILE: `sources/desktop/flatpak/common/flatpak-usb.c`
- **Purpose:** Implements parsing, validation, canonical printing, copy/free for USB query expressions and query-list files.
- **Important symbols/config:** Rule parsers (`all`, `cls`, `dev`, `vnd`), `flatpak_usb_parse_usb_rule()`, `flatpak_usb_parse_usb()`, `flatpak_usb_parse_usb_list()`, uniqueness constraints (one rule per type, `all` exclusive, `dev` requires `vnd`).
- **Dependencies:** GLib/GIO streams and collections; i18n error messages.
- **Integration role:** Converts textual USB policy/query syntax into canonical in-memory forms and hash-table mappings (`enumerable` vs `hidden`).
- **Risks:** In `parse_vnd_usb_rule()`, parsed value is written to `dest->d.product.id` instead of `dest->d.vendor.id` (union aliasing means storage overlaps, but this is semantically inconsistent and maintenance-risky). Silent skip behavior in list parsing may hide malformed lines (parsing called with `NULL` error in list loop).
- **Study notes:** Canonical text form from `flatpak_usb_query_print()` appears to be the dedupe key for hash tables.

### FILE: `sources/desktop/flatpak/common/flatpak-utils-base-private.h`
- **Purpose:** Small internal utility API for timezone/path canonicalization and symlink resolution.
- **Important symbols/config:** `flatpak_get_tzdir()`, `flatpak_get_timezone()`, `flatpak_readlink()`, `flatpak_resolve_link()`, `flatpak_realpath()`, `flatpak_canonicalize_filename()`.
- **Dependencies:** GLib/GIO, plus compatibility macro for `G_DBUS_METHOD_INVOCATION_*`.
- **Integration role:** Lightweight base layer reused by broader utility code.
- **Risks:** Behavior depends on host files like `/etc/localtime`, `/etc/timezone`, and environment (`TZDIR`).
- **Study notes:** Distinguish this file’s no-I/O canonicalization helper from true filesystem-resolving logic.

### FILE: `sources/desktop/flatpak/common/flatpak-utils-base.c`
- **Purpose:** Implements base helpers for timezone discovery and path/symlink handling.
- **Important symbols/config:** `flatpak_get_timezone()` resolution strategy: `/etc/localtime` symlink under TZDIR → `/etc/timezone` text → `"UTC"` fallback.
- **Dependencies:** GLib/GIO, `libglnx` (`glnx_readlinkat_malloc`, `glnx_fstatat`), POSIX stat/symlink semantics.
- **Integration role:** Shared low-level primitives used by higher-level utilities and runtime setup paths.
- **Risks:** `flatpak_realpath()` resolves only one symlink step then canonicalizes syntactically; not equivalent to full recursive `realpath()` semantics in all edge cases.
- **Study notes:** Good place to verify timezone behavior inside containerized/sandboxed environments.

### FILE: `sources/desktop/flatpak/common/flatpak-utils-http-private.h`
- **Purpose:** Internal HTTP API surface for session management, URI load/download/cache operations, and cert discovery.
- **Important symbols/config:** `FlatpakHttpSession`, `FlatpakCertificates`, `FlatpakHTTPFlags` (`ACCEPT_OCI`, `STORE_COMPRESSED`, `NOCHECK_STATUS`, `HEAD`), progress callback typedef, `FLATPAK_HTTP_ERROR` domain and enum.
- **Dependencies:** GLib/GIO types and Flatpak-specific error/status conventions.
- **Integration role:** Central contract for network fetch and cache logic used by repository/OCI/remote operations.
- **Risks:** API exposes many optional outputs and flags; misuse could skip status checks or auth handling.
- **Study notes:** Read together with implementation to understand retry/caching semantics and cert directory rules.

### FILE: `sources/desktop/flatpak/common/flatpak-utils-http.c`
- **Purpose:** Full HTTP implementation using libcurl, including retries, auth headers, cert directory scanning, and cache metadata persistence (xattr or sidecar file).
- **Important symbols/config:** `FlatpakHttpSession`, `LoadUriData`, `CacheHttpData`, `flatpak_load_uri_full()`, `flatpak_download_http_uri()`, `flatpak_cache_http_uri()`, retry policy (`DEFAULT_N_NETWORK_RETRIES`), timeout constants, cache xattr keys (`user.flatpak.http`, `.flatpak.http`).
- **Dependencies:** libcurl, GLib/GIO streams/time/hash/uri, `flatpak-uri` helpers (HTTP date/header parsing), `libglnx` fd/tmpfile helpers, xattr syscalls.
- **Integration role:** Backbone for downloading summaries, OCI manifests/blobs, and cached remote metadata in Flatpak workflows.
- **Risks:** Shared `CURL *` with mutex serializes per-session operations; partial-write retry limitations (cannot resume for stream outputs); cache consistency is careful but complex; cert selection uses first matching files (not full negotiation set like libpod).
- **Study notes:** Pay attention to `FLATPAK_HTTP_FLAGS_STORE_COMPRESSED` behavior and `304 Not Modified` path, plus fallback when filesystem lacks xattrs.

### FILE: `sources/desktop/flatpak/common/flatpak-utils-private.h`
- **Purpose:** Large internal utility header aggregating constants, inline helpers, and declarations for filesystem, parsing, refs, env, tempdirs, locking, escaping, and misc platform helpers.
- **Important symbols/config:** Flatpak cache/summary format constants, `AUTOLOCK`, main-context RAII helpers, file/path and copy/remove APIs, compression helpers, filter/glob APIs, env parsing/sorting, fd parsing/acceptance, debug toggles.
- **Dependencies:** GLib/GIO, `libglnx`, Flatpak error/glib backport headers.
- **Integration role:** Cross-cutting private API used broadly across common library and daemon/CLI internals.
- **Risks:** Very wide surface area; behavior coupling across modules can hide regressions when changing “small” helpers.
- **Study notes:** Treat as map of internal services; implementation details mostly in `flatpak-utils.c` and related files.

### FILE: `sources/desktop/flatpak/common/flatpak-utils.c`
- **Purpose:** Core implementation of general-purpose Flatpak internal utilities (errors, compression, file ops, arch detection, filter parsing, permissions, env handling, URI compare, escaping, fd validation, etc.).
- **Important symbols/config:** `flatpak_error_quark()`, `flatpak_fail_error()`, zlib helpers, `flatpak_cp_a()`, `flatpak_canonicalize_permissions()`, `flatpak_allocate_tmpdir()`, `flatpak_check_required_version()`, `flatpak_uri_equal()`, `flatpak_escape_string()`, `flatpak_accept_fd_argument()`.
- **Dependencies:** GLib/GIO, POSIX syscalls, `libglnx`, build macros (`PACKAGE_*`), runtime OS files (`/proc/modules`, `/etc/os-release`, `/sys/module/*`), dbus error registration.
- **Integration role:** Foundational shared logic used by many subsystems (repo operations, sandbox setup, metadata parsing, CLI/daemon robustness).
- **Risks:** Security-sensitive paths (fd/path validation, symlink switching/removal); recursive filesystem operations can be failure-prone; environment-derived behavior can vary across hosts. Minor consistency risk: comment says “Sort ... by decreasing length” but comparator sorts increasing length.
- **Study notes:** High-value file for architecture understanding; many “policy” decisions (what is valid, allowed, canonical) live here.

### FILE: `sources/desktop/flatpak/common/flatpak-version-macros.h.in`
- **Purpose:** Template for generated public version macros.
- **Important symbols/config:** `FLATPAK_MAJOR_VERSION`, `FLATPAK_MINOR_VERSION`, `FLATPAK_MICRO_VERSION`, `FLATPAK_CHECK_VERSION()`, `FLATPAK_EXTERN`.
- **Dependencies:** Meson `configure_file()` substitution.
- **Integration role:** Installed public header enabling compile-time feature/version gating for API consumers.
- **Risks:** Mostly low; correctness depends on build-system substitution values.
- **Study notes:** Inclusion guard enforces inclusion via `<flatpak.h>` unless `FLATPAK_COMPILATION` is defined.

### FILE: `sources/desktop/flatpak/common/flatpak-xml-utils-private.h`
- **Purpose:** Internal tree-model and API for lightweight XML parsing/manipulation, especially AppStream transformations.
- **Important symbols/config:** `FlatpakXml` node struct (element/text, attrs, parent/child/sibling links), parse/find/unlink/free APIs, appstream-specific helpers.
- **Dependencies:** GLib/GIO and `libglnx` (via includes).
- **Integration role:** Utility layer for manipulating AppStream metadata without pulling a heavier XML DOM dependency.
- **Risks:** Manual tree memory management and sibling linkage correctness are critical.
- **Study notes:** Data model is simple but mutable; operations assume well-formed parent/child invariants.

### FILE: `sources/desktop/flatpak/common/flatpak-xml-utils.c`
- **Purpose:** Implements XML tree parsing/serialization/filtering and AppStream migration/enrichment logic.
- **Important symbols/config:** GMarkup callbacks, `flatpak_xml_parse()`, `flatpak_xml_to_string()`, `flatpak_appstream_xml_new()`, `flatpak_appstream_xml_migrate()`, `flatpak_appstream_xml_filter()`, `validate_component()` (injects `<bundle>` and tags metadata).
- **Dependencies:** GLib markup + zlib streams, Flatpak metadata constants from run/utils headers.
- **Integration role:** Transforms upstream AppStream content into Flatpak-specific format, filters by allow/deny refs, and emits compressed/uncompressed payloads.
- **Risks:** Validation is heuristic (ID prefix handling, `.desktop` stripping); malformed input structures can cause drops; manual formatting/text node insertion is brittle.
- **Study notes:** Useful to trace metadata keys (`X-Flatpak-Tags`, runtime/sdk attrs) and understand how ref-binding is encoded in AppStream.

### FILE: `sources/desktop/flatpak/common/flatpak-zstd-compressor-private.h`
- **Purpose:** Internal type declaration for a GObject/GConverter zstd compressor.
- **Important symbols/config:** `FlatpakZstdCompressor` final type and constructor `flatpak_zstd_compressor_new(int level)`.
- **Dependencies:** GIO `GConverter` infrastructure.
- **Integration role:** Pluggable compression component for stream pipelines where zstd is desired.
- **Risks:** Runtime availability depends on build-time `HAVE_ZSTD`.
- **Study notes:** API mirrors GLib compressor patterns, easing integration with converter streams.

### FILE: `sources/desktop/flatpak/common/flatpak-zstd-compressor.c`
- **Purpose:** Implements zstd compression as a `GConverter`.
- **Important symbols/config:** `flatpak_zstd_compressor_convert()`, `reset()`, `finalize()`, end directives (`ZSTD_e_continue/_flush/_end`), default level handling.
- **Dependencies:** GLib object/converter interfaces, libzstd when enabled.
- **Integration role:** Enables streaming zstd output through GLib converter streams.
- **Risks:** If built without zstd, converter always errors at runtime; uses `g_error()` on allocation failure (fatal).
- **Study notes:** Good reference for GConverter state-machine behavior with zstd framing completion (`res == 0` at end).

### FILE: `sources/desktop/flatpak/common/flatpak-zstd-decompressor-private.h`
- **Purpose:** Internal type declaration for GObject/GConverter zstd decompressor.
- **Important symbols/config:** `FlatpakZstdDecompressor` final type and constructor.
- **Dependencies:** GIO converter APIs.
- **Integration role:** Counterpart to compressor for zstd decode pipelines.
- **Risks:** Same build-time dependency gate as compressor.
- **Study notes:** Minimal header; behavior details live in `.c`.

### FILE: `sources/desktop/flatpak/common/flatpak-zstd-decompressor.c`
- **Purpose:** Implements zstd decompression as a `GConverter`.
- **Important symbols/config:** `flatpak_zstd_decompressor_convert()`, `reset()`, stream initialization/finalization.
- **Dependencies:** GLib converter APIs, libzstd (`ZSTD_DStream`) when present.
- **Integration role:** Used where compressed zstd payloads need transparent stream decompression.
- **Risks:** Returns `PARTIAL_INPUT` vs `INVALID_DATA` based on input-end flag; callers must handle this correctly to avoid false failures.
- **Study notes:** Explicitly detects “no progress” and maps to GLib errors; this is important for robust incremental reads.

### FILE: `sources/desktop/flatpak/common/flatpak.c`
- **Purpose:** Thin compilation unit that includes generated config and version macros; contributes to final `libflatpak` build.
- **Important symbols/config:** Includes `flatpak-version-macros.h`.
- **Dependencies:** Build-generated headers.
- **Integration role:** Anchor source for the public library target in Meson (`library('flatpak', 'flatpak.c', ...)` with `link_whole` internals).
- **Risks:** Minimal by itself.
- **Study notes:** Most functionality comes from linked static libraries, not this file.

### FILE: `sources/desktop/flatpak/common/flatpak.h`
- **Purpose:** Public umbrella header for libflatpak consumers.
- **Important symbols/config:** Defines `__FLATPAK_H_INSIDE__`, includes all public API headers (`flatpak-installation.h`, refs, remote, transaction, instance, errors, enums, version macros), then undefines guard macro.
- **Dependencies:** GIO and installed Flatpak public headers.
- **Integration role:** Single include entrypoint for external applications.
- **Risks:** Public API composition changes here impact downstream source compatibility.
- **Study notes:** Version-gated inclusion guard in generated version header relies on this wrapper.

### FILE: `sources/desktop/flatpak/common/meson.build`
- **Purpose:** Build graph for common/libflatpak components, generated headers, static libs, final shared lib, tests, and GIR.
- **Important symbols/config:** `public_headers`, generated `flatpak-version-macros.h`, `gnome.mkenums`, gdbus codegen targets, variant schema compiler custom target, `libflatpak_common_base` + `libflatpak_common` static libraries, shared `libflatpak` with `link_whole`, optional Wayland security-context and malcontent sources.
- **Dependencies:** GLib/GIO ecosystem, many external deps (`libcurl`, `libostree`, `libzstd`, `libarchive`, `libseccomp`, etc.), code generators (`gdbus_codegen`, variant-schema-compiler, wayland-scanner).
- **Integration role:** Defines how all analyzed source files are compiled/linked and what headers/symbol metadata are installed/exported.
- **Risks:** Conditional build paths (`build_wayland_security_context`, optional deps) can cause feature drift between build environments; generated-file pipeline is central and failure-prone if toolchain mismatches.
- **Study notes:** This file is the authoritative map of module boundaries and linkage strategy (especially `link_whole` composition into `libflatpak`).

