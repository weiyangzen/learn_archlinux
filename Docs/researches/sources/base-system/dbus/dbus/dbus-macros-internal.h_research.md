# Research: sources/base-system/dbus/dbus/dbus-macros-internal.h

Source group: `group-001421-20628eaee0a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dbus/dbus/dbus-credentials.c`
- **Purpose:** Implements internal `DBusCredentials` lifecycle and mutation APIs for identity/auth attributes (UID, GIDs, PID/pidfd, SID, LSM label, Solaris ADT data).
- **Important symbols/config:** `struct DBusCredentials`; `DBusCredentialType`; `_dbus_credentials_add_*`, `_dbus_credentials_get_*`, `_dbus_credentials_are_superset`, `_dbus_credentials_same_user`; `DBUS_UNIX` gates pidfd handling.
- **Dependencies:** `dbus-internals.h` (`_dbus_strdup`, `_dbus_memdup`, asserts), Unix sysdeps (`_dbus_resolve_pid_fd`, `_dbus_dup`, `close`), libc `memcmp/strcmp/qsort`.
- **Integration role:** Shared identity container used by auth, transport, and keyring paths to compare/merge peer credentials and log/debug them.
- **Risks:** Superset comparison for ADT data uses `credentials->adt_audit_data_size` and assumes compatible sizes; pidfd fallback semantics may hide stale stored PID; ownership transfer APIs (`take_*`) require strict caller discipline.
- **Study notes:** GID arrays are sorted on ingest so equality is `memcmp`; `_dbus_credentials_include(DBUS_CREDENTIAL_UNIX_PROCESS_ID)` is true for either PID or pidfd.

### `sources/base-system/dbus/dbus/dbus-credentials.h`
- **Purpose:** Internal declaration surface for `DBusCredentials`.
- **Important symbols/config:** `DBusCredentialType` enum; `DBUS_PRIVATE_EXPORT` on most APIs; inline `_dbus_clear_credentials`.
- **Dependencies:** Public-ish internal headers (`dbus-errors.h`, `dbus-string.h`, `dbus-sysdeps.h`).
- **Integration role:** Contract consumed across internals (auth, transport, keyring) for credential transport/comparison.
- **Risks:** Some functions not marked `DBUS_PRIVATE_EXPORT` (intentional internal-only visibility assumptions); enum ordering matters for switch logic elsewhere.
- **Study notes:** Header exposes both ownership-copying and ownership-taking APIs, which is key for leak/dup correctness.

### `sources/base-system/dbus/dbus/dbus-dataslot.c`
- **Purpose:** Implements slot-ID allocator plus per-object slot storage for `dbus_*_set_data/get_data` style extension data.
- **Important symbols/config:** `DBusDataSlotAllocator`, `DBusDataSlotList`; `_dbus_data_slot_allocator_alloc/free`; `_dbus_data_slot_list_set/get/clear/free`; embedded tests under `DBUS_ENABLE_EMBEDDED_TESTS`.
- **Dependencies:** Global lock API (`_dbus_lock/_dbus_unlock`), realloc/free, assertions.
- **Integration role:** Generic attachment mechanism used by connections/servers/messages without changing core structs.
- **Risks:** Correctness depends on using the same allocator with a slot list; old data finalizer is returned to caller (caller must invoke it); lock failures are treated as fatal assertions.
- **Study notes:** Allocator recycles freed slot IDs; list expansion is sparse-friendly (grows to `slot+1`).

### `sources/base-system/dbus/dbus/dbus-dataslot.h`
- **Purpose:** Defines slot allocator/list structs and API prototypes.
- **Important symbols/config:** `_DBUS_DATA_SLOT_ALLOCATOR_INIT`; `DBusAllocatedSlot` refcounted slot metadata.
- **Dependencies:** `dbus-internals.h` for core types/macros.
- **Integration role:** Shared internal ABI for all modules that expose per-object user data slots.
- **Risks:** Public struct fields enable misuse if callers bypass API invariants.
- **Study notes:** `set()` deliberately returns previous data + free func to support atomic replace patterns.

### `sources/base-system/dbus/dbus/dbus-errors.c`
- **Purpose:** Implements `DBusError` initialization, setting, moving, querying, and cleanup.
- **Important symbols/config:** Private `DBusRealError` with `const_message` bit; `message_from_error`; `dbus_set_error`, `dbus_set_error_const`, `_dbus_set_error_valist`.
- **Dependencies:** `dbus-string` formatting and steal APIs, protocol error-name constants, varargs.
- **Integration role:** Core error contract across libdbus APIs; enforces “error must be clear on entry.”
- **Risks:** `dbus_set_error_const` requires static lifetime strings; misuse can create dangling pointers; default messages are intentionally generic.
- **Study notes:** Size/layout is guarded with `_DBUS_STATIC_ASSERT` to keep public `DBusError` ABI stable.

