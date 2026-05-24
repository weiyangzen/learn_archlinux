### `sources/virtualization-containers/libvirt/po/ms.po` (chunk `786432-792847`)

**Purpose**
- This is part of libvirt’s Malay (`ms`) gettext catalog.
- The chunk is dominated by **obsolete/fuzzy translation entries** (`#~`, `#, fuzzy`) for error/status strings.

**Important symbols/configuration seen in chunk**
- `msgid` / `msgstr`: source English string and Malay translation.
- `#~`: obsolete entry (kept for translator history, not active in normal runtime lookup).
- `#, fuzzy`: translation marked uncertain/inexact.
- Format placeholders that must stay compatible with code: `%s`, `%d`, `%o`, and embedded newline (`\n`).

**Dependencies**
- GNU gettext PO workflow (`xgettext`, `msgmerge`, `msgfmt`-style semantics).
- Upstream libvirt message extraction from C sources and CLI/daemon components.

**Integration role**
- Provides localized output for libvirt/virsh-related diagnostics (domain lifecycle failures, device/model parsing, security/filesystem/cgroup/gluster errors).
- Because entries here are mostly obsolete/fuzzy, this chunk appears to be translation history/backlog rather than currently authoritative active strings.

**Risks**
- High stale-string density can hide real coverage gaps in active catalog.
- Fuzzy/incorrect mappings can produce misleading Malay output if promoted without review.
- Placeholder mismatch risk (`%s/%d/%o`) can break formatting or cause runtime issues if edited incorrectly.
- Repeated generic translation (`"arahan tidak diketahui: '%s'"`) across many distinct `msgid`s suggests possible semantic drift.

**Study notes**
- Cross-check against current POT to separate active vs removed messages.
- Validate placeholder parity for any entry moved from fuzzy to active.
- Prioritize review of heavily reused generic Malay translations for semantic accuracy by error category.
- If maintaining catalog quality, consider pruning long-obsolete entries after confirming translator workflow policy.
