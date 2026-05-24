### `sources/desktop/gnome-control-center/po/pl.po` (chunk `00002/00002`)

**Purpose**
- Polish (`pl`) localization catalog for GNOME Control Center.
- This chunk is the latter part, covering UI strings for multiple panels and shell metadata/help text.

**Important symbols and configuration in this chunk**
- Standard gettext entries: `msgid` (source), `msgstr` (Polish translation).
- Context-qualified strings via `msgctxt` to disambiguate identical English text (for example fingerprint state, password mode, weekday abbreviations, cursor size, network mode).
- Pluralized entries via `msgid_plural` and indexed `msgstr[0..2]` (critical for Polish grammar).
- C-format entries marked `#, c-format` with placeholders like `%s`, `%u`, `%ld`, `%d`.
- UI accelerator markers (`_`) embedded in translated labels (`_Delete All`, `_Screen Time Limit`, etc.).
- Obsolete/deprecated entries prefixed with `#~` at the end (historical translation residue).

**Dependencies**
- Depends on gettext tooling (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Mapped to source references in:
  - `panels/system/users/*`
  - `panels/universal-access/*`
  - `panels/wacom/*`
  - `panels/wellbeing/*`
  - `panels/wwan/*`
  - `shell/*`
  - `subprojects/gvc/*`
- String semantics also depend on GNOME UI definitions (`.blp`), C sources (`.c/.h`), desktop files, policy files, and schema metadata.

**Integration role**
- Provides all end-user Polish text for account management, accessibility, tablet configuration, wellbeing/screen-time, cellular networking, and Settings shell.
- Also localizes discoverability/search keywords in `.desktop` entries, affecting Settings panel search behavior.

**Risks**
- Placeholder integrity risk: any mismatch/reordering for `%` tokens can cause runtime formatting errors.
- Accelerator conflicts risk: duplicate `_` mnemonics in the same dialog reduce keyboard usability.
- Context sensitivity risk: same English token with different `msgctxt` must remain semantically distinct.
- Plural correctness risk: Polish plural forms must align with numeric rules for `%u/%ld` messages.
- Terminology consistency risk across related domains (SIM/PIN/PUK, accessibility labels, “screen time” wording).
- Obsolete `#~` entries can confuse maintenance if mistaken for active strings.

**Study notes**
- This chunk is broad and cross-panel; good candidates for QA are high-risk formatted/error strings and action labels with accelerators.
- Accessibility-heavy areas (Universal Access, Wellbeing chart descriptions) should be reviewed for clarity and assistive-tech phrasing.
- WWAN/user-management strings include many security/error flows; verify these first for precision and consistency.
