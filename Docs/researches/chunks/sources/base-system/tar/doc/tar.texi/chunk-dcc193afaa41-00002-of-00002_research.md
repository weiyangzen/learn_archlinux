## `sources/base-system/tar/doc/tar.texi` (CHUNK `dcc193afaa41-00002-of-00002`)

**Purpose in this chunk**
- This is the second half of GNU tar’s Texinfo manual, covering advanced usage and operational guidance rather than runtime code.
- Major topical blocks here: scripted backup/restore config, file/member selection, exclusion/wildcards, name transformation, archive formats, compression, sparse handling, portability, multi-volume/tape workflows, labels/verification, and reliability/security guidance.
- Ends with appendices (changes, recipes, help-format tuning, internals references, license, indexes).

**Important symbols / configuration surfaced**
- Backup-script variables and hooks: `ADMINISTRATOR`, `BACKUP_HOUR`, `TAPE_FILE`, `BACKUP_DIRS`, `BACKUP_FILES`, `RSH`, `RSH_COMMAND`, `VOLNO_FILE`, `XLIST`, `DUMP_BEGIN/END`, `RESTORE_BEGIN/END`, `MT_*` hook functions.
- File/member selection and parsing controls: `--file/-f`, `--files-from/-T`, `--null`, `--verbatim-files-from`, `--unquote`, `--no-unquote`, `--add-file`.
- Exclusion and pattern controls: `--exclude*`, `--exclude-vcs`, `--exclude-vcs-ignores`, `--exclude-caches*`, `--exclude-tag*`, `--wildcards`, `--anchored`, `--ignore-case`, `--wildcards-match-slash`.
- Name rewrite and path safety controls: `--strip-components`, `--transform/--xform`, `--show-transformed-names`, `--absolute-names/-P`, `-C/--directory`.
- Format/metadata controls: `--format={v7,ustar,gnu,posix}`, `--pax-option`, `--numeric-owner`, `--same-owner`, `--same-permissions`.
- Compression and sparse controls: `-z/-j/-J`, `--zstd`, `--auto-compress`, `-I/--use-compress-program`, `--sparse`, `--sparse-version`, `--hole-detection`.
- Tape/multi-volume controls: `-M/--multi-volume`, `-L/--tape-length`, `-F/--new-volume-script`, `--volno-file`, `-V/--label`, `--test-label`, `-b/--blocking-factor`, `-B`, `-i`.

**Dependencies and external tools mentioned**
- Core tools/utilities: `mt`, `rsh`/`ssh`, remote `rmt`, `find`, `dd`, `cksum`.
- Compression programs: `gzip`, `bzip2`/`lbzip2`, `xz`, `lzip`, `lzma`, `lzop`, `zstd`, `compress`.
- Recovery/auxiliary utilities: `tarcat`, `xsparse`, optional custom filter scripts via `--use-compress-program` (e.g., `gpg` pipeline).
- Environment/config touchpoints: `TAPE`, `TAR_OPTIONS`, `POSIXLY_CORRECT`, `ARGP_HELP_FMT`, `TMPDIR`, and volume-script env vars like `TAR_VOLUME`, `TAR_FD`.

**Integration role in repository**
- This file is authoritative user/developer documentation for GNU tar behavior, including option semantics, compatibility, and safety expectations.
- It is tightly cross-referenced with other manual parts via `@ref`, `@node`, and `@include` (`parse-datetime.texi`, `recipes.texi`, `intern.texi`, etc.), so it acts as a central doc hub rather than standalone text.
- It likely informs tests/docs consistency for CLI behavior and backward-compatibility messaging.

**Risks / caveats highlighted by the text**
- High footgun potential with `--absolute-names` and `--dereference`, especially on untrusted archives/live trees.
- Portability traps across formats (`v7`/`ustar` limits vs GNU/PAX extensions), especially large files, timestamps, long names, sparse and multivolume members.
- Data-loss risk in tape positioning, multi-volume handling, and archive modification on non-seekable media.
- Compression limitations: compressed archives are not append/update/delete friendly and are more corruption-sensitive.
- Several `@FIXME`/`@UNREVISED` markers indicate sections with historical or possibly stale narrative details.

**Study notes**
- Treat this chunk as policy/spec documentation, not implementation logic; pair it with option parsing and archive-format code for behavior verification.
- Prioritize reading around: wildcard defaults changes, PAX keyword handling, sparse recovery workflow, and reproducibility recipe flags.
- Because this is chunk 2/2 and begins mid-sentence, full context for earlier backup-script intro and prior chapters is in chunk 1.
