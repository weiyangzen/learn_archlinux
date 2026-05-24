# Research: sources/desktop/glib/glib/ghostutils.h

Source group: `group-009834-0a64fba0f32f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/ghash.c`
- **Purpose:** Full implementation of `GHashTable` (maps and set-mode), including storage, probing, resizing, iterators, lifecycle, and built-in hash/equality helpers.
- **Core design:** Open addressing with tombstones (`UNUSED=0`, `TOMBSTONE=1`, real hashes `>=2`), triangular probing (`+1,+2,...`), power-of-two table size plus prime modulo (`prime_mod[]`) for initial bucket spread.
- **Important symbols/config:** `GHashTable` fields (`size`, `mask`, `mod`, `nnodes`, `noccupied`, destroy callbacks, atomic refcount); load-factor thresholds in `g_hash_table_maybe_resize()`; debug-only `version` iterator invalidation checks.
- **Memory/perf optimizations:** “set mode” when `keys == values`; optional small-entry arrays (`USE_SMALL_ARRAYS`) for pointer-packed integer keys/values; conversion to “big” arrays if values exceed `guint`.
- **Integration role:** Backbone container used widely across GLib/GObject/GIO; exposes semantics consumed via `ghash.h`.
- **Key behavioral points:** `insert` vs `replace` key ownership semantics; remove/steal variants; reentrant-safe `remove_all` handling when destroy callbacks re-enter table APIs.
- **Risks:** Collision DoS if weak hash on untrusted keys (`g_str_hash` warning); callback reentrancy complexity; iterator invalidation on mutation; not a general concurrent-mutation container (MT-safe refcounting, not lock-free table ops).
- **Study notes:** Trace `g_hash_table_lookup_node()`, `g_hash_table_insert_node()`, `g_hash_table_resize()` first; then ownership paths (`*_destroy_func`) and set↔map transitions in `g_hash_table_ensure_keyval_fits()`.

## `sources/desktop/glib/glib/ghash.h`
- **Purpose:** Public `GHashTable` API surface and ABI-stable iterator struct declaration.
- **Important symbols:** `GHashTable` opaque type, `GHRFunc`, `GHashTableIter`, creation/mutation/lookup/iteration/refcount APIs, hash helpers (`g_str_hash`, `g_direct_hash`, etc.).
- **Configuration/versioning:** `GLIB_AVAILABLE_IN_*` annotations gate API availability; direct include guard enforces inclusion via `<glib.h>`.
- **Integration role:** Contract layer between callers and `ghash.c` internals.
- **Risks:** Macro override of `g_str_equal` can surprise function-pointer usage patterns (header also provides callable symbol).

## `sources/desktop/glib/glib/ghmac.c`
- **Purpose:** HMAC implementation and convenience wrappers over `GChecksum`.
- **Core design:** Stores two checksum states (`digesti`/`digesto`) for HMAC inner/outer pads; handles key shortening (hashing long keys) and block sizes per digest.
- **Important symbols/config:** `GHmac` struct (`ref_count`, `digest_type`); supported digests: MD5/SHA1/SHA256/SHA384/SHA512; atomic ref/unref.
- **Integration role:** Security utility for keyed digests used by higher-level protocols/components.
- **Behavior notes:** `g_hmac_update()` streams data; `g_hmac_get_digest()` finalizes; `g_hmac_get_string()` depends on digest finalization side effect.
- **Risks:** No explicit secure zeroization of key-derived temporary buffers/object memory; caller must do constant-time comparison externally if needed.
- **Study notes:** Follow RFC2104 flow in `g_hmac_new()`, then verify finalize path in `g_hmac_get_digest()`.

## `sources/desktop/glib/glib/ghmac.h`
- **Purpose:** Public `GHmac` API declarations.
- **Important symbols:** Constructor/copy/ref lifecycle, incremental update/finalize APIs, one-shot helpers for data/string/bytes.
- **Integration role:** Thin stable interface over `ghmac.c`.
- **Risks:** Footer comment says `__G_CHECKSUM_H__` while file guard is `__G_HMAC_H__` (comment typo only, but easy to misread during audits).

## `sources/desktop/glib/glib/ghook.c`
- **Purpose:** Intrusive hook/callback list implementation (`GHookList`/`GHook`) with lifecycle, insertion, traversal, invocation, and filtered destruction.
- **Core design:** Doubly-linked list with per-hook refcount and `hook_id`; destruction is two-phase (`ACTIVE` flag clear + unref/unlink/free when refcount reaches 0).
- **Important symbols:** `g_hook_list_init/clear`, `g_hook_insert_before/sorted`, `g_hook_list_invoke[_check]`, `g_hook_list_marshal[_check]`, `g_hook_first_valid/g_hook_next_valid`.
- **Integration role:** Generic callback registry used by older GLib subsystems needing ordered/removable hooks.
- **Behavior notes:** `IN_CALL` flag and `may_recurse` control reentrant invocation handling; default finalizer runs hook `destroy` callback.
- **Risks:** No internal locking in these paths; “MT safe” requires careful external coordination for shared lists; `seq_id` uniqueness is per-list and can theoretically wrap on extreme lifetime.
- **Study notes:** Understand refcount invariants around iteration (`first_valid`/`next_valid`) to avoid use-after-free bugs.

