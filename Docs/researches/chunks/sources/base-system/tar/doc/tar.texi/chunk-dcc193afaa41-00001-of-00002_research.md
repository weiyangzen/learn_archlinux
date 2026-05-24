## CHUNK Notes: `tar.texi` (chunk `00001/00002`)
Source: [`/home/sansha/Github/learn_archlinux/sources/base-system/tar/doc/tar.texi`](/home/sansha/Github/learn_archlinux/sources/base-system/tar/doc/tar.texi)

### Purpose
Authoritative Texinfo manual source for GNU tar.  
This chunk covers:
- front matter/license/menus/index setup,
- introductory + tutorial chapters,
- invocation syntax and full option/operation reference tables,
- operational chapters (create/list/extract/append/update/concatenate/delete/compare),
- backup/incremental concepts,
- extraction/metadata/security-related behaviors.

### Important symbols and configuration
- Texinfo/document setup: `@setfilename`, `@settitle`, `@documentencoding UTF-8`, `@smallbook`, `@finalout`.
- Included config fragments: `@include version.texi`, `rendition.texi`, `value.texi`.
- Index wiring: `@defcodeindex op/kw`, `@syncodeindex ... cp` (unifies multiple indices).
- Maintenance workflow notes embedded in comments:
  - run `make check-options` to verify option docs coverage,
  - run `make master-menu` to regenerate master menu.
- Core environment/config variables documented:
  - `TAR_OPTIONS`, `TAPE`, `VERSION_CONTROL`, `SIMPLE_BACKUP_SUFFIX`,
  - checkpoint/to-command envs like `TAR_ARCHIVE`, `TAR_CHECKPOINT`, `TAR_SUBCOMMAND`, etc.
- Many option semantics captured here, including positional options, warning classes, deprecations (`-o` dual meaning), and extraction safety options (`--one-top-level`, `--restrict`, `--keep-*`, etc.).

### Dependencies
- Texinfo toolchain for rendering (`make dvi`, Info output).
- Cross-manual references to GNU docs (coreutils/date parsing, etc.).
- Runtime behavior references to external tools/programs: compressors (`gzip`, `xz`, `zstd`, etc.), pagers (`less`), shell commands, remote tools (`rmt`, `rsh`), scripts invoked by checkpoint/`--to-command`.

### Integration role
- Serves as canonical behavior contract for GNU tar CLI semantics.
- Feeds generated manual artifacts (Info/manual pages context; manual states Texinfo is authoritative).
- Connects user-facing behavior, examples, defaults, warnings, and edge-case handling to tar implementation and packaging/build docs.

### Risks / quality flags in this chunk
- Many `@FIXME{...}` and `@UNREVISED{}` markers indicate known unfinished or stale sections.
- Historical/version-specific notes can drift from current implementation if not synchronized.
- Large option matrix + positional semantics are error-prone for users and maintainers.
- Security-sensitive guidance exists (untrusted archives, overwrite behavior, symlink handling); unclear/outdated wording here can cause unsafe usage.
- Chunk ends mid-section (`Backup Parameters`), so backup-script details are incomplete in this view.

### Study notes
- High-value sections to map against code/tests:
  1. `Option Summary` + `Position-Sensitive Options` (behavioral truth table).
  2. Warning system (`--warning=*` classes/defaults).
  3. Extraction overwrite/symlink/permissions logic.
  4. Incremental backup (`--listed-incremental`, snapshot semantics, `--check-device`).
- For doc maintenance, prioritize resolving `FIXME/UNREVISED`, then rerun menu/options consistency checks.