### `sources/base-system/dbus/dbus/dbus-errors.h`
- **Purpose:** Public header defining `DBusError` type and error API.
- **Important symbols/config:** Include guard requiring `<dbus/dbus.h>` or `DBUS_COMPILATION`; `DBUS_ERROR_INIT`; exported functions.
- **Dependencies:** `dbus-macros.h`, `dbus-types.h`, `dbus-protocol.h`.
- **Integration role:** User-facing error handling surface used by all higher APIs.
- **Risks:** Bitfield placeholders preserve ABI but are opaque; direct field mutation by callers can violate invariants.
- **Study notes:** `DBUS_ERROR_INIT` is preferred for stack allocation safety and brevity.

### `sources/base-system/dbus/dbus/dbus-file-unix.c`
- **Purpose:** Unix implementation of internal file utilities (read whole file, atomic write, chmod/create/delete helpers).
- **Important symbols/config:** `_dbus_file_get_contents`, `_dbus_string_save_to_file`; procfs special-case via `HAVE_FSTATFS` + `PROC_SUPER_MAGIC`; size cap `_DBUS_ONE_MEGABYTE`.
- **Dependencies:** POSIX `open/read/write/fsync/rename/chmod/unlink/fstat`, DBus string/error/sysdeps wrappers.
- **Integration role:** Used by UUID/keyring/config file persistence and other internal file IO.
- **Risks:** Regular-file assumption rejects non-regular files except procfs path; temp-file naming uses random suffix but same directory constraints apply; partial read/write rollback logic must stay consistent.
- **Study notes:** Atomic replace is temp file + `fsync` + `rename`; `world_readable` forcibly applies `0644` even under restrictive umask.

### `sources/base-system/dbus/dbus/dbus-file-win.c`
- **Purpose:** Windows implementation of the same internal file utilities.
- **Important symbols/config:** `_dbus_file_read` wrapper over `ReadFile`; `CreateFileA`, `MoveFileExA(MOVEFILE_REPLACE_EXISTING)` for atomic-ish replacement.
- **Dependencies:** Win32 file APIs, DBus win-error translation helpers, DBus string/error core.
- **Integration role:** Platform parity for UUID/keyring/config persistence.
- **Risks:** “world_readable” is documented non-atomic; file size capped to 1MB and requires stable `GetFileSize`; ANSI APIs (`*A`) imply codepage/path limitations.
- **Study notes:** Failure paths clean temp files and assert error-set invariants similarly to Unix version.

### `sources/base-system/dbus/dbus/dbus-file.c`
- **Purpose:** Placeholder translation unit including `dbus-file.h`.
- **Important symbols/config:** No function bodies here; platform-specific implementations live in `dbus-file-unix.c` / `dbus-file-win.c`.
- **Dependencies:** Build-system selection by platform.
- **Integration role:** Keeps module identity consistent in build graphs.
- **Risks:** None in file itself; risk is mistaken expectation of shared logic here.
- **Study notes:** Header comment is stale/mismatched (`dbus-sysdeps-unix.c` text).

### `sources/base-system/dbus/dbus/dbus-file.h`
- **Purpose:** Internal file utility API declarations.
- **Important symbols/config:** `_dbus_file_get_contents`, `_dbus_string_save_to_file`, `_dbus_create_file_exclusively`, `_dbus_delete_file`; mixed export visibility.
- **Dependencies:** `DBusString`, `DBusError`.
- **Integration role:** Cross-platform abstraction boundary for file operations used by internal subsystems.
- **Risks:** `_dbus_file_exists` declared here but implemented elsewhere; callers must honor `DBusError` clear/set convention.
- **Study notes:** API is intentionally small and string-type based to avoid raw C-string misuse in internals.

### `sources/base-system/dbus/dbus/dbus-hash.c`
- **Purpose:** Internal generic hash table (string/int/uintptr keys) derived from Tcl hash with DBus memory semantics.
- **Important symbols/config:** `DBusHashTable`, `DBusHashEntry`, `DBusHashIter`; `REBUILD_MULTIPLIER`; `RANDOM_INDEX`; preallocation API (`DBusPreallocatedHash`).
- **Dependencies:** `dbus-mempool` for entry allocation, string helpers, asserts.
- **Integration role:** Foundational container used across internals for maps keyed by names, FDs/sockets, IDs, etc.
- **Risks:** Not thread-safe by itself; iterator forbids insertion during iteration (assert-based); resize failures degrade performance but keep correctness.
- **Study notes:** Uses static bucket array for tiny tables; grows/shrinks by factor 4; removal during iteration is explicitly safe.

