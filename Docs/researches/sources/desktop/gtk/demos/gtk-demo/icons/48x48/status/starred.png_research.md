# Research: sources/desktop/gtk/demos/gtk-demo/icons/48x48/status/starred.png

Source group: `group-010390-7bcb94b09e18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/demos/gtk-demo/icons/48x48/status/starred.png`

- **Purpose**
  - Static bitmap icon asset for the GTK demo icon set; intended to represent a `starred` status/emblem.

- **Important symbols / configuration**
  - File type/encoding: PNG, `48x48`, `8-bit RGBA`, non-interlaced (from `file` metadata).
  - Size: `3376` bytes.
  - SHA-256: `fade3ec6b848f4ef21a74f33aa6a14801aaec308edbd89d6ded496cb4430c302`.
  - Registered in GTK resource manifest at [demo.gresource.xml](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/demos/gtk-demo/demo.gresource.xml:437) under prefix `/org/gtk/Demo4` (see [demo.gresource.xml](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/demos/gtk-demo/demo.gresource.xml:424)).

- **Dependencies**
  - Build-time: GLib/GTK resource compilation via `demo.gresource.xml`.
  - Runtime consumer path (name-based): [paintable_emblem.c](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/demos/gtk-demo/paintable_emblem.c:162) calls `demo_icon_new("folder", "starred")`, and [paintable_emblem.c](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/demos/gtk-demo/paintable_emblem.c:135) resolves `emblem_name` through `gtk_icon_theme_lookup_icon()`.

- **Integration role**
  - Acts as the emblem source for the “Paintable — Emblems” demo flow.
  - The demo composes base icon + emblem in `DemoIcon` snapshot logic (overlay behavior in [paintable_emblem.c](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/demos/gtk-demo/paintable_emblem.c:33)).

- **Risks**
  - Name-based lookup (`"starred"`) can be sensitive to icon-theme/resource-path setup; misregistration or naming mismatch may cause fallback/missing icon behavior.
  - Only a raster `48x48` asset is visible here; scaling to large display sizes may reduce sharpness versus symbolic/vector alternatives.

- **Study notes**
  - Verify where GTK demo configures icon theme resource paths to ensure this bundled `starred` asset is preferred/resolvable.
  - Compare behavior with nearby symbolic SVG assets in the same resource block for HiDPI consistency.

