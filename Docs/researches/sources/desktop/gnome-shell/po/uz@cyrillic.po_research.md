# Research: sources/desktop/gnome-shell/po/uz@cyrillic.po

Source group: `group-010298-5afce1862297`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/uz@cyrillic.po`

**Purpose**
- Uzbek (Cyrillic) gettext catalog for GNOME Shell UI strings.
- Maps upstream `msgid` English strings to Uzbek Cyrillic `msgstr` for shell UI, dialogs, system actions, auth/network prompts, accessibility, power/session flows.

**Important symbols/configuration**
- PO header indicates older snapshot: `POT-Creation-Date: 2016-09-07`, `PO-Revision-Date: 2016-09-25`.
- `Language: uz@cyrillic`, `Plural-Forms: nplurals=1; plural=0;` (single plural form language handling).
- `X-DamnedLies-Scope: partial` suggests incomplete coverage.
- Contains many `#~` obsolete entries, indicating removed/renamed upstream strings retained as translation history.

**Dependencies**
- Consumed by gettext tooling (`msgfmt`/GNOME i18n pipeline).
- String references (`#: js/...`, `data/...`, `src/...`) tie directly to GNOME Shell JS/C/data schema sources.
- Depends on stable msgid keys from GNOME Shell source; changes upstream can invalidate coverage.

**Integration role**
- Runtime localization layer only; no behavioral logic.
- Affects visible text in login, shell chrome, notifications, network/auth dialogs, session controls.
- Includes schema descriptions shown in settings tooling (`org.gnome.shell.gschema.xml.in` entries).

**Risks**
- Age gap vs modern GNOME Shell likely causes untranslated/missing newer UI strings.
- Partial scope and obsolete-heavy catalog can reduce UX consistency.
- Terminology quality issues can impact clarity in security-critical prompts (auth, lock, network).
- Format-string entries (`%s`, `%d`, `%H∶%M`) must remain structurally correct; translator errors can break rendering.

**Study notes**
- Treat as legacy localization baseline.
- Compare against newer locale files (like `vi.po`) to identify missing modern features/keys.
- Prioritize validation of plural/format placeholders and high-impact dialogs (auth, power, network).

---

## FILE: `sources/desktop/gnome-shell/po/vi.po`

**Purpose**
- Vietnamese gettext catalog for GNOME Shell, including core shell, extensions app, and extensions CLI/tool strings.
- Provides broad localization coverage for modern GNOME UI/UX flows (quick settings, screenshots/screencasts, break reminders, screen-time limits, extension management).

**Important symbols/configuration**
- Current metadata: `POT-Creation-Date: 2025-03-03`, `PO-Revision-Date: 2025-03-04`.
- `Language: vi`, `Plural-Forms: nplurals=1; plural=0;`.
- Damned Lies metadata (`X-DL-*`) indicates active GNOME translation workflow.
- Includes many modern domains:
  - `js/misc/breakManager.js`, `timeLimitsManager.js`
  - `js/ui/screenshot.js`, quick settings/system actions
  - `subprojects/extensions-app/...`
  - `subprojects/extensions-tool/src/...`
- Also contains `#~` obsolete history entries from older GNOME generations.

**Dependencies**
- Standard gettext build/runtime pipeline.
- Tight coupling to GNOME Shell source tree and subprojects through `#:` references.
- Requires correct placeholder and context handling (`msgctxt`, `%s/%d`, no-c-format entries).

**Integration role**
- Primary Vietnamese UX surface across shell runtime and extension ecosystem.
- Localizes both end-user UI and developer/admin CLI messages (`extensions-tool` commands/options/errors).
- Supports accessibility and security/permission decision dialogs, influencing user trust/comprehension.

**Risks**
- High file breadth raises regression risk when upstream msgids churn.
- Inconsistent terminology across shell vs subprojects can fragment UX.
- Placeholder/context mistakes can cause runtime formatting issues or ambiguous prompts.
- Obsolete accumulation can hide drift unless regularly pruned/reviewed.

**Study notes**
- This is a high-maintenance, high-impact localization file with active updates.
- Good candidate to study GNOME Shell feature evolution because references span old and new modules.
- For QA, focus on critical flows: auth/polkit/network, session termination, extension install/update/remove, and timed-break/screen-time notifications.

