# Research: sources/base-system/shadow/man/pt_BR/man1/gpasswd.1

Source group: `group-004499-c4db49a79f2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/man/pt_BR/man1/gpasswd.1`

**Purpose**
- Portuguese (pt_BR) man page for `gpasswd(1)`, documenting group administration in `/etc/group` and optionally `/etc/gshadow`.
- Describes how system admins and group admins manage group members, admins, and group passwords.

**Important symbols / configuration**
- Command forms documented:
  - `gpasswd grupo`
  - `gpasswd -a usuário grupo` (add member)
  - `gpasswd -d usuário grupo` (remove member)
  - `gpasswd -R grupo` (restrict `newgrp` access)
  - `gpasswd -r grupo` (remove group password)
  - `gpasswd [-A usuário,...] [-M usuário,...] grupo` (set group admins/members)
- Compile-time conditional called out: behavior includes `/etc/gshadow` only if built with `SHADOWGRP`.
- Role model in text: system administrator vs. group administrator permissions.

**Dependencies**
- Data files: `/etc/group`, `/etc/gshadow`.
- Related commands referenced: `newgrp(1)`, `groupadd(8)`, `groupdel(8)`, `groupmod(8)`, `grpck(8)`.
- Uses classic `man`/`troff` macros (`.TH`, `.SH`, `.BR`, etc.) and localized prose.

**Integration role**
- Part of Shadow’s localized documentation set (`pt_BR`), helping Portuguese-speaking users/admins operate `gpasswd` correctly.
- Complements other account/group tooling docs by defining operational semantics around membership and password-gated group access.

**Risks / caveats**
- Header explicitly warns content may become outdated as Linux/kernel/libs evolve.
- Translation age and terminology may drift from current upstream option semantics.
- Security-sensitive area: misunderstandings around `-r`, `-R`, and `newgrp` enablement can lead to unintended group access behavior.

**Study notes**
- Distinguish clearly:
  - `-r`: removes group password.
  - `-R`: disables access via `newgrp`.
- Verify runtime behavior against current `gpasswd --help` / upstream English man page when doing implementation or policy work.
- If auditing docs quality, check consistency with current Shadow build flags and whether `SHADOWGRP` wording is still accurate in modern releases.

