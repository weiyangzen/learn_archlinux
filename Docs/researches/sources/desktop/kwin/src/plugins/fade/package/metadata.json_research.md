# Research: sources/desktop/kwin/src/plugins/fade/package/metadata.json

Source group: `group-011309-df465ffc703e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/fade/package/metadata.json`

**Purpose**
- Declares the KWin `fade` effect plugin package and its runtime metadata (identity, category, i18n labels, default enablement, API type).
- Describes a window open/close animation effect: fade in on show, fade out on hide.

**Important Symbols / Configuration**
- `KPackageStructure: "KWin/Effect"`: marks this as a KWin effect package.
- `KPlugin.Id: "fade"`: unique plugin ID used for lookup/management.
- `KPlugin.Category: "Window Open/Close Animation"` and `X-KWin-Exclusive-Category: "toplevel-open-close-animation"`: places effect in animation class and signals exclusivity in that category.
- `KPlugin.EnabledByDefault: false`: shipped disabled unless user/admin enables it.
- `X-KDE-Ordering: 60`: ordering priority relative to other effects.
- `X-Plasma-API: "javascript"`: effect implementation is expected via Plasma JS API.
- `KPlugin.Name*`, `Description*`, `Authors*`: extensive localization and attribution data.
- `KPlugin.License: "GPL"` and `Icon`: legal/UI metadata.

**Dependencies**
- KDE/KWin plugin loader and KPackage metadata schema.
- Plasma JavaScript effect runtime (`X-Plasma-API`).
- KDE translation/i18n infrastructure for localized `Name[...]`/`Description[...]`.

**Integration Role**
- Acts as the registration/manifest layer that lets KWin discover, classify, present, and load the Fade effect.
- Connects UI-facing plugin management (name, icon, description, category) with runtime behavior selection (effect category, ordering, API type, ID).

**Risks / Maintenance Concerns**
- Large i18n surface can drift (inconsistent or stale localized strings).
- `EnabledByDefault: false` may reduce real-world test coverage if rarely enabled.
- Category exclusivity implies potential conflict/override behavior with other open/close animation effects.
- Ordering (`60`) can create subtle interaction differences when multiple effects are active.

**Study Notes**
- This file is declarative only; no animation logic is present here.
- To understand behavior and conflicts, next step is locating the corresponding JS effect code and KWin effect loading/selection logic for `toplevel-open-close-animation`.

