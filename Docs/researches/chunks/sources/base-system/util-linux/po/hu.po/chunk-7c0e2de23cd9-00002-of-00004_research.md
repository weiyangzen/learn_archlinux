## `sources/base-system/util-linux/po/hu.po` (chunk `262144-524288`)
### Purpose
Hungarian localization data for util-linux CLI tools. This chunk is heavily focused on user-facing strings for authentication/session tools (`login`, `su`, `sulogin`, `newgrp`), filesystem/device tools (`blkid`, `findmnt`, `lsblk`, `wipefs`, `fstrim`, `blkdiscard`, `blkzone`), scheduling/process tools (`chrt`, `taskset`, `ionice`, `uclampset`), and diagnostics/logging (`dmesg`, `logger`, `lsfd`, `lslocks`, `hwclock`, etc.).

### Important symbols/configuration in this chunk
- `msgid` / `msgstr`: source English vs Hungarian translation.
- `#, c-format`: format-string entries requiring exact placeholder compatibility (`%s`, `%d`, `%<PRI...>`, etc.).
- `#, fuzzy`: translation flagged as uncertain/outdated; many entries in this chunk are fuzzy.
- `msgid_plural` + `msgstr[0]/[1]`: plural handling entries appear and some are still empty.
- Source references like `#: login-utils/login.c:...` map each string to code locations, useful for auditing behavior by command/module.
- Translator notes (`TRANSLATORS:`) indicate formatting constraints and semantic context.

### Dependencies
- GNU gettext toolchain conventions (`.po` source, compiled `.mo` at build/install time).
- Runtime use via util-linux binaries calling gettext-enabled message paths.
- Strong coupling to upstream C source option/help text and error paths; when source strings change, this file must be updated/revalidated.

### Integration role
- Provides localized help/usage/error output across a large surface of util-linux commands.
- Affects operational clarity in sensitive flows (login/auth failures, privilege/session handling, destructive storage operations).
- Serves both interactive UX and script-facing text output for Hungarian locale users.

### Risks observed in this chunk
- High `fuzzy` density suggests stale or machine-carried translations likely needing human review.
- Multiple empty `msgstr` (including plural slots) imply fallback-to-English or incomplete localization.
- Format-string safety risk: any mismatch in placeholders/order/type can cause runtime formatting errors or incorrect output.
- Semantic risk in security/destructive commands: misleading translation of options like `--force`, `--no-pty`, `--all`, `--dry-run`, etc. could cause operator mistakes.

### Study notes
- Prioritize QA by severity:
  1. `c-format` + `fuzzy` entries.
  2. Security/authentication and destructive-storage command messages.
  3. Usage/help blocks where option semantics must stay precise.
- Run `msgfmt --check` and format-placeholder validation during CI for this locale file.
- Use source refs in this chunk to review command behavior alongside translation intent, especially for `login-utils/*`, `sys-utils/*`, and `misc-utils/*` help/error paths.
