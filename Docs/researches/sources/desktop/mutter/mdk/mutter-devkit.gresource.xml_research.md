# Research: sources/desktop/mutter/mdk/mutter-devkit.gresource.xml

Source group: `group-011574-d50fdc9b8c97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/mdk/mdk-touch.c`
- **Purpose:** Implements `MdkTouch` (a `MdkDevice` subclass) that translates touch lifecycle events (`down/motion/up`) into libei touch events.
- **Important symbols/configuration:** `struct _MdkTouch` (`slots`, `regions`), `mdk_touch_constructed`, `mdk_touch_release_all`, `mdk_touch_notify_down/motion/up`; uses slot-indexed `GHashTable` for active `ei_touch*`.
- **Dependencies:** GLib/GObject, libei (`ei_device_*`, `ei_touch_*`), `mdk-input-regions` + `mdk-stream` transform path.
- **Integration role:** Per-device touch adapter in the MDK input pipeline; maps stream coordinates into processed regions, emits framed libei events.
- **Risks:**  
  - Repeated `down` on an existing slot replaces hash value without explicit unref of old `ei_touch` (possible leak/semantic mismatch).  
  - `ei_device_frame` is emitted per event (including per-slot in `release_all`), which may be noisier than batching.  
  - Transform failure drops events; expected, but may complicate debugging stuck/ghost interactions across components.
- **Study notes:** Verify upstream caller guarantees slot ordering (`down` before `motion/up`) and whether duplicate slot-down is prevented.

## `sources/desktop/mutter/mdk/mdk-touch.h`
- **Purpose:** Public API for `MdkTouch`.
- **Important symbols/configuration:** `MDK_TYPE_TOUCH`, `G_DECLARE_FINAL_TYPE`, constructors and notify/release methods.
- **Dependencies:** `mdk-device.h`, `mdk-types.h`, forward use of `MdkStream`, `MdkSeat`, `ei_device`.
- **Integration role:** Interface boundary consumed by seat/input orchestration code.
- **Risks:** API exposes lifecycle-sensitive calls without documented ordering contracts.
- **Study notes:** Cross-check usage sites for expected call sequence and shutdown behavior (`release_all` on teardown).

## `sources/desktop/mutter/mdk/mdk-types.h`
- **Purpose:** Central forward-declaration header to reduce include coupling.
- **Important symbols/configuration:** Opaque typedefs for core MDK objects (`MdkContext`, `MdkSeat`, `MdkTouch`, etc.) and `MdkLauncherType`.
- **Dependencies:** None (intentionally lightweight).
- **Integration role:** Shared type glue across MDK headers.
- **Risks:** Minimal; only risk is drift if real type names change without updating this list.
- **Study notes:** Useful map of major subsystem objects before deep-reading implementations.

## `sources/desktop/mutter/mdk/mdk-viewer.css`
- **Purpose:** CSS rule setting `picture.monitor { opacity: 1.0; }`.
- **Important symbols/configuration:** Single selector/property.
- **Dependencies:** GTK CSS/resource loading path (not shown here).
- **Integration role:** UI styling override for monitor picture visibility.
- **Risks:** File may be inactive if not included in resources/theme load chain.
- **Study notes:** Confirm whether this CSS is actually referenced (resource XML here includes `mdk-devkit.css`, not this file).

## `sources/desktop/mutter/mdk/mdk-window.c`
- **Purpose:** Implements `MdkWindow` (`GtkApplicationWindow` subclass) with `MdkContext` binding and system-shortcut inhibition sync.
- **Important symbols/configuration:**  
  - Property: `context` (`G_PARAM_CONSTRUCT_ONLY`, object type `MDK_TYPE_CONTEXT`).  
  - Private fields: `context`, `is_system_shortcuts_inhibited`.  
  - Logic: `sync_system_shortcut_inhibitation()`, `on_show`, `on_inhibit_system_shortcuts_changed`, `mdk_window_set_monitor`.
