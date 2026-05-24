# Research: sources/base-system/systemd/src/libsystemd/sd-id128/id128-util.h

Source group: `group-008705-b482a78c104a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [id128-util.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/libsystemd/sd-id128/id128-util.c)

- **Purpose:** Internal utility layer for 128-bit ID handling: validation, file I/O (plain/UUID formats), hashing/comparison helpers, UUID v4 bit normalization, product UUID lookup, deterministic digest-to-ID, and cross-namespace boot ID retrieval for containers/machines.
- **Important symbols/configuration:** `Id128Flag`-driven behavior (`ID128_FORMAT_*`, `ID128_REFUSE_NULL`, `ID128_SYNC_ON_WRITE`), `id128_read_fd()` error contract (`-ENOMEDIUM`, `-ENOPKG`, `-EUCLEAN`), `id128_make_v4_uuid()`, `id128_get_product()`, `id128_get_boot_for_machine()`.
- **Dependencies:** `sd-id128` core conversion APIs, fs/fd helpers (`xopenat*`, `loop_read/write`, `fsync_full`), hashing (`sha256_direct`, siphash ops), namespace/container/process helpers (`namespace_open/fork`, `container_get_leader`, `pidref_wait...`), virtualization/container detection.
- **Integration role:** Acts as the non-public “plumbing” used by public `sd-id128` APIs and higher-level systemd code that reads/writes machine/boot/product identity files.
- **Risks:** Strict length/format checks intentionally reject extra bytes/whitespace; semantic sentinel handling (`"uninitialized"`) is special-cased; cross-namespace boot ID path depends on fork/socket IPC and can fail as `-EIO` on partial child failures.
- **Study notes:** Focus on error mapping strategy and trust boundaries (host vs container product UUID); trace `id128_get_boot_for_machine()` lifecycle for namespace and IPC correctness.

### [id128-util.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/libsystemd/sd-id128/id128-util.h)

- **Purpose:** Internal header defining ID128 utility API surface and flags shared across libsystemd components.
- **Important symbols/configuration:** `Id128Flag` enum controls accepted wire format and null-ID policy; inline wrappers `id128_read()`/`id128_write()` default to `AT_FDCWD`; `ERRNO_IS_NEG_MACHINE_ID_UNSET()` normalizes “machine-id unset” error triad.
- **Dependencies:** `sd-id128.h` type definitions plus internal errno/forward declarations.
- **Integration role:** Contract point between low-level utility implementation and public-facing `sd-id128.c`.
- **Risks:** Callers must set compatible format flags; mismatch causes parse/write failures by design.
- **Study notes:** Use this header to map flag semantics before reading call sites in `sd-id128.c` and tests.

### [sd-id128.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/libsystemd/sd-id128/sd-id128.c)

- **Purpose:** Public libsystemd `sd-id128` implementation: string conversion/parsing, machine/boot/invocation ID retrieval, random UUID generation, and deterministic app-specific derivations.
- **Important symbols/configuration:** `sd_id128_to_string()`, `sd_id128_to_uuid_string()`, `sd_id128_from_string()`, cached getters (`thread_local` `saved_*` IDs), `sd_id128_get_invocation()` env-first then keyring fallback, `sd_id128_get_app_specific()` via HMAC-SHA256 then v4 bit fixup.
- **Dependencies:** Internal ID128 utilities, path chasing (`chase_and_open*`), keyring APIs (`request_key`, `keyctl`, descriptor parsing), random/HMAC utilities, proc status helpers.
- **Integration role:** Main external API layer consumed by systemd units/tools and client applications linking libsystemd.
- **Risks:** Thread-local caching may hide later runtime identity changes; keyring descriptor parsing assumes stable kernel format; invocation ID trust differs by source (env acceptable for user services, keyring for system services).
- **Study notes:** Key design pattern is “derive stable app IDs from base IDs without exposing base directly”; review how error translation preserves caller-observable semantics.

### [test-id128.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/libsystemd/sd-id128/test-id128.c)

- **Purpose:** Behavioral and regression tests for parsing/formatting, read/write semantics, app-specific derivation, invocation ID access, `*_at` path-handling behavior, and null-ID refusal.
- **Important symbols/configuration:** `ID128_WALDI` fixture, explicit checks for malformed UUID/plain strings, `id128_read_fd()` sentinel `"uninitialized"` handling, capability-dependent rewrite behavior, benchmark for `sd_id128_get_machine_app_specific()`.
- **Dependencies:** systemd test framework (`ASSERT_*`, `DEFINE_TEST_MAIN`), temp file/dir helpers, capability checks, daemon environment checks (`sd_booted()`).
- **Integration role:** Encodes expected API contracts and edge-case error codes; documents intended semantics as executable spec.
- **Risks:** Environment-sensitive branches (`sd_booted`, machine-id presence, keyring state) can reduce coverage in constrained CI; no direct coverage shown here for `id128_get_product()` and namespace-based `id128_get_boot_for_machine()`.
- **Study notes:** Treat this file as the fastest source for expected errno semantics and format compatibility guarantees.

