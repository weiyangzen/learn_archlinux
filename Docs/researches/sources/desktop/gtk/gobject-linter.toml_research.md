# Research: sources/desktop/gtk/gobject-linter.toml

Source group: `group-010364-041fa28e02ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/NEWS`

- **Purpose:** Canonical release/change history for GTK (from 4.0.x through 4.23.x), including features, fixes, deprecations, backend shifts, and dependency bumps.
- **Important symbols/configuration:** Frequent references to runtime/debug env flags (`GSK_RENDERER`, `GDK_DEBUG`, `GDK_DISABLE`, `GSK_GPU_DISABLE`, `GTK_IM_MODULE`, etc.), protocol/version switches (Wayland text/session/color protocols), and release-level API/deprecation notes.
- **Dependencies:** Tracks evolving requirements (e.g., GLib/Pango/Cairo/Meson/Wayland/Vulkan/GStreamer shifts) and platform/backend expectations.
- **Integration role:** Acts as migration and risk map for packagers, downstream app maintainers, CI maintainers, and developers validating behavior across GTK versions.
- **Risks:**  
  - Very high churn areas: rendering (NGL/Vulkan/offload/color-state), Wayland protocol behavior, SVG/icon pipeline.  
  - Env-var and protocol behavior changed repeatedly; stale assumptions can cause regressions.  
  - Some features were introduced, reverted, then reintroduced (e.g., session save/restore), so version pinning matters.
- **Study notes:** For compatibility research, cluster by themes (renderer, SVG/icon, backend protocols, accessibility, deprecations) rather than reading linearly.

---

## FILE: `sources/desktop/gtk/README.md`

- **Purpose:** Project overview and contributor/operator entry point (what GTK is, where to get docs/code, build/test/install workflow, bug reporting expectations).
- **Important symbols/configuration:** Build commands (`meson setup`, `meson compile`, `meson test`, `meson install`), branch naming convention (`main`, `gtk-4-10` style stable branches), official URLs, nightly Flatpak instructions.
- **Dependencies:** High-level prerequisites (C11 compiler, Python3, Meson, Ninja, GLib stack, Cairo/Pango/Graphene/Epoxy/XKB; extra Wayland/X11 deps by backend).
- **Integration role:** Human-facing contract for developers and distro builders; aligns local workflow with upstream expectations.
- **Risks:** Dependency list is intentionally broad/high-level; exact minimums and option behavior live in Meson files, not here.
- **Study notes:** Treat README as orientation; use `meson.build`/`meson.options` for authoritative build matrix.

---

## FILE: `sources/desktop/gtk/gobject-linter.toml`

- **Purpose:** Central policy for `gobject-linter` static checks across GTK.
- **Important symbols/configuration:**  
  - Global strictness: `default_level = "error"`, `min_glib_version = "2.84"`, `msvc_compatible = true`.  
  - Rule-specific overrides (escalations, ignores, legacy styles).  
  - Custom error-propagation function list for leak analysis.
- **Dependencies:** Coupled to project layout via glob patterns and to linter rule semantics/version behavior.
- **Integration role:** CI quality gate; enforces conventions while carving out explicit exceptions for generated/private/external/test code.
- **Risks:**  
  - Broad ignore globs can hide real issues if scope creeps.  
  - “Legacy/ignore” settings reduce noise but may defer cleanup debt.
- **Study notes:** Review exception lists first when auditing code-quality gaps; they define the effective lint perimeter.

---

## FILE: `sources/desktop/gtk/gtk.doap`

- **Purpose:** Machine-readable project metadata (DOAP/RDF) for GNOME ecosystem indexing.
- **Important symbols/configuration:** Name/description, homepage/download/bug tracker/forum, Git repository URLs, maintainers (with email + GNOME userid), LGPL license reference.
- **Dependencies:** Consumed by external tooling/portals rather than build pipeline.
- **Integration role:** Discovery/metadata surface for project catalogs and infrastructure.
- **Risks:** Metadata drift (URLs, maintainers, contact points) can cause stale ecosystem records.
- **Study notes:** Use as identity metadata only; not authoritative for build/runtime behavior.

---

## FILE: `sources/desktop/gtk/gtk.supp`

- **Purpose:** Valgrind suppression rules for known/accepted leaks and memory diagnostics noise.
- **Important symbols/configuration:** Named suppression blocks for GTK/GIO modules, graphics drivers (Mesa/i965/radeonsi), Epoxy, Fontconfig, Pango, GLib init/quarks, threading TLS allocations.
- **Dependencies:** Strongly tied to specific library internals, symbol names, and distro driver paths (`/usr/lib*/dri/...`).
- **Integration role:** Keeps Valgrind-based test runs actionable by filtering known false positives or intentional one-time allocations.
- **Risks:**  
  - Over-broad suppressions (`obj:*`, wildcard stacks) can mask genuine regressions.  
  - Driver/library evolution can invalidate suppression signatures.
