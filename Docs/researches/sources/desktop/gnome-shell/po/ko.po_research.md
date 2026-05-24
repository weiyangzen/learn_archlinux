# Research: sources/desktop/gnome-shell/po/ko.po

Source group: `group-010275-f1812d7858c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/kn.po`

**Purpose**
- Kannada (`kn`) gettext catalog for GNOME Shell UI/runtime strings.
- Localizes shell core, GDM/login flows, network/auth dialogs, calendar/time formats, extension management, power/session flows, and some C-side messages (`src/main.c`, `shell-app.c`, `gvc-mixer-control.c`).

**Important symbols/configuration**
- PO header metadata shows old snapshot lineage: `POT-Creation-Date: 2014-09-21`, `PO-Revision-Date: 2014-09-22`.
- `Plural-Forms: nplurals=2; plural=(n!=1);` drives plural indexing in `%d second(s)`-style messages.
- Heavy use of `msgctxt` (e.g., `button`, `calendar heading`, weekday abbreviations) to disambiguate identical source strings.
- Includes many `#, javascript-format`/`#, c-format` entries and deprecated `#~` obsolete translations.

**Dependencies**
- gettext toolchain (`msgid`/`msgstr`, plural pairs).
- GNOME Shell JS and C message producers (paths under `js/ui/*`, `js/gdm/*`, `src/*`, `data/*.xml|desktop|gschema`).
- Locale-sensitive `strftime`-style format strings.

**Integration role**
- Built into locale catalogs used by GNOME Shell at runtime for Kannada UI.
- Acts as cross-module language layer spanning shell chrome, login, notifications, network/polkit, and extensions.

**Risks**
- Age mismatch vs modern codebase likely causes untranslated/new-string gaps.
- Large obsolete block (`#~`) indicates drift and maintenance burden.
- Format-string and placeholder accuracy is critical; any mismatch can break runtime interpolation.
- Calendar/day abbreviations and contextual duplicates are easy regression points.

**Study notes**
- Compare against current POT to quantify staleness and missing keys.
- Validate plural/context behavior with `msgfmt --check`.
- Prioritize review of security/credential prompts and session/power actions for translation precision.

---

## `sources/desktop/gnome-shell/po/ko.po`

**Purpose**
- Korean (`ko`) translation catalog for current GNOME Shell and related subprojects (extensions app/tool, GVC).
- Covers modern features: quick settings, screenshot/screencast UI, break/time-limit manager, power profiles, background apps, location permissions, etc.

**Important symbols/configuration**
- Recent metadata: `POT-Creation-Date: 2026-02-23`, `PO-Revision-Date: 2026-02-25`.
- `Plural-Forms: nplurals=1; plural=0;` (Korean single plural form).
- Strong translator guidance block defines terminology conventions (Dash, Wayland, Night Light, VPN, etc.).
- Extensive `msgctxt`, `no-c-format`, `javascript-format`, and keyword-string translations for search actions.

**Dependencies**
- gettext pipeline plus GNOME Shell JS/C and subprojects:
  - `subprojects/extensions-app/*`
  - `subprojects/extensions-tool/*`
  - `subprojects/gvc/*`
- Depends on consistent formatting token handling (`%s`, `%d`, `%OB`, `%l:%M %p`, etc.).

**Integration role**
- Primary Korean locale source for shell runtime and bundled extension management tooling.
- Also localizes CLI UX for `gnome-extensions` commands, not only desktop UI.

**Risks**
- Breadth increases regression surface: one catalog affects shell UI, dialogs, notifications, and command-line tool messages.
- Search keyword translations can impact discoverability if inconsistent.
- A few strings look semantically suspicious in context (potential inversion/wording slips), worth targeted QA.
- Any format-token drift can break runtime or produce malformed output.

**Study notes**
- Use automated checks (`msgfmt --check`, placeholder audits) and UI smoke tests for quick settings, screenshot flow, session dialogs.
- Terminology policy comments should be treated as style authority for future updates.
- Because this file is current and broad, it is a good baseline reference for schema/key evolution.

---

## `sources/desktop/gnome-shell/po/ku.po`

**Purpose**
- Kurdish (`ku`) GNOME Shell translation catalog from an early-era snapshot.
- Intended to localize shell desktop/login/network/power/chat strings, but coverage is highly incomplete.

**Important symbols/configuration**
- Old metadata: `POT-Creation-Date: 2011-10-17`, `PO-Revision-Date: 2011-10-17`.
- `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Many entries have empty `msgstr ""`, including critical dialogs and system actions.
- References legacy module layout (`js/ui/userMenu.js`, older network/bluetooth/telepathy paths).

**Dependencies**
- gettext catalog format and GNOME Shell message sources from historical code structure.
- Format-string correctness still required for populated entries (`c-format`, date/time format tokens).

**Integration role**
- Represents an early/partial localization attempt; likely fallback-heavy at runtime (English source strings shown where untranslated).
- Historical artifact for localization evolution and old shell architecture.

**Risks**
- Very high untranslated ratio -> degraded user experience.
- Stale source references imply major divergence from current GNOME Shell keys.
- Empty translations for security/auth/session prompts can create mixed-language critical UX.
- Legacy terminology may not align with modern GNOME wording.

**Study notes**
- Treat as archival unless there is an explicit localization refresh effort.
- If reviving, start by rebasing against current POT, then triage high-impact domains (auth, power, network, lock screen).
- Run completeness metrics before any functional QA; missing-string volume is the dominant issue.

