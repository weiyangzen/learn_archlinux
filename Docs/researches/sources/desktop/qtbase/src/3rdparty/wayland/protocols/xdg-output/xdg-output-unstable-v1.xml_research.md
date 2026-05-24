# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/xdg-output/xdg-output-unstable-v1.xml

Source group: `group-014076-6a64216160bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `REUSE.toml`
**Purpose**
Defines SPDX/REUSE metadata for this third-party protocol directory so license scanners can map legal info to the protocol XML.

**Important symbols/configuration**
- `version = 1`: REUSE spec format version for this file.
- `[[annotations]]` with:
  - `path = "xdg-output-unstable-v1.xml"`
  - `precedence = "closest"`: this annotation should win at nearest scope.
  - `SPDX-FileCopyrightText = "Copyright 2017 Red Hat Inc."`
  - `SPDX-License-Identifier = "MIT"`

**Dependencies**
- Depends on REUSE/SPDX tooling conventions.
- Targets `xdg-output-unstable-v1.xml` specifically.

**Integration role**
- Compliance glue between vendored Wayland protocol source and Qt’s licensing pipeline.

**Risks**
- If path or SPDX fields drift from actual files, automated attribution/compliance reports can become incorrect.

**Study notes**
- This file is metadata only; no runtime effect on Wayland behavior.

---

## `qt_attribution.json`
**Purpose**
Qt third-party attribution manifest entry for the XDG Output protocol.

**Important symbols/configuration**
- `Id`: `wayland-xdg-output-protocol`
- `QDocModule`: `qtwaylandcompositor`
- `QtUsage`: used in Qt Wayland Compositor API and platform plugin.
- `Files`: `xdg-output-unstable-v1.xml`
- `Version`: `unstable v1, version 3`
- `DownloadLocation`: pinned upstream protocol URL (`wayland-protocols` 1.18 path).
- License fields:
  - `LicenseId`: `MIT`
  - `LicenseFile`: `../MIT_LICENSE.txt`
  - Copyright text.

**Dependencies**
- Qt’s attribution/reporting tooling that reads `qt_attribution.json`.
- Local license file path must remain valid.

**Integration role**
- Connects vendored protocol artifact to documentation, legal disclosure, and module ownership (`qtwaylandcompositor`).

**Risks**
- Version/source URL can become stale versus actual vendored XML.
- Mismatch between `Files` and repository layout breaks attribution accuracy.

**Study notes**
- Good checkpoint file when auditing third-party provenance across Qt modules.

---

## `xdg-output-unstable-v1.xml`
**Purpose**
Wayland protocol spec (`xdg_output_unstable_v1`) for describing logical output geometry and metadata in desktop compositor space, beyond core `wl_output`.

**Important symbols/configuration**
- Protocol/interface names and versioning:
  - `protocol name="xdg_output_unstable_v1"`
  - `zxdg_output_manager_v1` (`version="3"`)
  - `zxdg_output_v1` (`version="3"`)
- Manager requests:
  - `destroy`
  - `get_xdg_output(id, output: wl_output)`
- Output events:
  - `logical_position(x, y)`
  - `logical_size(width, height)`
  - `done` (deprecated since v3; use `wl_output.done`)
  - `name` (since v2, deprecated in favor of `wl_output.name`)
  - `description` (since v2, deprecated in favor of `wl_output.description`)
- Semantics highlights:
  - Encourages preferring xdg logical geometry over equivalent `wl_output` fields.
  - Atomic update model in v3 via `wl_output.done`.

**Dependencies**
- Core Wayland objects/events, especially `wl_output` and `wl_output.done`.
- Wayland protocol codegen/consumers in compositor and client stacks (Qt Wayland plugin/compositor per attribution).

**Integration role**
- Protocol contract that Qt can consume/expose for correct monitor layout, scaling, rotation, naming/description in desktop-oriented Wayland setups.

**Risks**
- Marked unstable/experimental; backward-incompatible renames/version resets are explicitly allowed.
- Deprecation transitions (`zxdg_output_v1.done`, `name`, `description`) can cause compatibility bugs if clients/compositors assume only new or only old paths.
- Logical size interpretation under fractional scaling/transform is easy to mishandle.

**Study notes**
- Focus on event ordering and version-gated behavior (`since`, `deprecated-since`) when tracing runtime issues.
- For v3 objects, treat `wl_output.done` as synchronization boundary for coherent geometry state.