- **Study notes:** When investigating a leak, temporarily narrow relevant suppressions to verify signal vs suppression artifact.

---

## FILE: `sources/desktop/gtk/lsan.supp`

- **Purpose:** LeakSanitizer suppression list for recurring known leaks/noise.
- **Important symbols/configuration:** `leak:` entries for GLib quarks, xdg-mime, font/render libs, Mesa/EGL drivers, librsvg, xkbcommon, and test helper (`diffreg`).
- **Dependencies:** Depends on symbol/object naming from sanitizer reports.
- **Integration role:** Stabilizes sanitizer CI by suppressing non-actionable baseline leaks.
- **Risks:** Coarse suppressions (library-level) may hide real leaks introduced in those libraries’ call paths.
- **Study notes:** Keep this minimal; periodically revalidate each suppression against current toolchains.

---

## FILE: `sources/desktop/gtk/make-pot`

- **Purpose:** Convenience script to generate translation template (`po/gtk40.pot`) without full autogen workflow.
- **Important symbols/configuration:** Environment-overridable knobs (`XGETTEXT`, `top_srcdir`, `srcdir`, `GETTEXT_PACKAGE`, `XGETTEXT_KEYWORDS`), curated gettext keyword/format-flag set, bug-report URL embedding.
- **Dependencies:** Requires `xgettext` and `po/POTFILES.in`; assumes GTK checkout layout.
- **Integration role:** Translation tooling bridge (explicitly references use by localization tooling such as Damned Lies).
- **Risks:** Shell chaining at end (`&& ... || (...)`) is compact and easy to misread; changes can accidentally alter pot-generation/move behavior.
- **Study notes:** If localization extraction changes, update keywords/flags here in sync with `po/Makefile.in.in` intent.

---

## FILE: `sources/desktop/gtk/meson.build`

- **Purpose:** Primary build orchestration for GTK 4.23.1 (project config, dependency resolution, feature detection, platform backend gating, subdirs, pkg-config outputs, install/post-install).
- **Important symbols/configuration:**  
  - Version/ABI math: `gtk_version`, `gtk_interface_age`, `gtk_library_version`, `gtk_api_version`.  
  - Dependency minimums (GLib 2.84, Pango 1.57, Cairo 1.18.2, Wayland protocols 1.48, Vulkan 1.3, GStreamer 1.24, GI 1.84, etc.).  
  - Platform-conditioned backend enablement (X11/Wayland/macOS/win32/android).  
  - Compile-time policy macros (`GLIB_VERSION_*`, `PANGO_VERSION_*`, debug/assert/cast-check flags).  
  - Feature probes (`HAVE_*` config defines) and optional components (sysprof, colord, tracker, accesskit, cloudproviders).
- **Dependencies:** Extensive system + optional deps, plus Meson modules/subdirs (`gdk`, `gsk`, `gtk`, tools, docs, tests, demos, examples).
- **Integration role:** Authoritative source for what gets built on each platform/profile and how binary/package metadata is emitted (`gtk4.pc` + backend-specific pkg-config files).
- **Risks:**  
  - Backend options affect ABI without soname change (also called out in options file).  
  - Large conditional matrix can create platform-specific build/test blind spots.  
  - Dependency fallback and feature auto-detection can produce non-obvious build variance across environments.
- **Study notes:** For packaging/reproducibility, capture full Meson option set plus detected dependency versions from summary output.

---

## FILE: `sources/desktop/gtk/meson.options`

- **Purpose:** User/distro-facing Meson option surface for backend selection, optional features, docs/introspection, demos/tests/examples, and profile mode.
- **Important symbols/configuration:**  
  - Backend booleans: `x11-backend`, `wayland-backend`, `broadway-backend`, `win32-backend`, `macos-backend`, `android-backend`.  
  - Feature toggles: `vulkan`, `media-gstreamer`, `print-cpdb`, `print-cups`, `sysprof`, `tracker`, `colord`, `f16c`, `accesskit`, `android-runtime`, `introspection`.  
  - Build artifacts: `documentation`, `screenshots`, `man-pages`, `build-demos`, `build-testsuite`, `build-tests`, `build-examples`, `profile`.
- **Dependencies:** Options map directly to conditional dependency requirements in `meson.build`.
- **Integration role:** Primary control plane for distro builds/CI variants and feature footprint decisions.
- **Risks:** Non-default backend combinations can change exported backend API surface while keeping same soname; downstream compatibility expectations can break.
- **Study notes:** Treat this file and `meson.build` as a pair: options define intent, `meson.build` defines effective behavior per host platform.

