## `sources/base-system/util-linux/po-man/ar.po` (chunk 4/10)

### Purpose
This chunk is part of the Arabic gettext catalog for util-linux man pages. It maps English `msgid` strings to Arabic `msgstr` translations for CLI documentation.

### Important Symbols / Configuration
- Core PO constructs: `msgid`, `msgstr`, translator comments, source refs like `#: ../misc-utils/kill.1.adoc:63`.
- Formatting controls: `#, no-wrap`, inline roff/asciidoc markup (`*--option*`, `_arg_`, backticks, escaped newlines).
- Placeholder/special-token sensitivity: `{plus}`, `{colon}`, `\x`, `KiB/MiB`, `PID:inode`, RFC references, kernel-version notes.
- Command sections covered in this chunk include large option blocks for:
  - `hardlink`, `kill`, `lastlog2`, `logger`, `look`, `lsblk`, `lsclocks`, `lslocks`, `mcookie`, `namei`, `pipesz`, `rename`, `uuidd`, `uuidgen`, `uuidparse`, `waitpid`, `whereis`, `wipefs`, `chrt`, `coresched`, `ionice` (truncated at end of chunk).

### Dependencies
- Upstream util-linux manpage sources (`*.adoc`) referenced by line.
- gettext/po processing in the manpage build pipeline.
- Accurate CLI semantics from util-linux binaries and kernel/API behavior described in docs.

### Integration Role
This file localizes man-page text for Arabic users in base-system packaging. It sits between upstream English docs and rendered localized man output, so translation fidelity directly affects operational guidance.

### Risks
- Semantic drift in safety-critical text (signals, filesystem wiping, scheduling, permissions, kernel constraints).
- Placeholder/markup corruption can break rendering or change meaning.
- Version-specific claims (e.g., kernel support levels) can go stale.
- High option density increases chance of subtle mistranslation (`--force`, `--no-act`, policy flags, defaults).
- Chunk is partial (starts/ends mid-flow), so consistency checks must be done against adjacent chunks.

### Study Notes
- This chunk is documentation-heavy and operationally sensitive; prioritize review of:
  - destructive command warnings (`wipefs`, `rename`, `hardlink`),
  - process/signal semantics (`kill`, `waitpid`),
  - scheduler policy details (`chrt`, `coresched`, `ionice`),
  - machine-parsable output guarantees (`lsblk`, `lslocks`, `logger`).
- Treat tokens, examples, and option names as immutable unless clearly intentional.