### `sources/base-system/dbus/dbus/dbus-hash.h`
- **Purpose:** Internal hash table API and lightweight inline platform adapters.
- **Important symbols/config:** `DBusHashType`; lookup/insert/remove for string/int/uintptr; pollable-key wrappers via `DBUS_HASH_POLLABLE`.
- **Dependencies:** memory/types/sysdeps headers.
- **Integration role:** Shared mapping API across platform-neutral and platform-specific internals.
- **Risks:** Opaque iterator represented by dummy fields, so ABI-size coupling matters.
- **Study notes:** Inline pollable helpers abstract Windows socket-handle vs Unix fd key type differences.

### `sources/base-system/dbus/dbus/dbus-init-win.cpp`
- **Purpose:** Ensures once-per-process Windows threading init runs via C++ static constructor.
- **Important symbols/config:** `DBusInternalInit` static object; `_dbus_threads_windows_ensure_ctor_linked`.
- **Dependencies:** C/C++ boundary through `extern "C"` and `dbus-init-win.h`.
- **Integration role:** Bootstrap path for Windows global thread primitives before other DBus internals run.
- **Risks:** Depends on linker retaining TU; helper function exists specifically to force retention.
- **Study notes:** `must_not_be_omitted()` is a deliberate anti-dead-strip hook.

### `sources/base-system/dbus/dbus/dbus-init-win.h`
- **Purpose:** Minimal C-compatible declarations for Windows global init helpers.
- **Important symbols/config:** `_dbus_threads_windows_init_global`, `_dbus_threads_windows_ensure_ctor_linked`.
- **Dependencies:** Intentionally avoids other private headers for C++ compatibility.
- **Integration role:** Narrow interface from C modules into C++ ctor-based bootstrap logic.
- **Risks:** If not called/referenced appropriately, ctor TU could be omitted in some link modes.
- **Study notes:** Header comment documents why `<stdatomic.h>`-using headers are excluded.

### `sources/base-system/dbus/dbus/dbus-internals.c`
- **Purpose:** Central internal utilities: warnings/asserts/verbose logging, memory/string helpers, UUID read/write/generation, OOM-test harness.
- **Important symbols/config:** `_dbus_warn*`, `_dbus_real_assert*`, `_dbus_strdup`, `_dbus_memdup`, `_dbus_generate_uuid`, `_dbus_read_uuid_file`, `_dbus_get_local_machine_uuid_encoded`; env toggles `DBUS_FATAL_WARNINGS`, `DBUS_VERBOSE`.
- **Dependencies:** Many core modules (`dbus-string`, protocol, marshal, sysdeps, tests), platform-specific debug output branches.
- **Integration role:** Cross-cutting infrastructure used by nearly all internal modules.
- **Risks:** Global mutable state (`warn_initted`, verbosity, machine UUID cache) has relaxed thread assumptions in places; behavior varies with compile-time flags (`DBUS_ENABLE_VERBOSE_MODE`, assertions, embedded tests).
- **Study notes:** UUID path treats malformed existing files as hard errors even with `create_if_not_found`; machine UUID cache is generation-guarded under global lock.

### `sources/base-system/dbus/dbus/dbus-internals.h`
- **Purpose:** Core private header for internal macros, assertions, locks, utility APIs, UUID constants/types, and compile-time feature plumbing.
- **Important symbols/config:** `_dbus_assert`, `_dbus_return_if_fail`, error-state assertion macros, alignment helpers, global-lock enum, `_DBUS_SET_OOM`, `DBusGUID`.
- **Dependencies:** internal macros, threads, sysdeps, public base headers.
- **Integration role:** Foundational internal contract included broadly across libdbus implementation.
- **Risks:** Macro-heavy API can hide control flow; behavior changes substantially with `DBUS_DISABLE_ASSERT/CHECKS`; lock enum index stability matters for global lock arrays elsewhere.
- **Study notes:** Header explicitly separates programming-error handling (assert/warn) from recoverable runtime errors (`DBusError`).

