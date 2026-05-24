## `sources/virtualization-containers/libvirt/po/uk.po` (chunk 1/8)

- **Purpose:** Ukrainian gettext catalog for libvirt user-facing text (`msgid` English source, `msgstr` Ukrainian translation) used by CLI tools, daemons, and error/reporting paths.
- **Scope in this chunk:** Large share of command help, runtime errors, validation failures, migration/snapshot/storage/network/device messages, and auth/security prompts.
- **Key metadata/configuration:**  
  `POT-Creation-Date: 2026-01-09`, `PO-Revision-Date: 2025-11-27`, `Language: uk`, `Plural-Forms: nplurals=3...`, `X-Generator: Weblate 5.14.3`.
- **Important symbols/patterns:**
  - `msgid`/`msgstr` pairs.
  - Format-marked entries (`#, c-format`, `#, sh-format`) with positional placeholders like `%1$s`, `%2$d`.
  - Multi-line command usage blocks for tools like `virsh`, `virtlockd`, `virtlogd`, and admin/server modes.
  - Many policy/authorization strings (“requires authorization”), indicating RBAC/polkit integration surfaces.
- **Dependencies:**
  - GNU gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
  - libvirt message producers across drivers/components (QEMU, Xen, network/storage/node device subsystems).
  - Translation workflow tooling (Weblate/Fedora translation platform metadata present).
- **Integration role:** This file is a shared localization layer; identical source strings from many modules resolve here, so translation quality directly affects diagnostics, operator UX, and supportability across libvirt commands/daemons.
- **Notable risks seen in this chunk:**
  - **Placeholder integrity risk:** any `%` token mismatch/order error can break runtime formatting.
  - **Untranslated entry present:** `"'manual' disk snapshot mode requires explicit quiescing ..."` has empty `msgstr`.
  - **Potential path typos in translation:** examples like `virtlogdconf` / `virtlogdpid` (missing dot/slash compared to source) could mislead operators.
  - **Consistency risk:** very high message volume and repeated technical terms increase chance of terminology drift.
- **Study notes:**
  - Prioritize automated checks: `msgfmt --check --check-format` and diff against POT for missing/fuzzy entries.
  - Audit critical classes first: security/authentication prompts, migration/snapshot/storage errors, and command usage text with filesystem paths.
  - For later chunks, track whether these early inconsistencies repeat (systemic glossary/style issue vs isolated typo).
