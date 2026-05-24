# Research: sources/graphics/mesa/subprojects/zerocopy-derive-0.8-rs.wrap

Source group: `group-021850-5d98fa5f73ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/subprojects/.gitignore`
- **Purpose:** Keep `subprojects/` clean while allowing only wrap metadata and patch payloads in VCS.
- **Key config:** `*` ignores everything; `!*.wrap`, `!packagefiles/**`, `!.gitignore` re-include Meson wrap definitions and packaged patches.
- **Dependencies/integration:** Works with Meson subproject resolution (`.wrap` + local patch assets).
- **Risks:** Accidental local unpacked sources are ignored (good for cleanliness, bad if debugging expects tracked generated content).
- **Study notes:** Confirms this tree is metadata-first; actual third-party code is fetched/extracted at configure time.

## FILE: `sources/graphics/mesa/subprojects/DirectX-Headers.wrap`
- **Purpose:** Vendor DirectX-Headers via Meson wrap.
- **Key config:** `[wrap-git]`, `url`, pinned `revision = v1.619.1`, shallow `depth = 1`, checkout directory `DirectX-Headers-1.0`.
- **Dependencies/integration:** Git dependency used by Mesa components needing DirectX headers (consumer targets not shown here).
- **Risks:** Tag pin may age; shallow clone can limit bisect/debug history.
- **Study notes:** Git-based wrap (not tarball/hash) relies on upstream tag immutability.

## FILE: `sources/graphics/mesa/subprojects/Vulkan-Profiles.wrap`
- **Purpose:** Pull Vulkan-Profiles from a pinned archive snapshot.
- **Key config:** `[wrap-file]`, commit-addressed zip URL, fixed `source_hash`, local `patch_directory = Vulkan-Profiles`.
- **Dependencies/integration:** Used as a vendored subproject with downstream patch overlay.
- **Risks:** Patch drift if upstream layout changes; hash/security is strong but patch maintenance cost exists.
- **Study notes:** Commit-SHA in URL gives reproducible source identity.

## FILE: `sources/graphics/mesa/subprojects/bitflags-2-rs.wrap`
- **Purpose:** Vendor Rust crate `bitflags` v2.9.1.
- **Key config:** Crates.io download URL, pinned `source_hash`, `patch_directory = bitflags-2-rs`.
- **Dependencies/integration:** Part of Mesa’s Rust crate vendoring chain through Meson.
- **Risks:** Patch dir implies local deltas from upstream crate; upgrade friction likely.
- **Study notes:** Pattern repeats across many `*-rs.wrap` files.

## FILE: `sources/graphics/mesa/subprojects/cfg-if-1-rs.wrap`
- **Purpose:** Vendor Rust crate `cfg-if` v1.0.0.
- **Key config:** Pinned tarball + hash; `patch_directory = cfg-if-1-rs`.
- **Dependencies/integration:** Build-time Rust dependency vendored via Meson.
- **Risks:** Very old crate version may lag ecosystem fixes.
- **Study notes:** Version is encoded in both `directory` and filename for traceability.

## FILE: `sources/graphics/mesa/subprojects/equivalent-1-rs.wrap`
- **Purpose:** Vendor Rust crate `equivalent` v1.0.1.
- **Key config:** Crates.io source, fixed hash, local patch directory.
- **Dependencies/integration:** Likely transitively required by map/set crates (consumers outside this snippet).
- **Risks:** Local patches can hide divergence from upstream semantics.
- **Study notes:** Standard reproducible wrap-file layout.

## FILE: `sources/graphics/mesa/subprojects/errno-0.3-rs.wrap`
- **Purpose:** Vendor Rust crate `errno` v0.3.12.
- **Key config:** Pinned source tarball/hash and `patch_directory`.
- **Dependencies/integration:** Supports low-level OS error handling in Rust-side code.
- **Risks:** Platform behavior can be sensitive; patched crate needs careful cross-platform validation.
- **Study notes:** Rust system crates are managed the same as C libs here (via Meson wraps).

