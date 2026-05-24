### CHUNK Notes: `sources/virtualization-containers/libvirt/po/zh_TW.po` (bytes 0–262144)

**Purpose**
- Traditional Chinese (`zh_TW`) gettext catalog for libvirt user-facing strings.
- Localizes CLI help, daemon usage text, status lines, and a large volume of runtime error messages.

**Important symbols / configuration**
- PO header fields define catalog metadata and behavior:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2025-03-20`
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;`
- Many entries use `#, c-format` with positional placeholders (`%1$s`, `%2$d`, etc.), requiring strict placeholder preservation.
- `#, fuzzy` marks uncertain/outdated translations.
- Many `msgstr ""` entries are untranslated in this chunk.

**Dependencies**
- GNU gettext PO/MO workflow (extraction, merge, compile).
- libvirt code paths that emit these `msgid`s (virsh, daemons, drivers, migration/network/storage subsystems).
- C `printf`-style formatting compatibility.

**Integration role**
- Serves as locale data consumed at runtime when `zh_TW` locale is active.
- Touches broad operational surface: domain lifecycle, migration, network, storage, auth/TLS/SSH, NUMA/CPU, device hotplug, and daemon admin commands.

**Risks**
- Placeholder mismatch risk in translated `msgstr` for `c-format` entries (can break output or cause runtime format errors).
- High untranslated volume leads to mixed-language UX (fallback to English).
- `fuzzy` entries may be semantically stale after upstream string changes.
- Header date mismatch (`POT` newer than `PO revision`) suggests pending sync work.

**Study notes**
- Prioritize QA on:
  - `c-format` entries with numbered specifiers and escaped `%`.
  - Security/authentication and migration errors (high operator impact).
  - CLI help/synopsis sections for command usability.
- Run gettext validation (`msgfmt --check-format`) and fuzzy-resolution pass before release.
- Since this is chunk 1/4, final quality assessment should include remaining chunks for consistency and completion rate.
