# Research: sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v2/text-input-unstable-v2.xml

Source group: `group-014065-64a655e210cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v2/HPND_LICENSE.txt`
- **Purpose**: Carries the HPND license text governing redistribution/use of this third-party protocol material.
- **Important symbols/configuration**: Core conditions are copyright+permission notice retention and no use of copyright-holder names for publicity without permission.
- **Dependencies**: Referenced by attribution/metadata files as the authoritative license body.
- **Integration role**: Legal artifact bundled with protocol XML so Qt’s third-party compliance pipeline can point to a concrete license file.
- **Risks**: Packaging or notice-generation flows that omit this file can create compliance gaps.
- **Study notes**: This is a permissive license with broad use rights plus strong warranty/liability disclaimer.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v2/REUSE.toml`
- **Purpose**: REUSE compliance metadata mapping SPDX copyright/license to the protocol XML.
- **Important symbols/configuration**:
  - `version = 1`
  - Annotation path: `text-input-unstable-v2.xml`
  - `SPDX-License-Identifier = "HPND"`
  - Copyright holders: Intel + Jan Arne Petersen
  - `precedence = "closest"` (local annotation takes priority)
- **Dependencies**: Depends on SPDX tooling/REUSE workflows and on the target XML file existing at the declared path.
- **Integration role**: Enables automated license scanners to classify the XML correctly without parsing embedded copyright blocks.
- **Risks**: Path drift or mismatch with XML filename breaks automated attribution accuracy.
- **Study notes**: This file is the machine-readable compliance source; `qt_attribution.json` is more product-facing metadata.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v2/qt_attribution.json`
- **Purpose**: Qt third-party attribution descriptor for “Wayland Text Input Protocol v2.”
- **Important symbols/configuration**:
  - `Id`: `wayland-text-input-unstable-v2`
  - `QDocModule`: `qtwaylandcompositor`
  - `QtUsage`: used by Qt Wayland compositor/platform plugin
  - `Files`: `text-input-unstable-v2.xml`
  - `LicenseId`: `HPND`, `LicenseFile`: `HPND_LICENSE.txt`
- **Dependencies**: Tied to Qt documentation/compliance generation tooling that consumes this schema.
- **Integration role**: Bridges legal+product metadata (name, usage, homepage, version, license) for release documentation and notices.
- **Risks**: Stale metadata (usage/module/version/license pointers) can misreport shipped third-party components.
- **Study notes**: Confirms this protocol is treated as unstable v2 and is specifically connected to Qt Wayland stacks, not generic QtCore.

### `sources/desktop/qtbase/src/3rdparty/wayland/protocols/text-input/v2/text-input-unstable-v2.xml`
- **Purpose**: Wayland protocol spec (unstable v2) defining text-input and input-method interaction over Wayland.
- **Important symbols/configuration**:
  - Protocol: `text_input_unstable_v2`
  - Interfaces: `zwp_text_input_v2`, `zwp_text_input_manager_v2`
  - Key requests: `enable/disable`, `set_surrounding_text`, `set_content_type`, `set_cursor_rectangle`, `set_preferred_language`, `update_state`
  - Key events: `enter/leave`, `preedit_*`, `commit_string`, `delete_surrounding_text`, `keysym`, `language`, `text_direction`, `input_method_changed`
  - Enums/flags: `content_hint` (bitfield), `content_purpose`, `update_state`, `preedit_style`, `text_direction`, `input_panel_visibility`
  - Encoding rule: UTF-8; offsets/lengths are **bytes** (must align to code-point boundaries)
  - Notable limit: surrounding text max ~4000 bytes (Wayland message size constraint)
- **Dependencies**: Wayland core objects/types (`wl_surface`, `wl_seat`, keyboard conventions, sync semantics) and downstream codegen/binding generation from XML.
- **Integration role**: Contract consumed by compositor and clients (including Qt Wayland components) to support IME, preedit, virtual keyboard behavior, and state sync.
- **Risks**:
  - Byte-offset handling bugs with UTF-8 can corrupt selection/edit behavior.
  - Incorrect `serial`/`update_state` ordering can cause stale IME events.
  - “Unstable v2” implies compatibility risk versus newer protocol revisions.
  - Complex event batching semantics (`preedit_styling`/`preedit_cursor` applied with next `preedit_string`) are easy to mishandle.
- **Study notes**:
  - Treat `update_state` as transactional boundary after state-setting requests.
  - Track focus and invalidation points (`enter`, `input_method_changed`, reset flows) carefully.
  - `zwp_text_input_manager_v2` is the factory singleton; per-seat `zwp_text_input_v2` instances carry session state.

