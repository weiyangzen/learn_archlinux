# Research: sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/pkg_delete.log

Source group: `group-008258-a3ed2135b789`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/id.log`
- **Purpose**: Seed sample for legacy I/O log parsing of a simple no-arg command execution (`/usr/bin/id`).
- **Important symbols/config**:  
  - Header: `1603746837:millert:root::/dev/ttypb:24:80` (epoch, invoking user, runas user, empty runas group, tty, rows/cols).  
  - CWD: `/usr/src/local/millert/sudo/trunk/lib/eventlog/regress`.
- **Dependencies**: Legacy parser expecting 3-line record structure and colon-delimited header semantics.
- **Integration role**: Baseline fixture for command path-only cases and empty runas-group handling.
- **Risks**: Mis-parsing empty field (`::`) can shift column mapping.
- **Study notes**: Verify parser keeps empty group as empty string, not dropped/null-collapsed.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/less.log`
- **Purpose**: Fixture for command with argument and non-empty runas group.
- **Important symbols/config**:  
  - Header: `1611859113:bob:bob:ldap:/dev/console:24:80` (explicit group `ldap`).  
  - Command: `/usr/bin/less /etc/ldapd.conf`.
- **Dependencies**: Argument tokenization and preservation of command tail text.
- **Integration role**: Covers group-populated header variant plus file-argument command line.
- **Risks**: Parsers that split command incorrectly may lose `/etc/ldapd.conf`.
- **Study notes**: Confirm command line is treated as raw executed string, not re-tokenized destructively.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/ls.log`
- **Purpose**: Legacy seed for minimal command (`/bin/ls`) in OpenBSD-style tty naming (`/dev/ttyp3`).
- **Important symbols/config**: Empty runas group (`root::/dev/ttyp3`), standard `24:80` terminal size.
- **Dependencies**: Header parser compatibility with older tty device patterns.
- **Integration role**: Another low-complexity control sample to catch regressions in legacy format handling.
- **Risks**: Overfitting parser to `/dev/pts/*` only.
- **Study notes**: Keep tty parsing device-agnostic.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/mailq.log`
- **Purpose**: Seed for command-only invocation of administrative utility (`/usr/bin/mailq`).
- **Important symbols/config**: Same structural pattern; CWD `/home/millert`.
- **Dependencies**: No special args, relies on stable 3-line format.
- **Integration role**: Expands command corpus diversity without changing format complexity.
- **Risks**: Low; mainly useful for fixture breadth.
- **Study notes**: Good candidate for smoke tests validating fixture ingestion pipeline.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/make.log`
- **Purpose**: Fixture for longer command with flags and path argument.
- **Important symbols/config**:  
  - Command: `/usr/bin/make -C /usr/src/usr.bin/sort install`.  
  - CWD differs from `-C` target path.
- **Dependencies**: Correct retention of full argv-style string.
- **Integration role**: Tests command line length/complexity beyond single binary.
- **Risks**: Truncation or whitespace normalization can alter semantic command.
- **Study notes**: Compare stored command string byte-for-byte in regressions.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/pkg_add.log`
- **Purpose**: Seed for package-install action command with package argument.
- **Important symbols/config**: `/usr/sbin/pkg_add p5-PDF-API2`.
- **Dependencies**: Legacy record reader plus command argument preservation.
- **Integration role**: Exercises package-management command names and hyphenated arg tokens.
- **Risks**: Incorrect splitting around hyphens/port-style package naming.
- **Study notes**: Ensure parser does not apply shell-like transformations to plain stored line.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/pkg_delete.log`
- **Purpose**: Companion fixture to `pkg_add.log` for package removal flow.
- **Important symbols/config**: `/usr/sbin/pkg_delete chordpro`.
- **Dependencies**: Same as above; minimal arg handling.
- **Integration role**: Paired lifecycle-style command sample (install/remove) for corpus variety.
- **Risks**: Low; mostly regression coverage.
- **Study notes**: Useful for differential tests where only command string differs.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/printenv.log`
- **Purpose**: Seed for environment-inspection command under runas root.
- **Important symbols/config**: Header `testdude:root::...`; command `/usr/bin/printenv`.
- **Dependencies**: Parser must handle same legacy header with empty runas group.
- **Integration role**: Adds different invoking user and plugin-related CWD path context.
- **Risks**: If tests assume fixed usernames, fixture diversity may expose brittle assertions.
- **Study notes**: Validate tests key off fields semantically, not hardcoded user names.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/smtpctl.log`
- **Purpose**: Newer-style tty/size variant fixture (`/dev/pts/4`, `64:128`) with argumented admin command.
- **Important symbols/config**: `/usr/sbin/smtpctl remove 272a4d27e1fd732e`.
- **Dependencies**: Compatibility with wider terminal dimensions and `pts` tty naming.
- **Integration role**: Ensures parser handles non-24x80 dimensions and multi-arg command.
- **Risks**: Parsers with implicit 24x80 assumptions or fixed tty patterns may fail.
- **Study notes**: Add explicit assertions for tty + geometry parsing, not just command extraction.

### `sources/base-system/sudo/lib/iolog/regress/corpus/seed/log_legacy/vi.log`
- **Purpose**: Fixture for interactive editor command with target config file argument.
- **Important symbols/config**: `/usr/bin/vi /etc/nsswitch.conf`; header uses `/dev/pts/0`.
- **Dependencies**: Same legacy 3-line format, argv preservation.
- **Integration role**: Represents interactive-style command entry in corpus.
- **Risks**: None format-specific; mostly command diversity.
- **Study notes**: Combined with `less.log` helps test parsing of editor/pager commands with file args.

