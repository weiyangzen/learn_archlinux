## `sources/desktop/gnome-control-center/po/pa.po` (chunk `00002/00003`)

**Purpose**
- Punjabi (`pa`) localization catalog for GNOME Control Center.
- This chunk covers many panels: Sharing, Sound, System (About/Date & Time/Region/Remote Desktop/SSH/Users), Universal Access, Wacom, Wellbeing, WWAN, and Shell/app metadata/help.

**Important symbols/configuration**
- Core gettext units: `msgid` → `msgstr`.
- Context-sensitive keys via `msgctxt` (for disambiguation like `volume`, `Network mode`, weekday abbreviations).
- Plural handling via `msgid_plural` with `msgstr[0]`/`msgstr[1]`.
- Format-sensitive entries marked `#, c-format` (must preserve `%s`, `%d`, `%u`, etc.).
- Keyboard accelerators via underscores in labels (e.g. `_Copy`, `_Password`).
- Search keyword entries explicitly requiring semicolon-delimited format (translator comments warn not to alter delimiter rules).

**Dependencies**
- Depends on gettext toolchain and GNOME build/install i18n flow (`.po` → `.mo`).
- Tied to source/UI IDs from C and GtkBuilder files (`#: panels/...c`, `...ui`, `.desktop.in`, policy/appdata/gschema files).
- Runtime dependency is GNOME Settings panel code consuming translated strings.

**Integration role**
- Supplies user-visible Punjabi text across panel UIs, auth dialogs, accessibility labels, shell menu/help, and command-line help.
- Includes policy/auth prompts, so translation quality directly affects security/permission comprehension.
- Includes old/obsolete entries (`#~ ...`) used as translation history, not active runtime strings.

**Risks observed in this chunk**
- Placeholder/format drift risk (`%s/%d/%u`, plural counts) can break rendering or show wrong values.
- Accelerator collisions risk (duplicate mnemonic underscores in same dialog).
- Terminology consistency risk across related features (remote login, sharing, security prompts).
- Possible semantic mismatch in some WWAN mode translations (example strings around `2G, 4G, 5G` appear to mention `3G` in Punjabi text), worth targeted QA.
- This is a partial chunk; header metadata (e.g., `Plural-Forms`) is not visible here, so plural-rule correctness cannot be fully validated from this slice alone.

**Study notes**
- Prioritize QA on: `c-format` entries, auth/policy messages, and search-term token lists.
- Run `msgfmt --check` and mnemonic collision checks against full file.
- Review obsolete (`#~`) strings only for migration context, not for runtime behavior.
