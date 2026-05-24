# Research: sources/base-system/networkmanager/docs/libnm/libnm-docs.xml

Source group: `group-003901-9edc81360c94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/networkmanager/docs/libnm/libnm-docs.xml](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/docs/libnm/libnm-docs.xml)
- **Purpose**: Primary DocBook entrypoint for the `libnm` reference manual (overview, usage guidance, API chapter structure, license text).
- **Important symbols/config**:
  - `<!ENTITY version SYSTEM "version.xml">` injects build-time version text.
  - `book id="index"` + large `xi:include` set defines full manual composition.
  - `imageobject` references `libnm.png` for architecture overview.
  - Includes extensive rationale for deprecated synchronous API behavior.
- **Dependencies**: DocBook 4.5 DTD, `version.xml`, many `xml/*.xml` include fragments, `libnm.png`, and external docs URLs.
- **Integration role**: `main_xml` consumed by gtk-doc in Meson; this is the central document graph for generated HTML docs.
- **Risks**:
  - Include-list drift (missing/renamed `xml/*.xml` files breaks doc build).
  - External links can rot.
  - Sync-API narrative may age relative to current implementation details.
- **Study notes**: Treat this as the map of libnm concepts: `NMClient`/devices/connections/settings flow, then drill into included per-type XML pages.

### FILE: [sources/base-system/networkmanager/docs/libnm/libnm.png](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/docs/libnm/libnm.png)
- **Purpose**: Raster diagram asset embedded in manual overview.
- **Important symbols/config**: PNG metadata indicates Inkscape-generated binary image.
- **Dependencies**: Referenced by `libnm-docs.xml` (`fileref="libnm.png"`) and Meson `html_assets`.
- **Integration role**: Shipped as a static HTML doc asset.
- **Risks**:
  - Raster quality/scaling limitations.
  - Potential divergence from `libnm.svg` source if one is updated without regenerating the other.
- **Study notes**: Prefer editing SVG source and re-exporting PNG to keep doc visuals consistent.

### FILE: [sources/base-system/networkmanager/docs/libnm/libnm.svg](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/docs/libnm/libnm.svg)
- **Purpose**: Editable source diagram of libnm object relationships and common API traversal paths.
- **Important symbols/config**:
  - Core objects labeled: `NMClient`, `NMRemoteSettings`, `NMRemoteConnection`, `NMActiveConnection`, `NMDevice` and subclasses (`NMDeviceWifi`, `NMDeviceEthernet`, etc.).
  - API call labels include `nm_client_get_devices()`, `nm_client_get_active_connections()`, `nm_active_connection_get_devices()`, `nm_client_activate_connection()`, and path-based lookup flow (`nm_active_connection_get_connection()` -> `nm_remote_settings_get_connection_by_path()`).
  - Inkscape-specific elements (`flowRoot`, markers like `Arrow1Lend`).
- **Dependencies**: Inkscape namespace/features and local font assumptions (Bitstream Vera Sans).
- **Integration role**: Canonical design artifact backing the PNG used in docs.
- **Risks**:
  - Legacy Inkscape constructs can render differently in non-Inkscape tooling.
  - Diagram terminology may lag API evolution.
- **Study notes**: Useful for mental model of config objects vs runtime objects and how activation links them.

### FILE: [sources/base-system/networkmanager/docs/libnm/meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/docs/libnm/meson.build)
- **Purpose**: Defines libnm documentation build pipeline using Meson + gtk-doc.
- **Important symbols/config**:
  - `private_headers` excluded from API scan.
  - `scan_args` includes `--rebuild-types`, `--rebuild-sections`, ignore-decorator regex, and ignored headers list.
  - `version_xml = configure_file(...)` generates `version.xml` from template.
  - `gnome.gtkdoc(...)` uses:
    - `main_xml: libnm-docs.xml`
    - include source dirs for core/client public+impl headers
    - `gobject_typesfile`, `scanobjs_args`, `fixxref_args`
    - `html_assets: 'libnm.png'`
    - `content_files: version_xml`
    - `install: true`
- **Dependencies**: Meson `gnome` module, gtk-doc toolchain, `libnm_dep`, and project vars (`libnm_name`, include dir vars, `nm_prefix`, `data_conf`).
- **Integration role**: Connects source headers + DocBook content into installable API HTML docs.
- **Risks**:
  - Stale `private_headers`/decorator regex can skew scan output.
  - `scanobjs_args` uses `g_type_init()` (legacy; may be no-op/compat concern depending on toolchain).
- **Study notes**: This file is the authoritative place to adjust what appears in generated API docs.

### FILE: [sources/base-system/networkmanager/docs/libnm/version.xml.in](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/docs/libnm/version.xml.in)
- **Purpose**: Minimal template for injected library version string.
- **Important symbols/config**: Single token `@VERSION@` substituted by Meson `configure_file`.
- **Dependencies**: `data_conf` must define `VERSION`.
- **Integration role**: Feeds `version.xml`, which is imported into `libnm-docs.xml` release text and examples.
- **Risks**: Misconfigured substitution leaves literal token in published docs.
- **Study notes**: Tiny but critical for version-correct output across the manual.

