# Research: sources/desktop/gnome-shell/po/bn_IN.po

Source group: `group-010253-75a99a885df6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/bn_IN.po`

**Purpose**
- Bengali (India) gettext catalog for GNOME Shell UI/system strings.
- Localizes shell core, GDM login flow, system dialogs, network/auth prompts, extensions app/tooling, and related subprojects (`gvc`, `extensions-app`, `extensions-tool`).

**Important symbols / configuration**
- Header metadata:
  - `Language: bn_IN`
  - `Plural-Forms: nplurals=2; plural=(n != 1)`
  - `POT-Creation-Date: 2020-10-08`
  - `X-DamnedLies-Scope: partial` (translation coverage is explicitly partial).
- Uses gettext features heavily:
  - `msgctxt` for disambiguation (for example search-result/button/title contexts).
  - `msgid_plural` + indexed `msgstr[n]`.
  - Format-sensitive entries (`javascript-format`, `c-format`, `no-c-format`).
- Contains many references into schema/docs/UI XML/JS/C sources, showing broad surface localization.

**Dependencies**
- GNU gettext PO tooling/parsing.
- Upstream GNOME Shell string extraction pipeline from `.xml`, `.desktop.in`, `.gschema.xml.in`, `.js`, `.c`, and subproject sources.

**Integration role**
- Runtime/packaging locale asset consumed when `bn_IN` locale is active.
- Supports both shell runtime UX and extension-management UX, including auth/security/network/device messaging.

**Risks**
- Partial scope and mixed translation quality can leave untranslated or awkward strings.
- Format placeholders (`%s`, `%d`, `%H∶%M`, etc.) must stay structurally correct; translator edits here are high-risk for runtime formatting errors.
- Some terminology appears inconsistent across similar strings (can reduce UX coherence).

**Study notes**
- Large catalog includes active and obsolete history (`#~` entries), useful for tracking GNOME string evolution.
- Good file to audit for placeholder safety and terminology consistency in high-impact flows (login, power, network, auth).

---

## FILE: `sources/desktop/gnome-shell/po/bs.po`

**Purpose**
- Bosnian gettext catalog for GNOME Shell strings (older snapshot).
- Covers shell UI, login/auth, calendar/notifications, network, accessibility, power/session, and telepathy-era messaging strings.

**Important symbols / configuration**
- Header metadata:
  - `Language: bs`
  - `Plural-Forms: nplurals=3; ...` (Bosnian 3-form plural rule).
  - `POT-Creation-Date: 2015-02-27`
  - Launchpad export markers (`X-Launchpad-Export-Date`, `X-Generator: Poedit 1.7.4`).
- Legacy path patterns in refs (`../data/...in.h`) indicate older extraction/template structure.
- Includes duplicate/newer replacement entries near file end (for notification-list wording), suggesting merge drift between upstream string revisions.

**Dependencies**
- Standard gettext PO consumption.
- GNOME Shell source string extraction from JS/C/XML/desktop/schema templates of that era.

**Integration role**
- Provides Bosnian localization for an older GNOME Shell message set.
- Acts as compatibility/historical locale data; useful when comparing string drift against newer catalogs.

**Risks**
- Age mismatch vs newer upstream strings likely causes coverage gaps.
- Inconsistent orthography/terminology and visible typos in some translated entries may degrade UX quality.
- Duplicate semantic entries (message tray vs notification list) can create maintenance confusion.

**Study notes**
- Strong candidate for modernization pass:
  - reconcile obsolete terminology,
  - align with current GNOME Shell source keys,
  - validate plural/format placeholders and punctuation consistency.
- Useful comparative baseline against newer PO files (like `bn_IN.po`) to detect schema/UI string evolution over time.

