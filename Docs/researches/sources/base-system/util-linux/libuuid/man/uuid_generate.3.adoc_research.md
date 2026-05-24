# Research: sources/base-system/util-linux/libuuid/man/uuid_generate.3.adoc

Source group: `group-009272-66d00a465a8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/libuuid/man/Makemodule.am`
- **Purpose:** Automake fragment declaring libuuid manpage outputs, source `.adoc` files to distribute, and manual-page link aliases.
- **Important symbols/configuration:**
  - `MANPAGES += ...`: canonical generated manpages (`uuid.3`, `uuid_clear.3`, etc.).
  - `dist_noinst_DATA += ...`: AsciiDoc sources shipped in tarballs but not installed directly.
  - `MANLINKS += ...`: link-style man entries for `uuid_generate_random.3`, `uuid_generate_time.3`, `uuid_generate_time_safe.3` (documented via `uuid_generate(3)`).
- **Dependencies:** Automake build variables/macros; AsciiDoc toolchain elsewhere in util-linux build.
- **Integration role:** Source-of-truth list for manpage packaging/install in Automake-based builds.
- **Risks:** Drift between this list and Meson/man sources can cause missing docs in one build system.
- **Study notes:** Compare against `meson.build` and function exports to ensure all public APIs are documented and installed consistently.

## `sources/base-system/util-linux/libuuid/man/meson.build`
- **Purpose:** Meson-side declaration of libuuid manpage AsciiDoc source files.
- **Important symbols/configuration:**
  - `lib_uuid_manadocs = files(...)` with 9 `.adoc` files.
- **Dependencies:** Meson build scripts that consume `lib_uuid_manadocs` (not shown in this snippet).
- **Integration role:** Meson equivalent of Automake man source enumeration.
- **Risks:** No `MANLINKS` equivalent visible here; alias pages may rely on separate Meson logic, so potential parity gaps with Automake.
- **Study notes:** Track where `lib_uuid_manadocs` is used to verify install/link generation behavior matches `Makemodule.am`.

## `sources/base-system/util-linux/libuuid/man/uuid.3.adoc`
- **Purpose:** Top-level library manpage introducing libuuid and compatibility claims.
- **Important symbols/configuration:**
  - Metadata: `:lib: libuuid`, `:firstversion: 2.15.1`, `:man source: util-linux {release-version}`.
  - Declares DCE compatibility and RFC-4122 V3/V5 compatibility.
  - Includes shared footer files (`bugreports`, `footer-lib`, optional `translation`).
- **Dependencies:** AsciiDoc includes under `man-common/`; references other manpages and `uuidgen(1)`.
- **Integration role:** Entry point for users discovering libuuid API surface.
- **Risks:** Claims are broad (“reasonably expected to be unique”); readers must consult per-function pages for algorithm/security nuances.
- **Study notes:** Use as index; then drill into generation/parsing pages for behavior details.

## `sources/base-system/util-linux/libuuid/man/uuid_clear.3.adoc`
- **Purpose:** Documents nulling a UUID value.
- **Important symbols/configuration:**
  - API: `void uuid_clear(uuid_t uu);`
  - Semantics: set UUID to NULL value.
- **Dependencies:** `#include <uuid.h>`.
- **Integration role:** Basic state-reset helper used with `uuid_is_null`, comparisons, and initialization paths.
- **Risks:** NULL UUID is a sentinel, not “invalid memory”; misuse as uniqueness marker can cause logic bugs.
- **Study notes:** Pair with `uuid_is_null(3)` for lifecycle handling patterns.

## `sources/base-system/util-linux/libuuid/man/uuid_compare.3.adoc`
- **Purpose:** Documents UUID comparison ordering/equality.
- **Important symbols/configuration:**
  - API: `int uuid_compare(const uuid_t uu1, const uuid_t uu2);`
  - Return semantics are lexicographic (<0, 0, >0).
- **Dependencies:** `uuid_t` from `<uuid.h>`.
- **Integration role:** Canonical comparator for sort/order/equality checks on binary UUIDs.
- **Risks:** Lexicographic ordering is not temporal/semantic ordering; avoid assuming chronology.
- **Study notes:** For equality-only checks, still valid via `==0`; for “is empty,” prefer `uuid_is_null`.

## `sources/base-system/util-linux/libuuid/man/uuid_copy.3.adoc`
- **Purpose:** Documents copying UUID binary values.
- **Important symbols/configuration:**
  - API: `void uuid_copy(uuid_t dst, const uuid_t src);`
  - “Return value” section clarifies result is stored in `dst`.