## FILE: `sources/graphics/mesa/subprojects/expat.wrap`
- **Purpose:** Vendor C library `expat` v2.5.0.
- **Key config:** Source URL + hash, WrapDB patch URL/hash, `wrapdb_version = 2.5.0-3`, `[provide] expat = expat_dep`.
- **Dependencies/integration:** Exposes Meson dependency alias `expat_dep` to project builds.
- **Risks:** `source_url` extension (`.tar.xz`) vs `source_filename` (`.tar.bz2`) mismatch warrants validation; fallback mitigates availability.
- **Study notes:** WrapDB patch flow indicates Mesa relies on Meson-maintained adaptation patches.

## FILE: `sources/graphics/mesa/subprojects/hashbrown-0.14-rs.wrap`
- **Purpose:** Vendor Rust crate `hashbrown` v0.14.1.
- **Key config:** Crates.io pinned hash + local patch directory.
- **Dependencies/integration:** Core hash-map backend for Rust dependencies.
- **Risks:** Hash-map crates are performance-critical; local patch changes may affect perf/correctness.
- **Study notes:** Good candidate to inspect patch contents during upgrades.

## FILE: `sources/graphics/mesa/subprojects/indexmap-2-rs.wrap`
- **Purpose:** Vendor Rust crate `indexmap` v2.2.6.
- **Key config:** Pinned archive/hash and `patch_directory`.
- **Dependencies/integration:** Ordered-map dependency likely used by parser/codegen crates.
- **Risks:** API/version coupling with dependent crates can block bumping.
- **Study notes:** Part of a coherent Rust crate lock-set maintained manually in wraps.

## FILE: `sources/graphics/mesa/subprojects/libarchive.wrap`
- **Purpose:** Vendor `libarchive` v3.7.2.
- **Key config:** Source/fallback URLs, hash pinning, WrapDB patch metadata, `[provide] libarchive = libarchive_dep`.
- **Dependencies/integration:** Provides Meson dependency object for consumers needing archive handling.
- **Risks:** Archive parsing libraries are security-sensitive; stale versions increase exposure.
- **Study notes:** WrapDB version pin improves reproducibility across mirror outages.

## FILE: `sources/graphics/mesa/subprojects/libc-0.2-rs.wrap`
- **Purpose:** Vendor Rust crate `libc` v0.2.185.
- **Key config:** Crates.io URL, source hash, patch directory.
- **Dependencies/integration:** Fundamental Rust FFI/system ABI layer across many crates.
- **Risks:** ABI/platform changes are high-impact; patched variant should be tracked carefully.
- **Study notes:** This is a root crate in Rust dependency graphs; version alignment matters.

## FILE: `sources/graphics/mesa/subprojects/libdrm.wrap`
- **Purpose:** Vendor `libdrm` v2.4.133.
- **Key config:** Source URL/hash, fallback URL, `wrapdb_version`, `[provide] dependency_names = ...` for many DRM subdeps.
- **Dependencies/integration:** Central GPU userspace interface dependency; exposes multiple Meson dependency names.
- **Risks:** Kernel/userspace compatibility sensitivity; version pin must track Mesa driver requirements.
- **Study notes:** `dependency_names` list is key integration glue for per-driver Meson dependencies.

## FILE: `sources/graphics/mesa/subprojects/libva.wrap`
- **Purpose:** Vendor `libva` v2.22.0.
- **Key config:** GitHub release tarball with hash; `[provide] libva = libva_dep`.
- **Dependencies/integration:** Enables VA-API dependency resolution via Meson.
- **Risks:** No fallback URL defined; upstream availability outage can break fetches.
- **Study notes:** Simpler wrap than WrapDB-backed ones (no patch layer shown).

## FILE: `sources/graphics/mesa/subprojects/libxml2.wrap`
- **Purpose:** Vendor `libxml2` v2.11.6.
- **Key config:** Primary + fallback URLs, source hash, WrapDB patch URL/hash, `[provide] libxml-2.0 = libxml2_dep`.
- **Dependencies/integration:** Provides pkg-style dependency name mapping for Meson users.
- **Risks:** XML parser security/bugfix churn makes version currency important.
- **Study notes:** Uses canonical dependency name `libxml-2.0` for compatibility.