- **Dependencies:** GTK4/GDK, `mdk-context` property `inhibit-system-shortcuts`, `MdkMonitor` widget.
- **Integration role:** Top-level display window wrapper that hosts a monitor widget and keeps compositor-level shortcut policy aligned with context state.
- **Risks:**  
  - Signal connection to `priv->context` uses `g_signal_connect` with raw `window` data; no explicit disconnect in `dispose`.  
  - `priv->context` assignment does not take/ref-count ownership explicitly in setter; lifetime assumptions must hold externally.  
  - `mdk_window_set_monitor` creates a new property binding each call; repeated monitor replacement could leave stale bindings.
- **Study notes:** Check caller lifecycle guarantees for `MdkContext` vs `MdkWindow`, and whether monitor is ever swapped more than once.

## `sources/desktop/mutter/mdk/mdk-window.h`
- **Purpose:** Public declaration of `MdkWindow`.
- **Important symbols/configuration:** `G_DECLARE_DERIVABLE_TYPE`, `MdkWindowClass`, `mdk_window_get_context`, `mdk_window_set_monitor`.
- **Dependencies:** GTK and MDK forward types.
- **Integration role:** API used by higher-level UI assembly (`main-window`/app bootstrap code).
- **Risks:** Derivable type exposes subclassing surface; behavior contracts (especially context/signal lifecycle) are not documented here.
- **Study notes:** Match with `.ui` template and constructor call sites to confirm property provisioning.

## `sources/desktop/mutter/mdk/mdk-window.ui`
- **Purpose:** GTK template for `MdkWindow`.
- **Important symbols/configuration:** `<template class="MdkWindow" parent="GtkApplicationWindow">`, default `resizable=false`.
- **Dependencies:** Loaded via resource path `/ui/mdk-window.ui`.
- **Integration role:** Base window geometry policy before runtime monitor binding potentially toggles `resizable`.
- **Risks:** Template is minimal; any future widget IDs/signals must stay synchronized with class template init/dispose.
- **Study notes:** Interaction with `mdk_window_set_monitor` binding is intentional: static default + dynamic override.

## `sources/desktop/mutter/mdk/meson.build`
- **Purpose:** Build definition for `mutter-devkit` executable and generated sources/resources.
- **Important symbols/configuration:**  
  - `mdk_sources` list (core MDK files).  
  - `mdk_c_args` includes `-DG_LOG_DOMAIN="mdk"`.  
  - `gnome.compile_resources` for `mutter-devkit.gresource.xml`.  
  - Multiple `gnome.gdbus_codegen` targets for RemoteDesktop/ScreenCast/Devkit XML.  
  - Executable dependencies include GTK4, libadwaita, libpipewire, libei, xkbcommon, etc.
- **Dependencies:** Meson + GNOME modules + DBus XML interfaces from `dbus_interfaces_dir`.
- **Integration role:** Central assembly point combining UI resources, DBus stubs, and MDK runtime code.
- **Risks:** `mdk-main.c` appears both in `mdk_sources` and explicitly in executable `sources`; confirm whether Meson de-duplicates to avoid duplicate compilation ambiguity.
- **Study notes:** Good entry point for understanding subsystem boundaries via source list and external libs.

## `sources/desktop/mutter/mdk/mutter-devkit.gresource.xml`
- **Purpose:** Declares compiled GTK resource bundle under `/ui`.
- **Important symbols/configuration:** Includes multiple `.ui` templates and `mdk-devkit.css`; uses `xml-stripblanks` preprocessing on UI files.
- **Dependencies:** GNOME resource compiler invoked from Meson.
- **Integration role:** Runtime resource lookup backbone for template loading (`gtk_widget_class_set_template_from_resource`).
- **Risks:** Missing or mismatched resource paths break UI construction at runtime; any renamed UI/CSS must be updated here.
- **Study notes:** Compare this manifest with actual CSS/UI files to detect dead assets or omissions (e.g., `mdk-viewer.css` not listed here).