- **Dependencies:** `<uuid.h>`.
- **Integration role:** Explicit API-level copy helper instead of raw memory operations.
- **Risks:** As `void`, no error reporting; caller must ensure valid buffers/types.
- **Study notes:** Mostly convenience/readability; function contracts remain simple.

## `sources/base-system/util-linux/libuuid/man/uuid_generate.3.adoc`
- **Purpose:** Core generation page covering random, time-based, safe-time, and namespace-hash UUID creation.
- **Important symbols/configuration:**
  - APIs: `uuid_generate`, `uuid_generate_random`, `uuid_generate_time`, `uuid_generate_time_safe`, `uuid_generate_md5`, `uuid_generate_sha1`.
  - RNG preference order: `getrandom(2)` then `/dev/urandom` or `/dev/random`; fallback time+MAC+PRNG algorithm.
  - Safety/synchronization notes: global clock state file and/or `uuidd(8)` daemon for cross-process uniqueness.
  - `uuid_generate_time_safe` returns `0` safe, `-1` otherwise.
- **Dependencies:** kernel RNG interfaces, device nodes, possible `uuidd` runtime availability/permissions.
- **Integration role:** Primary behavioral contract for UUID creation strategy and tradeoffs.
- **Risks:**
  - Time/MAC method can leak host/time info (privacy).
  - PRNG fallback may weaken uniqueness guarantees.
  - MD5/SHA1 variants are predictable by design (namespace+name), not random secrets.
- **Study notes:** Critical page for security/privacy review; map callers to the exact variant they use.

## `sources/base-system/util-linux/libuuid/man/uuid_is_null.3.adoc`
- **Purpose:** Documents checking whether UUID equals the NULL UUID.
- **Important symbols/configuration:**
  - API: `int uuid_is_null(const uuid_t uu);`
  - Returns `1` for NULL UUID, else `0`.
- **Dependencies:** `<uuid.h>`.
- **Integration role:** Sentinel/state check in initialization, optional fields, and validation logic.
- **Risks:** NULL UUID may be a legitimate stored value in some systems; treat according to domain semantics.
- **Study notes:** Use with `uuid_clear` to model “unset” state consistently.

## `sources/base-system/util-linux/libuuid/man/uuid_parse.3.adoc`
- **Purpose:** Documents text-to-binary UUID parsing APIs.
- **Important symbols/configuration:**
  - APIs: `uuid_parse(const char *in, uuid_t uu)`, `uuid_parse_range(const char *in_start, const char *in_end, uuid_t uu)`.
  - Expected textual format: canonical hyphenated 36-char UUID string (+ NUL for full string form).
  - Return: `0` success, `-1` failure.
- **Dependencies:** `<uuid.h>`; compatible with DCE/RFC-4122 forms.
- **Integration role:** Boundary conversion for CLI/config/network/string inputs.
- **Risks:** Parse failure must be handled explicitly; range variant requires careful pointer bounds management.
- **Study notes:** `uuid_parse_range` is useful for substring parsing without temporary allocation.

## `sources/base-system/util-linux/libuuid/man/uuid_time.3.adoc`
- **Purpose:** Documents extraction of creation time from time-based UUIDs.
- **Important symbols/configuration:**
  - API: `time_t uuid_time(const uuid_t uu, struct timeval *ret_tv);`
  - Only meaningful for time-based UUIDs (not guaranteed for others).
  - Returns epoch seconds; optionally fills `ret_tv` with sec+usec.
- **Dependencies:** `<uuid.h>`, `time_t`, `struct timeval`.
- **Integration role:** Enables timestamp recovery for UUIDs generated via time algorithms.
- **Risks:** Misuse on random/hash UUIDs yields unreliable semantics; callers must know UUID provenance.
- **Study notes:** Couple with generation mode tracking if application needs trustworthy creation times.

## `sources/base-system/util-linux/libuuid/man/uuid_unparse.3.adoc`
- **Purpose:** Documents binary-to-text UUID formatting.
- **Important symbols/configuration:**
  - APIs: `uuid_unparse`, `uuid_unparse_upper`, `uuid_unparse_lower`.
  - Output buffer must hold 36 chars plus trailing `'\0'`.
  - Default `uuid_unparse` case is system-dependent; explicit upper/lower variants available.
- **Dependencies:** `<uuid.h>`.
- **Integration role:** Standard serialization for logs, APIs, storage, and human-readable output.
- **Risks:** Buffer sizing errors if caller allocates less than 37 bytes; case variability can impact strict string comparisons.
- **Study notes:** Prefer explicit upper/lower functions where stable textual normalization is required.

