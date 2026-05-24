# Research: sources/multimedia/gstreamer/subprojects/packagefiles/libsoup-3.6.5/0001-soup-init-Use-libdl-instead-of-gmodule-in-soup2_is_l.patch

Source group: `group-025323-866d8c34d229`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/packagefiles/libsoup-3.6.5/0001-soup-init-Use-libdl-instead-of-gmodule-in-soup2_is_l.patch`

**Purpose**
- Reworks `libsoup/soup-init.c:soup2_is_loaded()` to use POSIX `libdl` (`dlopen`/`dlsym`/`dlclose`) instead of GLib `gmodule` for checking whether the legacy Soup2 symbol `soup_uri_new` is already loaded.

**Important symbols/configuration**
- Removed include: `#include <gmodule.h>`
- Added non-Windows include: `#include <dlfcn.h>`
- Function behavior:
  - On non-Windows: open process handle with `dlopen(NULL, RTLD_LAZY | RTLD_GLOBAL)`, probe `soup_uri_new` via `dlsym`, close with `dlclose`.
  - On Windows (`G_OS_WIN32`): check is skipped (explicit comment: PE/COFF lacks flat symbol namespace), returns default `FALSE`.

**Dependencies**
- Drops runtime use of GLib module loader API (`g_module_*`) in this path.
- Introduces direct dependency on dynamic loader symbols from `libdl` on non-Windows toolchains.

**Integration role**
- Affects early/init-time compatibility guard logic in libsoup initialization.
- Prepares build/link expectations for later Meson updates that add explicit `libdl` linkage.

**Risks**
- Link-time failures on platforms/toolchains that do not auto-link `libdl` (addressed by later patch `485.patch` second commit).
- Behavioral divergence on Windows: probe intentionally disabled, so any previous implicit detection on Windows is no longer attempted.

**Study notes**
- This change is tightly coupled to MR 475 and must be considered alongside build-system changes; code-level switch alone is incomplete for older Linux distros.

---

### `sources/multimedia/gstreamer/subprojects/packagefiles/libsoup-3.6.5/0002-Meson-Avoid-fallback-for-gio-unix-dependency-on-Wind.patch`

**Purpose**
- Prevents Meson from attempting a `glib` subproject fallback for `gio-unix-2.0` when building on Windows.

**Important symbols/configuration**
- `meson.build` change:
  - From unconditional fallback: `fallback: ['glib', 'libgiounix_dep']`
  - To conditional fallback: `fallback: (host_system != 'windows') ? ['glib', 'libgiounix_dep'] : []`
- `required: false` remains unchanged.

**Dependencies**
- `gio-unix-2.0` is UNIX-specific; this avoids invalid fallback resolution on Windows hosts.
- Keeps optional dependency semantics (`required: false`) while reducing incorrect subproject behavior.

**Integration role**
- Improves cross-platform Meson dependency resolution in the bundled libsoup packagefiles used by GStreamer’s subproject flow.

**Risks**
- Depends on `host_system` variable correctness in surrounding Meson file.
- Empty fallback on Windows means no subproject recovery path; expected, but must align with feature gating elsewhere.

**Study notes**
- This is a packaging/build robustness fix, not a runtime code-path change.

---

### `sources/multimedia/gstreamer/subprojects/packagefiles/libsoup-3.6.5/485.patch`

**Purpose**
- Two Meson fixes:
  1. Safer accumulation of `platform_deps` on Windows.
  2. Explicit non-Windows linkage to `libdl` to satisfy new `dlopen`/`dlsym`/`dlclose` usage introduced by patch 0001.

**Important symbols/configuration**
- Patch 1/2:
  - `platform_deps = [cc.find_library('ws2_32')]` -> `platform_deps += [cc.find_library('ws2_32')]`
- Patch 2/2:
  - Adds on non-Windows branch: `platform_deps += [cc.find_library('dl', required: false)]`
- Context guard: only inside `if not is_static_library`.

**Dependencies**
- Windows: continues using `ws2_32`.
- Non-Windows: attempts to locate/link `libdl` (optional lookup via `required: false`).

**Integration role**
- Completes integration of the `soup-init.c` libdl migration by ensuring linker inputs include `libdl` where needed.
- Reduces fragility of future `platform_deps` edits by using append semantics.

**Risks**
- `required: false` for `dl` can still permit builds that later fail at link stage if `dl*` symbols are unresolved and no alternative provider exists.
- Change is gated by `not is_static_library`; static builds may need separate handling depending on platform/toolchain behavior.

**Study notes**
- Commit message documents concrete failure on older Linux (Ubuntu 18.04), confirming this patch is a regression fix following commit `1296cbf9` and MR 475-related changes.

