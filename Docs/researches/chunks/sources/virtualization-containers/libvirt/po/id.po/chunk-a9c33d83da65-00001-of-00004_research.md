## `sources/virtualization-containers/libvirt/po/id.po` (chunk `00001/00004`)

- **Purpose**
  - Indonesian (`Language: id`) gettext catalog for libvirt user-facing text: CLI help, daemon usage text, runtime status/errors, validation messages, and command/event output strings.

- **Important symbols / configuration**
  - Standard PO metadata header is present:
    - `Project-Id-Version: libvirt 6.0.0`
    - `POT-Creation-Date: 2026-01-09`
    - `PO-Revision-Date: 2021-07-06`
    - `Plural-Forms: nplurals=1; plural=0;`
    - `X-Generator: Weblate 4.7.1`
  - Uses gettext pairs: `msgid` (source) and `msgstr` (Indonesian translation).
  - Many entries are marked `#, c-format`, so `%1$s`, `%2$d`, `%1$llu`, etc. must be preserved exactly.
  - Some entries are marked `#, fuzzy` (tentative/outdated translation quality).
  - Many `msgstr ""` entries are currently untranslated in this chunk.

- **Dependencies**
  - Depends on GNU gettext/libintl PO workflow and libvirt i18n extraction/merge pipeline (`POT-Creation-Date` indicates template sync point).
  - Runtime consumers are libvirt binaries/daemons/tools that load locale catalogs for Indonesian output.

- **Integration role**
  - This file localizes operational UX across multiple libvirt components (e.g., virsh-style command help, networking/storage/domain lifecycle messages, migration/driver errors).
  - It is not business logic; it affects operator readability, support workflows, and locale-specific diagnostics.

- **Risks observed in this chunk**
  - **Staleness risk:** template date (2026) is much newer than translation revision (2021), indicating likely lag.
  - **Coverage gaps:** many untranslated `msgstr ""` entries will surface in English for Indonesian users.
  - **Format-string safety risk:** `c-format` entries are high-risk for placeholder-order/type mistakes during translation.
  - **Fuzzy entries:** may be semantically outdated or only partially adapted.
  - **Parsing continuity risk:** chunk ends mid-entry (`"No interface...`), so completeness/consistency must be verified against later chunks.

- **Study notes**
  - Prioritize QA on `c-format` and security-critical/operational messages (auth, migration, storage, networking failures).
  - Audit untranslated and fuzzy items first; they are fastest signal for user-facing quality issues.
  - Validate placeholder parity (`msgid` vs `msgstr`) before compile-time/use-time catalog checks.