## FILE: `sources/graphics/mesa/subprojects/log-0.4-rs.wrap`
- **Purpose:** Vendor Rust crate `log` v0.4.27.
- **Key config:** Pinned crates.io source/hash; patch directory.
- **Dependencies/integration:** Shared logging facade for Rust components.
- **Risks:** Low functional risk, but patch divergence may affect macro behavior/features.
- **Study notes:** Common crate; patch necessity is worth reviewing.

## FILE: `sources/graphics/mesa/subprojects/lua.wrap`
- **Purpose:** Vendor Lua runtime v5.4.6.
- **Key config:** Source URL/hash, WrapDB patch metadata, `[provide]` aliases `lua-5.4` and `lua`.
- **Dependencies/integration:** Supplies Lua dependency targets for Meson consumers.
- **Risks:** Scripting runtimes can pull in ABI/config options; patch compatibility matters.
- **Study notes:** Dual provide aliases reduce downstream dependency-name ambiguity.

## FILE: `sources/graphics/mesa/subprojects/once_cell-1-rs.wrap`
- **Purpose:** Vendor Rust crate `once_cell` v1.8.0.
- **Key config:** Pinned source/hash, patch directory.
- **Dependencies/integration:** Initialization primitive used by other Rust crates.
- **Risks:** Old version pin may miss performance or soundness improvements.
- **Study notes:** Likely transitively required; explicit vendoring keeps builds offline-reproducible.

## FILE: `sources/graphics/mesa/subprojects/paste-1-rs.wrap`
- **Purpose:** Vendor Rust proc-macro crate `paste` v1.0.14.
- **Key config:** Crates.io source/hash; patch directory.
- **Dependencies/integration:** Macro composition helper for Rust code generation.
- **Risks:** Proc-macro crates are compiler-version sensitive.
- **Study notes:** Track with `syn`/`quote`/`proc-macro2` compatibility set.

## FILE: `sources/graphics/mesa/subprojects/perfetto.wrap`
- **Purpose:** Vendor Perfetto tracing framework from git.
- **Key config:** `[wrap-git]`, `url`, pinned `revision = v47.0`, shallow clone.
- **Dependencies/integration:** Optional tracing/profiling integration for Mesa tooling/runtime paths.
- **Risks:** Tag-pinned git fetch depends on upstream repo availability; depth=1 limits debug history.
- **Study notes:** Performance instrumentation dependency is explicitly vendored.

## FILE: `sources/graphics/mesa/subprojects/pest-2-rs.wrap`
- **Purpose:** Vendor Rust parsing crate `pest` v2.8.0.
- **Key config:** Pinned tarball/hash; patch directory.
- **Dependencies/integration:** Base crate for parser ecosystem used by `pest_*` companions.
- **Risks:** Parser toolchain versions must be synchronized across derive/meta crates.
- **Study notes:** One part of a tightly coupled pest quartet.

## FILE: `sources/graphics/mesa/subprojects/pest_derive-2-rs.wrap`
- **Purpose:** Vendor `pest_derive` v2.8.0.
- **Key config:** Pinned source/hash with local patch dir.
- **Dependencies/integration:** Derive macro layer for `pest`.
- **Risks:** Proc-macro/compiler compatibility; mismatched version with `pest` can break build.
- **Study notes:** Version-aligned with `pest`, `pest_generator`, `pest_meta`.

## FILE: `sources/graphics/mesa/subprojects/pest_generator-2-rs.wrap`
- **Purpose:** Vendor `pest_generator` v2.8.0.
- **Key config:** Crates.io + hash pin, patch dir.
- **Dependencies/integration:** Code generation backend used by `pest_derive`.
- **Risks:** Generated code changes across versions can affect parser semantics.
- **Study notes:** Keep quartet versions locked together during updates.

## FILE: `sources/graphics/mesa/subprojects/pest_meta-2-rs.wrap`
- **Purpose:** Vendor `pest_meta` v2.8.0.
- **Key config:** Pinned tarball/hash and patch dir.
- **Dependencies/integration:** Grammar parsing/meta layer supporting pest generation.
- **Risks:** Grammar interpretation bugs can surface at compile time in macros.
- **Study notes:** Another coupled component in pest stack.

