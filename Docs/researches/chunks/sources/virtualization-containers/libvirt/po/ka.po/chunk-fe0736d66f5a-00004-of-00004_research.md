## CHUNK Notes: `sources/virtualization-containers/libvirt/po/ka.po` (bytes `786432-791711`)

- **Purpose**
  - Georgian (`ka`) gettext catalog content for libvirt user-facing strings.
  - This chunk is the file tail and starts mid-entry (`"ხოლოდ, პარალელური მიგრაციისთვის"`), so some context is intentionally missing due to chunk boundary.

- **Important symbols/configuration**
  - Standard PO fields: `msgid` (source string), `msgstr` (translation), flags like `#, c-format`, `#, fuzzy`, and obsolete marker `#~`.
  - Active network/firewalld error string present:
    - `zone %1$s requested for network %2$s but firewalld is not active` has Georgian translation.
    - BSD variant has empty `msgstr` (currently untranslated in this chunk).
  - Many entries are `#~ msgid/...` (obsolete historical strings, including virsh help text and legacy errors).

- **Dependencies**
  - GNU gettext PO processing (`msgfmt`/translation pipeline).
  - Libvirt runtime/CLI codepaths that emit these message IDs.
  - Firewalld-related network management logic (for the shown zone messages).

- **Integration role**
  - Provides localization for libvirt diagnostics and CLI text in Georgian.
  - `c-format` positional tokens (`%1$s`, `%2$s`, `%3$d`) align with source formatting contracts.

- **Risks**
  - Empty non-obsolete `msgstr` may fall back to English at runtime.
  - Placeholder mismatch risk in translated `c-format` strings can cause formatting/runtime issues.
  - `fuzzy` entries indicate review-needed translations; obsolete (`#~`) entries can hide translation drift over time.

- **Study notes**
  - Prioritize audit of non-obsolete entries with empty `msgstr`.
  - Validate `c-format` placeholder consistency via gettext checks.
  - Treat `#~` blocks as historical reference only unless reintroduced upstream.
