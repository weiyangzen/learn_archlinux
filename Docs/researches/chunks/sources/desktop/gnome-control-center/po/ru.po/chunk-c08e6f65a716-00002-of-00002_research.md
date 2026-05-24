## `sources/desktop/gnome-control-center/po/ru.po` (chunk `00002-of-00002`)

**Purpose**
- Russian localization catalog for GNOME Control Center UI text.
- This chunk covers a large cross-panel surface: System/About, Date & Time, Region & Language, Remote Desktop, SSH, Users, Universal Access, Wacom, Wellbeing, WWAN, shell/app metadata, and audio subproject strings.

**Important symbols / configuration**
- Core gettext units: `msgid` → `msgstr`, with source refs (`#: path:line`) tying strings to `.blp`, `.c`, `.desktop.in`, `.policy`, `.gschema`.
- Context-sensitive translations via `msgctxt` (for ambiguous labels like network/windowing/accessibility terms).
- Plural handling via `msgid_plural` + `msgstr[0..2]` (Russian plural categories are actively used).
- Format-sensitive entries marked `#, c-format` with placeholders (`%s`, `%d`, `%u`) and date/time specifiers (`%R`, `%B`, etc.).
- UI accelerator markers (`_`) and desktop search keyword lists with required semicolon format.
- Obsolete history retained as `#~` entries, showing removed/renamed UX copy.

**Dependencies**
- Gettext/i18n pipeline (`msgfmt`, runtime gettext lookup).
- GNOME Control Center panels and shell metadata consumers.
- External integration surfaces visible in strings: Polkit auth prompts, remote desktop/RDP, SSH, realmd/domain join, fingerprint stack, WWAN/modem flows.

**Integration role**
- Acts as the Russian language layer for most end-user and admin/security-sensitive interactions in Settings.
- Supports discoverability (desktop search keywords), accessibility copy, and operational status/errors across many subsystems.

**Risks**
- Placeholder or format mismatch can cause runtime formatting bugs/crashes in localized paths.
- Accelerator (`_`) conflicts or missing markers degrade keyboard navigation.
- Terminology drift across related panels (e.g., remote login/desktop, security/auth flows) can confuse users.
- Security-critical prompts (PIN/PUK/password/domain auth) need exact, unambiguous wording.
- Stale `#~` entries indicate churn; accidental reuse/regression risk during updates.

**Study notes**
- Use source refs to trace high-impact strings back to module owners quickly.
- Validate with strict checks (`msgfmt -c`) after edits to catch placeholder/plural issues early.
- Prioritize review of c-format, auth/error, and semicolon-delimited keyword entries in future localization passes.