## FILE: `sources/graphics/mesa/subprojects/proc-macro2-1-rs.wrap`
- **Purpose:** Vendor `proc-macro2` v1.0.86.
- **Key config:** Crates.io source/hash; patch directory.
- **Dependencies/integration:** Foundational proc-macro token API dependency.
- **Risks:** Tight compatibility matrix with `syn` and `quote`.
- **Study notes:** Core of Rust macro toolchain in this vendor set.

## FILE: `sources/graphics/mesa/subprojects/quote-1-rs.wrap`
- **Purpose:** Vendor `quote` v1.0.35.
- **Key config:** Pinned source/hash + patch dir.
- **Dependencies/integration:** Token-quoting layer for proc-macro generation.
- **Risks:** Drift against `syn/proc-macro2` can break macros subtly.
- **Study notes:** Should be upgraded with macro toolchain as a unit.

## FILE: `sources/graphics/mesa/subprojects/remain-0.2-rs.wrap`
- **Purpose:** Vendor `remain` v0.2.12.
- **Key config:** Crates.io URL/hash, patch directory.
- **Dependencies/integration:** Small derive/helper crate in Rust dependency graph.
- **Risks:** Less common crate; patch maintenance burden may be higher.
- **Study notes:** Check exact consumers to assess whether vendoring is still necessary.

## FILE: `sources/graphics/mesa/subprojects/roxmltree-0.20-rs.wrap`
- **Purpose:** Vendor XML tree crate `roxmltree` v0.20.0.
- **Key config:** Pinned source/hash; patch directory.
- **Dependencies/integration:** Likely complements XML parsing/config tasks in Rust components.
- **Risks:** XML handling correctness and malformed input behavior are sensitive.
- **Study notes:** May overlap functionally with C-side `libxml2`; consumer context needed.

## FILE: `sources/graphics/mesa/subprojects/rustc-hash-2-rs.wrap`
- **Purpose:** Vendor `rustc-hash` v2.1.1.
- **Key config:** Crates.io source/hash and patch dir.
- **Dependencies/integration:** Fast hashing utility used by Rust containers/algorithms.
- **Risks:** Performance-oriented hashing can affect DoS resilience tradeoffs.
- **Study notes:** Usually chosen for speed in trusted-input contexts.

## FILE: `sources/graphics/mesa/subprojects/rustix-1-rs.wrap`
- **Purpose:** Vendor `rustix` v1.1.4 with explicit local patch series.
- **Key config:** Pinned source/hash; `patch_directory`; `diff_files` includes ioctl wrappers and musl/non-`linux_raw_sys`/futex related patches.
- **Dependencies/integration:** OS syscall abstraction layer for Rust parts requiring low-level Linux interfaces.
- **Risks:** Custom syscall-level patches are high-risk across kernel/libc/platform variants.
- **Study notes:** This is one of the most customization-heavy Rust wraps; patch audit is important for upgrades.

## FILE: `sources/graphics/mesa/subprojects/syn-2-rs.wrap`
- **Purpose:** Vendor `syn` v2.0.87.
- **Key config:** Pinned tarball/hash and patch directory.
- **Dependencies/integration:** Rust syntax parsing backbone for proc-macro crates.
- **Risks:** Compiler/toolchain version coupling; can trigger broad macro breakage.
- **Study notes:** Upgrade in lockstep with `proc-macro2` and `quote`.

## FILE: `sources/graphics/mesa/subprojects/thiserror-2-rs.wrap`
- **Purpose:** Vendor `thiserror` v2.0.11.
- **Key config:** Crates.io source/hash; patch directory.
- **Dependencies/integration:** Ergonomic error derivation for Rust code.
- **Risks:** Depends on `thiserror-impl`; version mismatch breaks macro expansion.
- **Study notes:** Keep paired with matching impl crate.

## FILE: `sources/graphics/mesa/subprojects/thiserror-impl-2-rs.wrap`
- **Purpose:** Vendor `thiserror-impl` v2.0.11.
- **Key config:** Pinned source/hash and patch directory.
- **Dependencies/integration:** Proc-macro backend for `thiserror`.
- **Risks:** Proc-macro compatibility with `syn` ecosystem.
- **Study notes:** Version-aligned pair with `thiserror`.