### `sources/base-system/dbus/dbus/dbus-keyring.c`
- **Purpose:** Manages per-user cookie keyrings used by DBus auth mechanisms (load, validate, rotate, persist, lockfile coordination).
- **Important symbols/config:** `DBusKeyring`, `DBusKey`; timeouts `NEW_KEY_TIMEOUT_SECONDS`, `EXPIRE_KEYS_TIMEOUT_SECONDS`, `MAX_TIME_TRAVEL_SECONDS`; lock retry constants.
- **Dependencies:** credentials APIs, file helpers, string/list/sysdeps/random helpers, directory privacy checks.
- **Integration role:** Backing store for cookie-based auth challenge/response between clients and servers sharing user homedir access.
- **Risks:** Locking is intentionally “best effort” (stale lock heuristics); secrets are on disk and in regular memory; malformed file lines are skipped, which can mask partial corruption.
- **Study notes:** Context validation forbids dots/slashes/whitespace/newlines to prevent path confusion and protocol ambiguity; servers add/expire keys, clients mostly read.

### `sources/base-system/dbus/dbus/dbus-keyring.h`
- **Purpose:** Internal keyring API declarations.
- **Important symbols/config:** Create/ref/unref; context validation; best-key selection; credential ownership check; hex-key retrieval.
- **Dependencies:** `DBusCredentials`, `DBusString`, `DBusError`.
- **Integration role:** Interface consumed by auth components to fetch current cookie material.
- **Risks:** Caller must manage `DBusError` and object lifetime correctly.
- **Study notes:** `get_hex_key` returns `TRUE` for “key not found” if no OOM, so callers must distinguish empty-result semantics.

### `sources/base-system/dbus/dbus/dbus-list.c`
- **Purpose:** Circular doubly-linked list utility with pooled node allocation.
- **Important symbols/config:** `DBusList`; alloc/free link via global `list_pool`; append/prepend/insert/remove/pop/copy/foreach.
- **Dependencies:** `dbus-mempool`, global locks (`_DBUS_LOCK(list)`), internals/asserts.
- **Integration role:** Low-level container used broadly where lightweight intrusive-like list behavior is needed.
- **Risks:** Not thread-safe per-list; global pool lock contention possible; data payload ownership is caller-defined, so misuse can leak/free wrong memory.
- **Study notes:** Empty list is `NULL`; circular representation makes append/prepend O(1) while preserving simple iteration macros.

### `sources/base-system/dbus/dbus/dbus-list.h`
- **Purpose:** Declares `DBusList` node layout and list utility API.
- **Important symbols/config:** traversal macros `_dbus_list_get_next_link/_get_prev_link`; full operation set including link-level insertion/removal.
- **Dependencies:** internals + base types.
- **Integration role:** Shared list abstraction for internal modules.
- **Risks:** Macros assume list/link consistency; passing alien link pointers is undefined/assert-fail territory.
- **Study notes:** Provides both data-level and preallocated-link APIs for allocation-sensitive paths.

### `sources/base-system/dbus/dbus/dbus-macros-internal.h`
- **Purpose:** Internal macro layer for symbol visibility and test export controls.
- **Important symbols/config:** `DBUS_PRIVATE_EXPORT`, `DBUS_INTRUSIVE_TESTS_EXPORT`, `DBUS_EMBEDDED_TESTS_EXPORT`.
- **Dependencies:** public `dbus-macros.h`.
- **Integration role:** Unifies compiler/platform-specific visibility for non-public internal symbols.
- **Risks:** Misconfigured compile definitions (`dbus_1_EXPORTS`, `DBUS_STATIC_BUILD`) can break symbol visibility/linking.
- **Study notes:** Explicitly blocks inclusion from public umbrella context (`DBUS_INSIDE_DBUS_H` guard).

### `sources/base-system/dbus/dbus/dbus-macros.h`
- **Purpose:** Public foundational macros for C/C++ linkage, attributes, exports, and common constants.
- **Important symbols/config:** `DBUS_BEGIN_DECLS/END_DECLS`, `DBUS_EXPORT`, `DBUS_DEPRECATED`, printf/noreturn/unused attributes, `_DBUS_WARN_UNUSED_RESULT`, `_dbus_clear_pointer_impl`.
- **Dependencies:** Compiler feature detection (`__GNUC__`, `_MSC_VER`, etc.).
- **Integration role:** Base portability/ABI layer used by both public and private headers.
- **Risks:** Build-flag combinations can alter symbol decoration; macro misuse in user code can create subtle portability issues.
- **Study notes:** Header is gated to discourage direct inclusion except through `<dbus/dbus.h>` (or during libdbus compilation).

