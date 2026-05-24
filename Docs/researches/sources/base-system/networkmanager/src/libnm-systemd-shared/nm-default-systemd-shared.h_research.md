# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/nm-default-systemd-shared.h

Source group: `group-004059-793e9245b37d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-systemd-shared/README.md`

- **Purpose**
  - Documents why `libnm-systemd-shared` exists: a **forked subset of systemd sources** built as a static helper library, primarily to support `libnm-systemd-core` (including NM’s internal DHCPv6 usage).
  - States strategic intent to **minimize reliance** on this fork and eventually drop it.

- **Important process/configuration**
  - Defines a recurring **upstream reimport cadence** (every 4–8 weeks).
  - Prescribes a specific git workflow with a dedicated `systemd` branch, scripted import steps in commit messages, then merge into `main` and test across distributions in GitLab CI.
  - Hints emphasize minimizing source divergence:
    - Prefer `#if 0` on unused function definitions.
    - Avoid header patching where possible.
    - Use dummy adapter headers under `sd-adapt-*` when needed.
    - Preserve merge history to improve conflict resolution.

- **Dependencies / integration role**
  - Process-coupled dependency on upstream systemd history and on internal branch discipline (`systemd` + `main` merge flow).
  - Integrates with CI matrix validation across distributions.

- **Risks**
  - Drift from upstream can hide security/behavior fixes.
  - Overusing forked helpers increases lock-in and future removal cost.
  - Rebase-heavy workflows can degrade mergeability versus preserved merge history.

- **Study notes**
  - This README is operationally critical: it is effectively the maintenance policy for keeping a vendored fork sustainable.

---

## `sources/base-system/networkmanager/src/libnm-systemd-shared/meson.build`

- **Purpose**
  - Builds `libnm_systemd_shared` as a **static library** from selected forked systemd source files plus NM wrapper code.
  - Exposes include directories via `libnm_systemd_shared_dep_inc`.

- **Important symbols/configuration**
  - Target: `static_library('nm-systemd-shared', ...)`.
  - Compile flags: `c_args: libnm_systemd_common_cflags`.
  - Dependency: `glib_dep`.
  - Include roots:
    - local adapters and imported trees: `sd-adapt-shared`, `src/basic`, `src/fundamental`, `src/shared`
    - project-level includes: `top_inc`, `src_inc`.

- **Dependencies / integration role**
  - Pulls many low-level systemd modules (`alloc-util`, `extract-word`, `hashmap`, `socket-util`, `dns-domain`, `web-util`, etc.).
  - Provides a reusable include dependency (`declare_dependency`) for other build targets, likely `libnm-systemd-core`.

- **Risks**
  - Large source list implies high coupling to upstream file layout/API details.
  - Any upstream renames/signature changes can break build during reimport.
  - Static linkage duplicates code across artifacts if not carefully scoped.

- **Study notes**
  - The source list reveals exactly which systemd subsystems NM depends on; useful for future minimization/removal planning.

---

## `sources/base-system/networkmanager/src/libnm-systemd-shared/nm-default-systemd-shared.h`

- **Purpose**
  - Establishes a compile-time default header context for this subcomponent.

- **Important symbols/configuration**
  - Includes `libnm-glib-aux/nm-default-glib.h`.
  - Undefines and resets:
    - `NETWORKMANAGER_COMPILATION`
    - to `NM_NETWORKMANAGER_COMPILATION_SYSTEMD_SHARED`.

- **Dependencies / integration role**
  - Acts as a boundary header to ensure correct macro environment for files in `libnm-systemd-shared`.

- **Risks**
  - Macro-context headers are sensitive to include order; misuse can produce subtle compilation-mode mismatches.

- **Study notes**
  - Small but central for build identity and conditional compilation behavior in this module.

---

## `sources/base-system/networkmanager/src/libnm-systemd-shared/nm-sd-utils-shared.c`

- **Purpose**
  - Provides NM-facing wrapper/bridge utilities around imported systemd helpers (DNS, URL validation, word extraction), plus test-exposed behavior parity helpers.

- **Important symbols/configuration**
  - `const bool mempool_use_allowed = true;` (global toggle consumed by imported code paths).
  - DNS wrappers:
    - `nm_sd_dns_name_to_wire_format()` -> `dns_name_to_wire_format()`
    - `nm_sd_dns_name_is_valid()` -> `dns_name_is_valid()`
    - `nm_sd_dns_name_normalize()` wraps `dns_name_normalize()` and returns ownership via `g_steal_pointer`.
  - URL validation:
    - internal `_http_url_is_valid(url, only_https)` checks scheme and ASCII-only remainder.
    - `nm_sd_http_url_is_valid_https()` enforces stricter HTTPS and asserts parity constraint with systemd `http_url_is_valid()` behavior.
  - Test utility:
    - `nmtst_systemd_extract_first_word_all()` repeatedly calls `extract_first_word(..., EXTRACT_UNQUOTE | EXTRACT_RELAX)` to emulate `/proc/cmdline` parsing and returns a NULL-terminated `strv`.

- **Dependencies / integration role**
  - Directly depends on systemd-imported headers: `dns-domain.h`, `hexdecoct.h`, `hostname-util.h`, `path-util.h`, `web-util.h`.
  - Uses GLib memory/container utilities (`GPtrArray`, `g_free`, `g_assert`, etc.).
  - Serves as a stable NM abstraction layer while still relying on systemd internals.

- **Risks**
  - Explicit malloc/g_malloc interoperability note indicates allocator-contract fragility if assumptions change.
  - Assertion tying NM and systemd URL validators can fail after upstream reimport if semantics diverge.
  - Parsing behavior intentionally mirrors systemd; upstream flag/logic changes can cause silent behavior drift unless tests catch it.

- **Study notes**
  - This file is a key “compatibility seam”: behavior is intentionally constrained to match systemd while exposing NM-specific entry points.

---

## `sources/base-system/networkmanager/src/libnm-systemd-shared/nm-sd-utils-shared.h`

- **Purpose**
  - Public header declaring shared utility APIs exposed by `nm-sd-utils-shared.c`.

- **Important symbols/configuration**
  - DNS API declarations:
    - `nm_sd_dns_name_to_wire_format`
    - `nm_sd_dns_name_is_valid`
    - `nm_sd_dns_name_normalize`
  - URL API:
    - `nm_sd_http_url_is_valid_https`
  - Test/helper API:
    - `nmtst_systemd_extract_first_word_all`

- **Dependencies / integration role**
  - Defines module-facing contract for callers in other NetworkManager components (and tests).

- **Risks**
  - No in-header ownership annotations; callers must know allocation/free semantics from implementation/comments.
  - Test-prefixed symbol in shared header may blur production-vs-test API boundaries.

- **Study notes**
  - Minimal interface surface; useful candidate for future shrink-wrapping if de-systemd effort proceeds.