## FILE: `sources/graphics/mesa/subprojects/ucd-trie-0.1-rs.wrap`
- **Purpose:** Vendor `ucd-trie` v0.1.6.
- **Key config:** Crates.io source/hash; patch directory.
- **Dependencies/integration:** Unicode data structure dependency (commonly via parser crates like pest).
- **Risks:** Unicode table crate updates may affect parsing/classification behavior.
- **Study notes:** Usually transitive, but pinned explicitly for reproducibility.

## FILE: `sources/graphics/mesa/subprojects/unicode-ident-1-rs.wrap`
- **Purpose:** Vendor `unicode-ident` v1.0.12.
- **Key config:** Pinned source/hash and patch directory.
- **Dependencies/integration:** Identifier classification for proc-macro parsing stack.
- **Risks:** Unicode version behavior changes can impact macro parsing edge cases.
- **Study notes:** Typically tied to `proc-macro2`/`syn` behavior.

## FILE: `sources/graphics/mesa/subprojects/wayland-protocols.wrap`
- **Purpose:** Vendor `wayland-protocols` v1.41.
- **Key config:** Release tarball URL/hash; `[provide] wayland-protocols = wayland_protocols`.
- **Dependencies/integration:** Protocol XML package for Wayland-related Mesa components.
- **Risks:** Protocol-version mismatch with compositor/client expectations.
- **Study notes:** Clean wrap without patch layer; direct upstream fetch.

## FILE: `sources/graphics/mesa/subprojects/windows-link-0.2-rs.wrap`
- **Purpose:** Vendor Rust crate `windows-link` v0.2.0.
- **Key config:** Pinned crates.io tarball/hash and patch dir.
- **Dependencies/integration:** Windows-target linking support for Rust crates.
- **Risks:** Cross-platform build matrix complexity; may be unused on Linux-only paths but still resolved.
- **Study notes:** Part of Windows Rust ecosystem dependencies.

## FILE: `sources/graphics/mesa/subprojects/windows-sys-0.6-rs.wrap`
- **Purpose:** Vendor Rust crate `windows-sys` v0.61.1.
- **Key config:** Crates.io source/hash; patch directory.
- **Dependencies/integration:** Windows API bindings used transitively by Rust crates.
- **Risks:** Large API surface; version skew can trigger compile issues on Windows builds.
- **Study notes:** Complements `windows-link` in target-specific dependency chain.

## FILE: `sources/graphics/mesa/subprojects/zerocopy-0.8-rs.wrap`
- **Purpose:** Vendor `zerocopy` v0.8.13 with explicit patch.
- **Key config:** Pinned source/hash; `patch_directory`; `diff_files` includes `work-around-Meson-limitation` patch.
- **Dependencies/integration:** Zero-copy data conversion crate for performance-sensitive Rust code.
- **Risks:** Zero-copy safety invariants are subtle; build-system workaround patch can affect maintainability.
- **Study notes:** Patch rationale indicates Meson-Rust integration constraints, not just crate logic changes.

## FILE: `sources/graphics/mesa/subprojects/zerocopy-derive-0.8-rs.wrap`
- **Purpose:** Vendor `zerocopy-derive` v0.8.13.
- **Key config:** Pinned source/hash and patch directory.
- **Dependencies/integration:** Proc-macro derive companion for `zerocopy`.
- **Risks:** Must stay version-matched with base `zerocopy`.
- **Study notes:** Another paired crate relationship to preserve during updates.

## FILE: `sources/graphics/mesa/subprojects/zlib.wrap`
- **Purpose:** Vendor `zlib` v1.3.1.
- **Key config:** Primary URL (`http://` fossils endpoint), fallback URL, hash pinning, WrapDB patch metadata, `[provide] zlib = zlib_dep`.
- **Dependencies/integration:** Provides core compression dependency for Meson consumers.
- **Risks:** Non-TLS primary source URL (mitigated by hash verification and HTTPS fallback); compression libs are security-sensitive.
- **Study notes:** WrapDB-backed with explicit fallback makes fetches more resilient.

