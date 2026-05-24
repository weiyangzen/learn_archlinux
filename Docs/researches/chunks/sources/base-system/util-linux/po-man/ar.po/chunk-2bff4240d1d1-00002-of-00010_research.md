## Chunk Notes — `sources/base-system/util-linux/po-man/ar.po` (chunk-2bff4240d1d1-00002-of-00010)

### Purpose
This chunk is Arabic localization data (`msgid`/`msgstr`) for util-linux manpages, not executable logic.  
It translates documentation for many tools, especially:
- `sfdisk` (large portion: options, input formats, backup/restore, GPT/MBR behavior)
- `swaplabel`, `terminal-colors.d`, `libblkid`, `libuuid` APIs
- login/account tools (`chfn`, `chsh`, `last`, `login`, `lslogins`, `newgrp`, `nologin`, `runuser`, `su`)

### Important Symbols / Configuration Patterns
- gettext PO structure:
  - `msgid` (source English), `msgstr` (Arabic translation)
  - source references like `#: ../disk-utils/sfdisk.8.adoc:...`
  - formatting hints like `#, no-wrap`
- Translator constraints are present and important:
  - e.g. “Keep `{plus}` untranslated”, “Keep `{asterisk}` untranslated”
- Many safety/behavioral config keywords must stay exact in docs:
  - env vars: `NO_COLOR`, `BLKID_FILE`, `BLKID_CONF`, `LOGIN_*`, `ENV_*`
  - option names: `--move-data`, `--no-reread`, `--no-tell-kernel`, `--pty`, etc.
  - file paths: `/etc/login.defs`, `/etc/terminal-colors.d`, `/var/log/wtmp`, PAM config paths

### Dependencies and Integration Role
- Depends on util-linux manpage AsciiDoc sources (`*.adoc`) and gettext localization pipeline.
- Integrates into manpage build/distribution to provide Arabic docs for system/admin commands.
- Cross-module coverage indicates this PO file is a centralized translation asset across util-linux subsystems (disk, auth/login, libraries).

### Risks
- **High impact mistranslation risk** in destructive command docs (`sfdisk --delete`, `--discard-free`, `--move-data`) could cause operational mistakes.
- Placeholder/markup corruption risk (`{plus}`, backslashes, `*...*`, option dashes) can break rendered formatting or alter meaning.
- Terminology consistency risk across related tools (`su`/`runuser`/`login`, UUID/libuuid APIs) may confuse operators.
- Chunk starts mid-text, so entry boundary integrity cannot be fully validated from this slice alone.

### Study Notes
- Prioritize review of translated warnings/cautions and irreversible-operation text.
- Validate all literal tokens (options, env vars, paths, UUID formats, regex/operator syntax) are preserved verbatim.
- Check consistency for security-related semantics (PAM behavior, authentication retries, TIOCSTI notes).
- Since this is a partial chunk, full-file QA should include PO syntax checks and glossary consistency across all chunks.
