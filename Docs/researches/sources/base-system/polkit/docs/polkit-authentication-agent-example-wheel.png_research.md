# Research: sources/base-system/polkit/docs/polkit-authentication-agent-example-wheel.png

Source group: `group-004330-f0d075255373`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/polkit/docs/PORTING-GUIDE`
- **Purpose:** Draft migration checklist from legacy PolicyKit (`0.x`) APIs/tools to `polkit1`.
- **Important symbols/configuration:**  
  - Package/API shifts: `polkit-dbus`/`polkit-grant` → `polkit-gobject-1 >= 0.91`.  
  - Policy dir change: `$datadir/PolicyKit/policy` → `$datadir/polkit-1/actions`.  
  - Key API renames: `PolKitContext`→`PolkitAuthority`, `PolKitCaller`→`PolkitSubject`, `PolKitError`→`GError`, `polkit_bool_t`→`gboolean`, `polkit_context_is_caller_authorized()`→`polkit_authority_check_authorization_sync()`.
- **Dependencies:** GLib/GObject types, D-Bus helpers, `/proc/<pid>/cmdline`, ConsoleKit references, polkitd diagnostics.
- **Integration role:** Historical developer-facing porting reference; explains why older code/policy layouts fail under polkit1.
- **Risks:** Marked **DRAFT** and tied to very old version (`0.91`); includes obsolete assumptions and old cgit line links likely to drift.
- **Study notes:** Treat as historical context, then verify each mapping against current headers/docs before using in active code changes.

## `sources/base-system/polkit/docs/TODO`
- **Purpose:** Internal backlog for pre-1.0 hardening and GNOME auth agent UX.
- **Important symbols/configuration:** Mentions unstable-API guard macro style (`I_KNOW_THIS_API_IS_SUBJECT_TO_CHANGE_ETC`), MT-safety, and backend name-owner-change watching.
- **Dependencies:** Backend authority/server internals and GNOME authentication agent behavior.
- **Integration role:** Captures project priorities/technical debt at the time.
- **Risks:** Time-stale planning artifact; many items may already be resolved or superseded.
- **Study notes:** Useful for understanding historical pain points (thread safety, D-Bus watch strategy, agent UX), not for current status.

## `sources/base-system/polkit/docs/extensiondir.xml.in`
- **Purpose:** Template for documentation text exposing extension install directory.
- **Important symbols/configuration:** Single tokenized path: `@libdir@/polkit-1/extensions`.
- **Dependencies:** Meson `configure_file()` substitution of `@libdir@`.
- **Integration role:** Injected into generated docs (likely gtk-doc content files).
- **Risks:** Wrong `libdir` substitution can misdocument runtime extension location on multiarch systems.
- **Study notes:** Confirm rendered output in build artifacts, not just template source.

## `sources/base-system/polkit/docs/meson.build`
- **Purpose:** Docs build orchestration for man pages and gtk-doc output.
- **Important symbols/configuration:**  
  - `pk_api_docpath = pk_prefix / gnome.gtkdoc_html_dir(pk_api_name)`  
  - Feature flags: `get_option('man')`, `get_option('gtk_doc')`  
  - Template generation via `configure_file()` for `extensiondir.xml.in` and `version.xml.in`.
- **Dependencies:** Meson, GNOME Meson module (`gnome.gtkdoc_html_dir`), global vars (`pk_prefix`, `pk_libdir`, `pk_version`, `content_files`, `pk_api_name`).
- **Integration role:** Entry point for building/installing docs subtrees (`man`, `polkit`) conditionally.
- **Risks:** If options disabled, docs/man silently absent; relies on externally defined variables in parent Meson context.
- **Study notes:** Trace where `content_files` and `pk_*` variables are declared to understand full doc pipeline.

## `sources/base-system/polkit/docs/polkit-1-diagrams.svg`
- **Purpose:** Editable source diagram(s) for polkit architecture/auth flow.
- **Important symbols/configuration:**  
  - Inkscape-authored SVG with many `marker`, `linearGradient`, `radialGradient` defs.  
  - Visible labels include `Authentication Agent`, `Subject`, `org.freedesktop.PolicyKit1`, `Mechanism`, `System Message Bus`, `polkitd(8)`, policy/rules paths.
- **Dependencies:** SVG rendering tooling; Inkscape metadata/version; downstream PNG export workflow.
- **Integration role:** Canonical diagram source from which raster assets are exported for docs.
- **Risks:** Very large XML/ID-heavy file is hard to diff/review; exported filename paths embed local dev paths.
- **Study notes:** Prefer editing this file (not PNGs) for semantic diagram updates.

## `sources/base-system/polkit/docs/polkit-architecture.png`
- **Purpose:** Rasterized architecture diagram for documentation consumption.
- **Important symbols/configuration:** PNG, dimensions from IHDR are `600x516`; Inkscape metadata present in binary stream.
- **Dependencies:** Produced from drawing tools (likely exported from SVG source).
- **Integration role:** Ready-to-embed static image in docs where SVG may not be used.
- **Risks:** Binary asset is opaque in code review; can drift from SVG source if not regenerated consistently.
- **Study notes:** Treat as generated artifact; verify source-of-truth relationship with `polkit-1-diagrams.svg`.

## `sources/base-system/polkit/docs/polkit-authentication-agent-example-wheel.png`
- **Purpose:** Raster screenshot/example of authentication agent (wheel variant).
- **Important symbols/configuration:** PNG `600x428`; metadata says created with GIMP.
- **Dependencies:** GIMP/export pipeline; whichever doc page references this image.
- **Integration role:** UI example asset for docs/tutorial text.
- **Risks:** Binary-only changes are hard to audit; style/UX may become stale versus current agent implementation.
- **Study notes:** Keep paired with textual explanation/version context so readers know it is illustrative.

## `sources/base-system/polkit/docs/polkit-authentication-agent-example.png`
- **Purpose:** Raster screenshot/example of authentication agent (standard variant).
- **Important symbols/configuration:** PNG `600x360`; metadata indicates GIMP-created.
- **Dependencies:** Same doc asset pipeline as other PNG examples.
- **Integration role:** Visual reference in docs for auth prompt behavior/look.
- **Risks:** Potential mismatch with live UI over time; no semantic diffability.
- **Study notes:** If UI changes, regenerate all related examples together for consistency.

## `sources/base-system/polkit/docs/version.xml.in`
- **Purpose:** Minimal template exposing package/version string in generated docs.
- **Important symbols/configuration:** Single token `@VERSION@`.
- **Dependencies:** Meson substitution using `pk_version`.
- **Integration role:** Injected into docs to keep visible version aligned with build.
- **Risks:** If template substitution path breaks, docs may show literal token or stale version.
- **Study notes:** Confirm rendered file in build output and references inside gtk-doc pages.

