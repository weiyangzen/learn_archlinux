# Research: sources/base-system/networkmanager/src/n-acd/meson.build

Source group: `group-004078-99f37d99e882`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/n-acd/.editorconfig`

**Purpose**
- Defines repository-local text and indentation rules for `n-acd`.

**Important symbols/configuration**
- `root = true`: stops EditorConfig lookup at this directory.
- Global (`[*]`): `lf`, UTF-8, final newline, trim trailing whitespace.
- C headers/sources (`*.{c,h}`): spaces with `indent_size = 8`.

**Dependencies**
- Editor support for `.editorconfig` (tooling/editor-side only).

**Integration role**
- Enforces consistent formatting in the vendored `n-acd` subtree, especially C style (8-space indent).

**Risks**
- 8-space indentation can conflict with contributor/editor defaults if EditorConfig is ignored.
- Automatic whitespace trimming may affect patches if contributors rely on manual formatting.

**Study notes**
- Treat as policy-only metadata; no runtime/build impact.

---

## FILE: `sources/base-system/networkmanager/src/n-acd/.gitmodules`

**Purpose**
- Declares git submodules used by `n-acd` for low-level utility libraries.

**Important symbols/configuration**
- Submodules:
  - `subprojects/c-list`
  - `subprojects/c-siphash`
  - `subprojects/c-rbtree`
  - `subprojects/c-stdaux`
- All sourced from `https://github.com/c-util/...`.

**Dependencies**
- Git submodule checkout/update workflow.
- External c-util component repos.

**Integration role**
- Supplies dependency source trees expected under `subprojects/` for Meson subproject builds.

**Risks**
- Missing/uninitialized submodules break dependency resolution at configure/build time.
- URL/revision drift can affect reproducibility if not pinned via commit state.
- Naming mismatch to watch: Meson references `libcstdaux-1` while `.gitmodules` lists `c-stdaux` path.

**Study notes**
- Verify how NetworkManager vendors/synchronizes these subprojects (possibly via wraps or renamed dirs).

---

## FILE: `sources/base-system/networkmanager/src/n-acd/AUTHORS`

**Purpose**
- Defines licensing terms and author/copyright attribution.

**Important symbols/configuration**
- Dual license statement:
  - Apache-2.0
  - LGPL-2.1-or-later
- Copyright range:
  - `2015-2019 Red Hat, Inc.`
- Named authors list.

**Dependencies**
- Legal/compliance dependency rather than code dependency.

**Integration role**
- Governs redistribution/compliance of this subtree inside NetworkManager packaging.

**Risks**
- Downstream consumers must respect dual-license conditions and ship required notices.

**Study notes**
- Keep aligned with README/license metadata to avoid compliance ambiguity.

---

## FILE: `sources/base-system/networkmanager/src/n-acd/NEWS.md`

**Purpose**
- Changelog for major releases (`1`, `2`) and behavioral/API deltas.

**Important symbols/configuration**
- v2 highlights:
  - Added `void`-returning destructor variants (e.g., `n_acd_freev()`).
  - Timer fallback from `CLOCK_BOOTTIME` to `CLOCK_MONOTONIC` when unavailable.
  - `c-sundry` dependency removed.
  - `transport` in `n_acd_new()` made mandatory.
  - Public API in-source docs added.
- v1: initial RFC-5227 implementation, stable ISO-C11 API, Linux-only, parallel probe scaling improvements, dual licensing.

**Dependencies**
- Kernel clock behavior (`CLOCK_BOOTTIME` availability) affects timer semantics.
- API consumers must adapt to mandatory `transport` config in v2.

**Integration role**
- Primary source of upgrade-impact clues for NM maintainers integrating n-acd versions.

**Risks**
- Silent clock fallback can alter suspend/resume timing expectations.
- API behavior changes (mandatory `transport`) can break older caller assumptions.

**Study notes**
- Cross-check NetworkManager call sites for explicit transport setting and destructor variant use.

---

## FILE: `sources/base-system/networkmanager/src/n-acd/README.md`

**Purpose**
- High-level project overview, requirements, build instructions, and upstream links.

**Important symbols/configuration**
- Scope: RFC-5227 IPv4 Address Conflict Detection library.
- Platform: Linux-only; relies on recent kernel behavior.
- Runtime requirements: `Linux >= 3.19`, `libc` (`glibc >= 2.16` example).
- Build requirements: `meson >= 0.41`, `pkg-config >= 0.29`.
- Build flow: `meson setup`, `ninja`, `meson test`, `ninja install`.
- License summary: `Apache-2.0 OR LGPL-2.1-or-later`.

**Dependencies**
- Linux kernel/network stack behavior.
- Meson/Ninja toolchain for building/testing.

**Integration role**
- Baseline operational context for maintainers working on vendored copy in NM.

**Risks**
- Stated minimum versions may differ from distro/NetworkManager build matrix if not validated.
- “Linux-only” constraint limits portability assumptions.

**Study notes**
- Treat README as orientation; authoritative build wiring is in `meson.build` and `src/` Meson files.

---

## FILE: `sources/base-system/networkmanager/src/n-acd/meson.build`

**Purpose**
- Top-level Meson configuration for building `n-acd` (version `2`).

**Important symbols/configuration**
- `project('n-acd', 'c', version: '2', default_options: ['c_std=c11'])`.
- Adds `-D_GNU_SOURCE` globally for C.
- Imports `pkgconfig` module.
- Declares subprojects:
  - `c-list`
  - `c-rbtree`
  - `c-siphash`
  - `libcstdaux-1`
- Extracts dependency objects via `get_variable(...)`:
  - `libclist_dep`, `libcrbtree_dep`, `libcsiphash_dep`, `libcstdaux_dep`.
- Delegates build details to `subdir('src')`.

**Dependencies**
- Meson subproject mechanism and availability of the above subprojects.
- C11-capable compiler; GNU feature macros expected by source.

**Integration role**
- Central dependency and compiler-feature orchestration point before source-level targets are defined.

**Risks**
- Subproject naming/path mismatches can fail configure stage.
- Global `_GNU_SOURCE` may alter libc feature visibility and behavior; callers should expect GNU extensions.
- `license: 'Apache'` in Meson metadata is less specific than dual-license docs; potential metadata inconsistency.

**Study notes**
- Next inspection target: `src/meson.build` for actual target/library outputs and how `dep_*` objects are consumed.

