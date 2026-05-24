# Research: sources/base-system/kmod/libkmod/libkmod.pc.in

Source group: `group-003479-f436fc5101dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/kmod/libkmod/libkmod.h`

**Purpose**
- Public C API for `libkmod`: context management, module lookup/load/unload, config iteration, metadata introspection, and loaded-module state queries.
- Defines opaque types (`kmod_ctx`, `kmod_module`, `kmod_list`, `kmod_config_iter`) to keep internals hidden and ABI-stable.

**Important symbols/configuration**
- Context lifecycle: `kmod_new`, `kmod_ref`, `kmod_unref`.
- Resource/index lifecycle: `kmod_load_resources`, `kmod_unload_resources`, `kmod_validate_resources` with `enum kmod_resources`.
- Logging/user hooks: `kmod_set_log_fn`, `kmod_set_log_priority`, `kmod_set_userdata`.
- Lookup/creation APIs: `kmod_module_new_from_lookup`, `..._new_from_name_lookup`, `..._new_from_name`, `..._new_from_path`, `..._new_from_loaded`.
- Probe/insert/remove behavior flags: `enum kmod_insert`, `enum kmod_probe`, `enum kmod_remove`.
- Filtering/config access: `kmod_module_apply_filter` + config iterators (`kmod_config_get_*`, `kmod_config_iter_*`).
- Introspection APIs: dependency/softdep/weakdep, symbols/versions/info/sections, runtime state (`kmod_module_get_initstate`, size, refcnt, holders).
- Explicit deprecation marker: `kmod_module_get_filtered_blacklist` deprecated in favor of `kmod_module_apply_filter`.

**Dependencies**
- Standard headers: `fcntl.h`, `stdarg.h`, `stdbool.h`, `inttypes.h`.
- Kernel/userspace interfaces implied by docs: `/proc/modules`, `/sys/module`, module indexes/config files under module and modprobe paths.
- Callback execution path may call `system(3)` if no `run_install` callback provided.

**Integration role**
- Core contract consumed by kmod tools (e.g., modprobe-like behavior) and external consumers linking `-lkmod`.
- Documents expected ownership/refcounting rules and list/iterator traversal semantics used across the codebase.
- Establishes behavior compatibility points that must align with exported symbol versions.

**Risks**
- Memory/refcount misuse risk is high (many APIs return owned/borrowed lists/strings with different free paths).
- Security risk if setuid/setgid callers allow `system(3)` path via NULL `run_install`.
- Subtle behavior flags in `kmod_probe` can change outcomes (success vs stopped-by-policy vs hard failure).
- Config/resource staleness handling requires explicit reload/recreate logic (`kmod_validate_resources`).

**Study notes**
- Track ownership per API family (`*_free_list`, `kmod_module_unref_list`, strings owned by module/entry).
- Pay attention to cached vs non-cached data paths (deps cached; softdeps/weakdeps not cached).
- Note API “Since” tags for compatibility auditing against symbol map.

---

## FILE: `sources/base-system/kmod/libkmod/libkmod.pc.in`

**Purpose**
- `pkg-config` template for downstream build integration of `libkmod`.

**Important symbols/configuration**
- Substituted vars: `@prefix@`, `@libdir@`, `@includedir@`, `@VERSION@`.
- Link flags:
  - Public: `Libs: -L${libdir} -lkmod`
  - Private deps: `@libzstd_LIBS@ @liblzma_LIBS@ @zlib_LIBS@`
- Compile flags: `Cflags: -I${includedir}`.

**Dependencies**
- Build-time/autotools-style substitution pipeline.
- Optional/private compression libs exposed through `Libs.private`.

**Integration role**
- Primary metadata path for consumers using `pkg-config --cflags --libs libkmod`.
- Keeps transitive private link deps available for static linking scenarios.

**Risks**
- Mis-substituted paths/version break consumer builds.
- Missing/incorrect `Libs.private` can cause static-link failures or hidden ABI coupling issues.

**Study notes**
- Verify generated `libkmod.pc` in install artifacts for correct prefix relocation and private dep expansion.
- Cross-check with actual link requirements in build system when enabling/disabling compression backends.

---

## FILE: `sources/base-system/kmod/libkmod/libkmod.sym`

**Purpose**
- GNU ld version script defining exported symbols and ABI version namespaces for `libkmod`.

**Important symbols/configuration**
- Base namespace `LIBKMOD_5` exports core API and sets `local: *;` to hide everything else.
- Incremental ABI namespaces:
  - `LIBKMOD_6`: `kmod_module_apply_filter`
  - `LIBKMOD_22`: `kmod_get_dirname`
  - `LIBKMOD_30`: `kmod_module_new_from_name_lookup`
  - `LIBKMOD_33`: `kmod_config_get_weakdeps`, `kmod_module_get_weakdeps`
- Explicit policy comment: never modify existing sections; add new symbols in new sections.

**Dependencies**
- Linker symbol versioning support in toolchain/build system.
- Must stay synchronized with declarations/implementations in headers/sources.

**Integration role**
- Enforces ABI stability for dynamic linking and backward compatibility across releases.
- Couples API “Since” evolution to concrete exported symbol version tags.

**Risks**
- Export mismatch (declared but unversioned, or versioned but missing implementation) causes runtime/link failures.
- Editing existing version blocks can break downstream binaries expecting historical symbol versions.

**Study notes**
- For any new public API, add symbol in a new `LIBKMOD_x` block chained from latest.
- Audit deprecated APIs: still exported for ABI continuity unless intentionally removed in major bump.

