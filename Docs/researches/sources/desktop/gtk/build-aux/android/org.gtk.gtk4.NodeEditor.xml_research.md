# Research: sources/desktop/gtk/build-aux/android/org.gtk.gtk4.NodeEditor.xml

Source group: `group-010368-397d55adbb20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/build-aux/android/org.gtk.Demo4.xml`

**Purpose**
- Android app packaging/build manifest (Pixiewood schema) for the GTK demo app (`gtk4-demo`).
- Defines app metadata source, generated icon pipeline, native dependencies, and Meson configure flags for an Android-targeted build.

**Important symbols / configuration**
- Root: `<app xmlns="https://sp1rit.arpa/pixiewood/">` indicates Pixiewood manifest format.
- Metadata include:
  - `<xi:include href="build://x86_64/demos/gtk-demo/org.gtk.Demo4.appdata.xml" .../>`
  - Pulls appdata from a build artifact path (not source tree directly).
- Style/icon generation:
  - `<theme name="gtk"/>`
  - Generated icon with:
    - foreground SVG: `src://demos/gtk-demo/data/scalable/apps/org.gtk.Demo4.svg`
    - monochrome SVG: `src://demos/gtk-demo/data/symbolic/apps/org.gtk.Demo4-symbolic.svg`
    - white background `#FFFFFF`
- Dependencies:
  - `glib` with `<patch>hack</patch>` (non-default handling)
  - `cairo`, `fontconfig`
- Build target/settings:
  - `<build target="gtk4-demo" java-sources="gdk/android/glue/java/">`
  - Configure options disable GStreamer and all tests/examples; enable demos.

**Dependencies and integration role**
- Integrates GTK demo into Android build pipeline using shared Android Java glue (`gdk/android/glue/java/`).
- Depends on generated appdata and demo icon assets from GTK demo directories.
- Fits as one of multiple per-app Android manifests under `build-aux/android/`.

**Risks / caveats**
- `build://x86_64/...` metadata source may be architecture/path-fragile if build layout changes.
- `glib` patch marked `hack` suggests technical debt or workaround risk.
- Media explicitly disabled (`-Dmedia-gstreamer=disabled`), so runtime feature expectations must match.
- Icon generation depends on exact asset paths; missing/moved SVGs will break packaging.

**Study notes**
- Compare with other Android manifests to identify which fields are standardized vs app-specific (`target`, icon paths, appdata include path).
- Trace how Pixiewood resolves `build://` and `src://` URIs to confirm reproducibility across build environments.
- Locate where `target="gtk4-demo"` is consumed to map manifest → Meson/Ninja install artifact flow.

---

## FILE: `sources/desktop/gtk/build-aux/android/org.gtk.gtk4.NodeEditor.xml`

**Purpose**
- Android app packaging/build manifest for GTK Node Editor demo (`gtk4-node-editor`).
- Mirrors the same Android build strategy as `org.gtk.Demo4.xml`, specialized for Node Editor assets and metadata.

**Important symbols / configuration**
- Root Pixiewood app manifest with XInclude-based metadata.
- Metadata include:
  - `build://x86_64/demos/node-editor/org.gtk.gtk4.NodeEditor.appdata.xml`
- Style/icon generation:
  - GTK theme
  - foreground SVG: `src://demos/node-editor/data/scalable/apps/org.gtk.gtk4.NodeEditor.svg`
  - monochrome SVG: `src://demos/node-editor/data/symbolic/apps/org.gtk.gtk4.NodeEditor-symbolic.svg`
  - background color `#FFFFFF`
- Dependencies identical to Demo4 manifest:
  - `glib` + `patch hack`, `cairo`, `fontconfig`
- Build:
  - `target="gtk4-node-editor"`
  - `java-sources="gdk/android/glue/java/"`
  - same configure options (demos on; tests/examples off; GStreamer off).

**Dependencies and integration role**
- Provides Android packaging entry for a specific demo binary while reusing common GTK Android glue and dependency set.
- Works as a per-app variant in a template-like pattern across Android demo manifests.

**Risks / caveats**
- Same fragility points as Demo4: build-path coupling (`build://x86_64`), asset path strictness, and `glib` workaround.
- `-Dbuild-demos=true` as a prerequisite means broader demo build state can affect this app’s availability.

**Study notes**
- Treat this file and `org.gtk.Demo4.xml` as a pair for deriving manifest conventions.
- Investigate whether duplicated configure blocks can drift over time; potential centralization opportunity if supported by build tooling.
- Confirm `gtk4-node-editor` target naming maps cleanly to produced Android package/artifacts.

