# Research: sources/graphics/wayland-protocols/staging/xdg-toplevel-tag/xdg-toplevel-tag-v1.xml

Source group: `group-022219-50a1161fe445`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/xdg-toplevel-tag/README`
### Purpose
- Minimal metadata file naming the protocol (“Toplevel tag protocol”) and maintainer contact.

### Important Symbols / Configuration
- No protocol symbols or config values defined here.
- Maintainer: `Xaver Hugl <xaver.hugl@kde.org>`.

### Dependencies
- Implicitly tied to the XML spec in the same directory; README alone has no technical dependency graph.

### Integration Role
- Repository index/ownership marker for this staging protocol directory.

### Risks
- Very sparse content; implementers must rely on XML for all behavioral details.
- Single maintainer listing may be a coordination risk if ownership changes elsewhere.

### Study Notes
- Treat this as provenance/ownership metadata, not implementation guidance.


## FILE: `sources/graphics/wayland-protocols/staging/xdg-toplevel-tag/xdg-toplevel-tag-v1.xml`
### Purpose
- Defines staging Wayland protocol `xdg_toplevel_tag_v1` for attaching stable semantic identifiers to `xdg_toplevel` windows.
- Goal: help compositors persist per-window behavior (position/size/always-on-top/rules) across app restarts.

### Important Symbols / Configuration
- Protocol name: `xdg_toplevel_tag_v1`.
- Interface: `xdg_toplevel_tag_manager_v1` (version `1`).
- Requests:
- `destroy` (destructor): destroys manager object, no side effects.
- `set_toplevel_tag(toplevel: xdg_toplevel, tag: string)`: untranslated, config-safe tag.
- `set_toplevel_description(toplevel: xdg_toplevel, description: string)`: translated/user-facing description.
- Behavioral guidance in spec text:
- Tag should be human-readable but not translated.
- Description should be translated; recommended as translation of tag.
- Prefer setting both during initial toplevel commit, but updates are allowed later.

### Dependencies
- Direct protocol dependency on `xdg_toplevel` object from xdg-shell.
- Runtime dependency on compositor policy for conflict handling when tags are non-unique.

### Integration Role
- Client-side hook for semantic window identity beyond app/session lifetime.
- Compositor consumes tag/description to map persisted rules and present accessible/user-visible labels.

### Risks
- Staging warning: protocol is in testing phase; compatible additions may come with version bumps, incompatible changes require new major extension.
- Non-unique tags are explicitly allowed; conflict resolution is undefined and compositor-specific.
- If clients fail to set tags early, persistence matching may be weaker or delayed.
- Poor tag quality (translated, unstable, not config-safe) can break persistence workflows.
- Divergence between tag and description can harm UX/accessibility consistency.

### Study Notes
- Distinguish semantics clearly: `tag` = stable key-like label, `description` = localized UX text.
- Validate client behavior around timing (initial commit vs later updates).
- For compositor-side research, track policy strategies for collisions and retagging events.

