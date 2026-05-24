# Research: sources/base-system/dbus/dbus/dbus-marshal-recursive.h

Source group: `group-001423-28a6aba99221`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/dbus/dbus/dbus-marshal-recursive.c`

- **Purpose:** Core recursive marshalling engine for D-Bus typed values. Implements `DBusTypeReader`/`DBusTypeWriter` traversal, container recurse/unrecurse, in-place edits, and copy/realign logic.
- **Important symbols/config:**
  - Reader class vtable: `DBusTypeReaderClass` and concrete classes (`body`, `struct`, `dict_entry`, `array`, `variant`, plus `types_only` variants).
  - Signature walking: `_dbus_type_signature_next()`, `find_len_of_complete_type()`.
  - Write/copy internals: `_dbus_type_writer_write_reader_partial()`, `writer_write_reader_helper()`.
  - In-place mutation path: `_dbus_type_reader_set_basic()`, `_dbus_type_reader_delete()`, `ReplacementBlock`, `DBusArrayLenFixup`.
  - Trace toggles: `RECURSIVE_MARSHAL_READ_TRACE`, `RECURSIVE_MARSHAL_WRITE_TRACE`.
- **Dependencies:** `dbus-marshal-basic.h` (basic read/write/skip), `dbus-signature.h` (type/alignment helpers), `dbus-internals.h`, list/string helpers.
- **Integration role:** This is the low-level “typed cursor” layer used by higher message APIs/iterators and by validation/copy paths when constructing or rewriting message payloads.
- **Risks:** Complex `type_pos` semantics (insertion point vs expectation), subtle alignment/array-length fixups, and partial-copy `start_after` logic are bug-prone. Some correctness relies on assertions and on valid signatures. Variable-length set path casts away `const` on value buffers.
- **Study notes:** Track invariants per container (`type_pos`, `value_pos`, array `len_pos/start_pos`). Read writer recurse/unrecurse comments carefully; they encode key state-machine rules.

---

## FILE: `sources/base-system/dbus/dbus/dbus-marshal-recursive.h`

- **Purpose:** Internal interface contract for recursive marshal reader/writer machinery.
- **Important symbols/config:**
  - Data structures: `DBusTypeReader`, `DBusTypeWriter`, `DBusArrayLenFixup`.
  - Reader API: init, recurse, next, read basic/raw/fixed arrays, set/delete.
  - Writer API: init variants, recurse/unrecurse, write basic/fixed arrays, copy from reader.
  - Signature helper: `_dbus_type_signature_next()`.
- **Dependencies:** `dbus-protocol.h` constants/types, `dbus-list.h` and `DBusString`-using APIs.
- **Integration role:** Shared internal ABI between marshalling, validation, and message-building internals.
- **Risks:** Bitfields (`array_len_offset`, flags) and positional fields must remain layout/semantic compatible with `.c` logic; misuse of private APIs can corrupt wire format.
- **Study notes:** Treat this header as a stateful iterator protocol; pair with `.c` comments for legal call sequences.

---

## FILE: `sources/base-system/dbus/dbus/dbus-marshal-validate.c`

- **Purpose:** Validates signatures, marshaled body bytes, and D-Bus naming/path strings; returns granular `DBusValidity` reasons.
- **Important symbols/config:**
  - Signature validator: `_dbus_validate_signature_with_reason()`.
  - Body validator: `_dbus_validate_body_with_reason()` + recursive `validate_body_helper()`.
  - Name/path validators: `_dbus_validate_path/interface/member/error_name/bus_name/bus_namespace`.
  - Error text mapping: `_dbus_validity_to_error_message()`.
  - Character-class macros: `VALID_*` name/bus rules.
- **Dependencies:** Recursive type reader (`dbus-marshal-recursive.h`), basic marshal/alignment helpers, signature/string internals.
- **Integration role:** Defensive boundary for untrusted wire data before message consumption; also used for header-value checks and test diagnostics.
- **Risks:** Deep recursion and nested container handling are sensitive (explicit depth limits exist). Several validators note range-handling inconsistency in TODO comments. Correctness depends on strict padding, nul-termination, and length checks.
- **Study notes:** Follow flow: signature validity first, then byte-level walk using types-only reader. Pay attention to variant validation (single complete type required).

---

## FILE: `sources/base-system/dbus/dbus/dbus-marshal-validate.h`

- **Purpose:** Public-internal declarations for marshaled-data validation and validity enums.
- **Important symbols/config:**
  - `DBusValidationMode` trust model.
  - `DBusValidity` enum with fixed numeric codes (used heavily in testing/reporting).
  - Validators for signatures, bodies, names, and utf8 macro alias.
  - Debug-check macro framework: `DECLARE_DBUS_NAME_CHECK` / `DEFINE_DBUS_NAME_CHECK`.
- **Dependencies:** `dbus-string.h`; compile-time behavior changes with `DBUS_DISABLE_CHECKS`.
- **Integration role:** Central error taxonomy consumed across loader/message parsing.
- **Risks:** Enum values are effectively protocol diagnostics contract for tests/tools; changing codes or meanings is high-impact.
- **Study notes:** Keep distinction clear: `_dbus_validate_*` is for untrusted data, `_dbus_check_is_valid_*` is for internal assertions/`_dbus_return_if_fail`.

---

## FILE: `sources/base-system/dbus/dbus/dbus-memory.c`

- **Purpose:** Memory allocation wrappers (`dbus_malloc*`, `dbus_free`, `dbus_realloc`), shutdown callback registry, and optional embedded-test fault-injection/debug guards.
- **Important symbols/config:**
  - Public allocators: `dbus_malloc`, `dbus_malloc0`, `dbus_realloc`, `dbus_free`, `dbus_free_string_array`, `dbus_shutdown`.
  - Test/debug knobs (env-driven): `DBUS_MALLOC_FAIL_NTH`, `DBUS_MALLOC_FAIL_GREATER_THAN`, `DBUS_MALLOC_GUARDS`, `DBUS_DISABLE_MEM_POOLS`, `DBUS_MALLOC_BACKTRACES`, `DBUS_MALLOC_CANNOT_FAIL`.
  - Guard logic: `GUARD_*`, `set_guards()`, `check_guards()`.
  - Shutdown infra: `registered_globals`, `_dbus_register_shutdown_func*`, `_dbus_current_generation`.
- **Dependencies:** internals/sysdeps/list/threads/atomics/test TAP.
- **Integration role:** Foundation layer used by nearly all libdbus allocations and global teardown lifecycle.
- **Risks:** `dbus_shutdown()` is explicitly not thread-safe; misuse can break active users. Debug globals are not fully thread-safe (test-only). Alloc/failure simulation can alter behavior across test configurations.
- **Study notes:** For debugging leaks/corruption, learn guard mode + outstanding-block counter path; for lifecycle issues, inspect generation/shutdown callback ordering.

---

## FILE: `sources/base-system/dbus/dbus/dbus-memory.h`

- **Purpose:** Public allocator API declarations and convenience macros.
- **Important symbols/config:**
  - API: `dbus_malloc`, `dbus_malloc0`, `dbus_realloc`, `dbus_free`, `dbus_free_string_array`, `dbus_shutdown`.
  - Typed alloc macros: `dbus_new`, `dbus_new0`.
  - Attributes: `DBUS_MALLOC`, `DBUS_ALLOC_SIZE`.
  - Include guard policy: only via `<dbus/dbus.h>` unless building dbus.
- **Dependencies:** `dbus-macros.h`, `<stddef.h>`.
- **Integration role:** Stable front door for application and internal allocation use.
- **Risks:** `dbus_new`/`dbus_new0` use raw multiplication without built-in overflow checking at macro level.
- **Study notes:** Understand this header as API surface; implementation details (fault injection, guards, counters) are in `dbus-memory.c`.

---

## FILE: `sources/base-system/dbus/dbus/dbus-mempool.c`

- **Purpose:** Internal fixed-size memory pool allocator to reduce per-object malloc overhead and fragmentation.
- **Important symbols/config:**
  - Core structs: `DBusMemPool`, `DBusMemBlock`, `DBusFreedElement`.
  - API impl: `_dbus_mem_pool_new/free/alloc/dealloc`.
  - Block growth strategy: block size doubles up to overflow guard.
  - Free-list recycling and optional zeroing (`zero_elements`).
  - Debug/test paths: disable pools fallback, fail-alloc counter integration.
  - Valgrind instrumentation hooks: `VALGRIND_*`.
- **Dependencies:** `dbus-memory`, internals, valgrind internal macros.
- **Integration role:** Internal allocator for frequently allocated uniform objects (list nodes, parser/message internals, etc.).
- **Risks:** Not thread-safe on its own; deallocating with wrong pool corrupts free list. Growth strategy can hold memory until pool destroy (no block compaction).
- **Study notes:** Distinguish normal path vs `DBUS_DISABLE_MEM_POOLS` debug path; accounting via `allocated_elements` drives “pool empty” result.

---

## FILE: `sources/base-system/dbus/dbus/dbus-mempool.h`

- **Purpose:** Internal API for memory pools.
- **Important symbols/config:**
  - Opaque `DBusMemPool`.
  - Lifecycle and allocation functions.
  - Optional stats function `_dbus_mem_pool_get_stats` under `DBUS_ENABLE_STATS`.
- **Dependencies:** internals/memory/types headers.
- **Integration role:** Shared interface for modules that want pooled fixed-size allocations.
- **Risks:** API assumes strict alloc/dealloc pairing with same pool and object size discipline.
- **Study notes:** Use this when object lifetime fits pool semantics; otherwise prefer general allocators.

---

## FILE: `sources/base-system/dbus/dbus/dbus-message-internal.h`

- **Purpose:** Internal message subsystem declarations not exposed in public API.
- **Important symbols/config:**
  - Loader lifecycle/buffer APIs: `_dbus_message_loader_*`.
  - Message internals: network data access, unix-fd access, lock/unlock, counter management, unknown-field stripping.
  - Variant helper API: `_dbus_variant_*`.
  - Verbose ref tracing macro/function: `_dbus_message_trace_ref`.
- **Dependencies:** marshal validation, message/resource/list headers; conditional UNIX FD support.
- **Integration role:** Glue between transport/loader, message object internals, and parser/validator.
- **Risks:** Internal-only invariants (buffer ownership, outstanding fd arrays, corruption states) are easy to violate if called out of contract.
- **Study notes:** Map this header together with `dbus-message-private.h` for concrete struct semantics and ownership rules.

---

## FILE: `sources/base-system/dbus/dbus/dbus-message-private.h`

- **Purpose:** Shared private definitions between message implementation units (`dbus-message.c`, `dbus-message-util.c`).
- **Important symbols/config:**
  - Concrete `DBusMessageLoader` structure: buffered bytes, parsed message queue, limits, corruption state, unix-fd pending queue/callback.
  - Concrete `DBusMessage` structure: refcount, header/body storage, lock state, counters, iterator invalidation stamp, data slots, generation tracking, unix-fd arrays/counters.
  - Constant: `CHANGED_STAMP_BITS` for iterator validation.
  - Internal varargs extraction helper declaration.
- **Dependencies:** message internals/public message API, dataslot, marshal header.
- **Integration role:** Canonical internal data model for message parsing, mutation, resource accounting, and fd passing.
- **Risks:** Bitfields and counters are tightly coupled with iterator validity/resource tracking; inconsistent updates can cause subtle corruption or stale-iterator bugs.
- **Study notes:** Prioritize understanding `changed_stamp`, `locked`, and size/fd counter deltas; these enforce correctness under mutation/send lifecycle.

---

## FILE: `sources/base-system/dbus/dbus/dbus-message-util.c`

- **Purpose:** Small utility split from main message implementation, currently exposing unix-fd count accessor for bus/tests/internal callers.
- **Important symbols/config:** `_dbus_message_get_n_unix_fds()` with `#ifdef HAVE_UNIX_FD_PASSING` fallback to `0`.
- **Dependencies:** `dbus-message-private.h` for internal struct access.
- **Integration role:** Lightweight internal helper to avoid wider coupling to full message implementation file.
- **Risks:** Minimal; compile-time behavior differs with UNIX FD passing support.
- **Study notes:** Trivial file; main semantics come from `DBusMessage` field ownership in private headers.

