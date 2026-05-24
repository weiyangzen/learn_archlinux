# Research: sources/desktop/mutter/po/tk.po

Source group: `group-011615-b2fa800cca3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/po/tg.po`

**Purpose**
- Tajik (`tg`) gettext catalog for Mutter UI/log/error strings, including keybindings, window/menu labels, theme parser errors, and runtime diagnostics.

**Important symbols/configuration**
- Header shows very old sync state: `POT-Creation-Date: 2013-03-18`, `PO-Revision-Date: 2013-01-21`.
- Uses legacy source refs like `../src/...xml.in.h` and older Mutter/Metacity-era strings.
- Many `msgstr ""` entries are untranslated; translated subset covers only common UI items.

**Dependencies**
- GNU gettext pipeline (`msgid`/`msgstr`, `c-format` checks).
- Strings originate from multiple subsystems: compositor, core, X11, theme parser, UI menus, GSettings schema descriptions.

**Integration role**
- Provides Tajik localization fallback layer; untranslated entries fall back to English at runtime.
- Impacts user-visible keybinding names, dialogs, warnings, and developer-facing error text.

**Risks**
- High localization gap due to many empty translations.
- Very old catalog likely mismatched with current source tree; may miss newer Wayland/MDK strings entirely.
- `c-format` entries require strict placeholder fidelity (`%s`, `%d`, `%lx`, etc.) if updated.

**Study notes**
- Good example of an aging PO file: broad historical coverage, low current completeness.
- Useful for tracking legacy message IDs still carried for compatibility.

---

### `sources/desktop/mutter/po/th.po`

**Purpose**
- Thai (`th`) translation catalog for current Mutter, including modern Wayland, monitor, and Mutter Development Kit (MDK) strings.

**Important symbols/configuration**
- Fresh metadata: `POT-Creation-Date: 2026-04-02`, `PO-Revision-Date: 2026-04-30`.
- Includes `Plural-Forms: nplurals=1; plural=0;`.
- Covers modern paths: `data/*.xml`, `data/*.gschema.xml.in`, `src/core/meta-context-main.c`, `src/wayland/*`, `mdk/*`.
- Contains `#~` obsolete translations (historical removed strings retained for reference).

**Dependencies**
- gettext + schema translation flow for `org.gnome.mutter*.gschema.xml.in` descriptions.
- Runtime consumers include keybinding UI, settings UIs/editors, Wayland/Xwayland policy text, MDK tools.

**Integration role**
- High-coverage locale for Thai users across desktop UX and advanced system settings text.
- Critical for translating security-sensitive/admin-facing descriptions (Xwayland grabs, byteswapped clients, experimental features).

**Risks**
- Long policy strings are complex; translation drift could alter security/behavior meaning.
- Must preserve placeholders/tokens like `%s`, `%d`, and `@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@`.
- Obsolete block can hide what is no longer active unless reviewers check non-`#~` entries only.

**Study notes**
- Represents current Mutter localization surface area well (Wayland-first + MDK additions).
- Useful baseline when comparing older catalogs (e.g., tg/tk) for modernization gaps.

---

### `sources/desktop/mutter/po/tk.po`

**Purpose**
- Turkmen (`tk`) translation file for **older Metacity-era** strings that were historically upstreamed into Mutter lineage.

**Important symbols/configuration**
- Very old header (`POT-Creation-Date: 2005-09-19`) and `Project-Id-Version: metacity VERSION`.
- References legacy files (`../src/metacity.schemas.in.h`, GConf keys, old theme parser paths).
- Large number of untranslated `msgstr ""`; partial translation mostly around menu/window basics.

**Dependencies**
- gettext catalog format and `c-format` validation.
- Legacy dependency context: GConf schema-era configuration model, pre-modern Mutter architecture.

**Integration role**
- Primarily historical/legacy coverage; if still shipped, provides limited Turkmen UI localization.
- Signals technical debt in locale maintenance versus modern Mutter codepaths.

**Risks**
- Severe staleness vs current source may mean low effective translation coverage.
- Missing/old metadata (e.g., no modern plural forms declaration) can complicate tooling quality checks.
- Outdated terminology may conflict with present-day GNOME/Mutter vocabulary.

**Study notes**
- Clear artifact of Metacity→Mutter transition period.
- Good candidate for targeted refresh or archival decision depending on project localization policy.

---

### `sources/desktop/mutter/po/tr.po`

**Purpose**
- Turkish (`tr`) translation catalog for current Mutter features and runtime messages.

**Important symbols/configuration**
- Recent metadata: `POT-Creation-Date: 2026-03-10`, `PO-Revision-Date: 2026-03-13`.
- `X-DamnedLies-Scope: partial` indicates partial translation scope workflow.
- Covers modern domains: navigation/system/windows XML, Mutter GSettings docs, Wayland/Xwayland controls, MDK UI, compositor/runtime messages.

**Dependencies**
- gettext tooling and format checks (`c-format` entries).
- Tight coupling with modern source modules (`src/core`, `src/x11`, `src/wayland`, `mdk`, `data/*.gschema.xml.in`).

**Integration role**
- Production locale for Turkish users, including both end-user labels and advanced config descriptions.
- Helps localize CLI/runtime diagnostics and policy strings beyond basic GUI labels.

**Risks**
- “Partial” scope may leave untranslated or outdated segments outside current focus.
- Long technical texts (security/options) need semantic precision to avoid misconfiguration.
- Placeholder/token integrity remains critical (`%1$d`, `%2$s`, `%s`, special markers).

**Study notes**
- Appears actively maintained and substantially modernized.
- Strong comparator with `th.po` for current localization completeness patterns across the same message set.