## `sources/desktop/glib/glib/ghook.h`
- **Purpose:** Public hook-list types/macros/prototypes.
- **Important symbols/config:** `GHookFlagMask`, user flag offset (`G_HOOK_FLAG_USER_SHIFT`), validity macros (`G_HOOK_IS_VALID`, `G_HOOK_IS_UNLINKED`), callback typedefs.
- **Integration role:** API contract and struct layout used by embedders defining larger hook records (`hook_size`).
- **Risks:** Macros evaluate pointer arguments directly; misuse with invalid/uninitialized hooks can bypass type safety.

## `sources/desktop/glib/glib/ghostutils.c`
- **Purpose:** Hostname utilities: IDN ASCII/Unicode conversion, ASCII-encoded detection, non-ASCII detection, IPv4/IPv6 string validation.
- **Core algorithms:** Punycode encode/decode (RFC3492-style), nameprep-like normalization/cleanup, label splitting with multiple dot codepoints, manual IP parser.
- **Important symbols/config:** `IDNA_ACE_PREFIX` (`xn--`), punycode constants, `nameprep()`, `g_hostname_to_ascii()`, `g_hostname_to_unicode()`, `g_hostname_is_ip_address()`.
- **Integration role:** Networking-adjacent normalization/validation helper used before DNS or display.
- **Hardening features:** Early hostile-length rejection (`strlen_greater_than` with 4× bound), prohibited-char checks, junk-char stripping.
- **Risks:** Uses older IDNA/nameprep model and explicitly skips bidi constraint enforcement (`FIXME`), so behavior may differ from modern UTS#46/IDNA2008 expectations.
- **Study notes:** Read `nameprep()` pipeline first, then per-label punycode conversion flow in `g_hostname_to_ascii()`/`to_unicode()`.

## `sources/desktop/glib/glib/ghostutils.h`
- **Purpose:** Public hostname utility declarations.
- **Important symbols:** `g_hostname_is_non_ascii`, `g_hostname_is_ascii_encoded`, `g_hostname_is_ip_address`, `g_hostname_to_ascii`, `g_hostname_to_unicode`.
- **Integration role:** Stable API facade for `ghostutils.c`.

## `sources/desktop/glib/glib/gi18n-lib.h`
- **Purpose:** Library-focused i18n macros bound to `GETTEXT_PACKAGE`.
- **Important symbols/config:** Requires `GETTEXT_PACKAGE` at compile time; defines `_`, `Q_`, `N_`, `C_`, `NC_` using `g_dgettext`/`g_dpgettext`.
- **Dependencies:** `<libintl.h>`, GLib string/context helpers.
- **Integration role:** Standard translation macro layer for GLib-based libraries.
- **Risks:** Macro names (`_`) can collide with other frameworks; incorrect `GETTEXT_PACKAGE` silently routes translations to wrong domain.

## `sources/desktop/glib/glib/gi18n.h`
- **Purpose:** Application/global-domain i18n macro header (no package-domain requirement).
- **Important symbols:** `_` maps to `gettext`, `Q_`/`C_` use `g_dpgettext(NULL, ...)`, plus `N_`/`NC_` markers.
- **Integration role:** Simpler i18n include for programs rather than reusable libraries.
- **Risks:** Same macro-collision risk; domain handling differs from `gi18n-lib.h`, so mixing both headers in one translation unit can be error-prone.

## `sources/desktop/glib/glib/giochannel.c`
- **Purpose:** Core `GIOChannel` implementation: ref/lifecycle, buffering, encoding conversion, read/write APIs (new and deprecated), seek/flush/shutdown, and main-loop watch integration.
- **Core design:** Backend-vtable (`GIOFuncs`) delegates OS/channel specifics; common layer manages buffers (`read_buf`, `encoded_read_buf`, `write_buf`), line parsing, and iconv state.
- **Important symbols/config:** `G_IO_NICE_BUF_SIZE`, `MAX_CHAR_SIZE`, `USE_BUF`; status/error translation (`GIOStatus`, `GIOChannelError`); buffering and encoding toggles.
- **Integration role:** Bridges low-level fds/sockets/files to GLib main loop (`g_io_create_watch`, `g_io_add_watch*`) and text/binary IO APIs.
- **Behavior notes:** Strict constraints around encoding changes and mixed read/write on seekable channels; partial multibyte writes tracked in `partial_write_buf`.
- **Risks:** Subtle state machine around buffering/encoding can cause partial-input errors; deprecated and new APIs must not be mixed on buffered channels; watch behavior can alter socket mode on Windows.
- **Study notes:** Start with `g_io_channel_fill_buffer()`, `g_io_channel_read_chars()`, `g_io_channel_write_chars()`, then shutdown/flush semantics.

