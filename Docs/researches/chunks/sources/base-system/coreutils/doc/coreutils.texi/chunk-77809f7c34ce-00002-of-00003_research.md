# Chunk Research Report

- Source: `sources/base-system/coreutils/doc/coreutils.texi`
- Chunk: `chunk-77809f7c34ce-00002-of-00003`
- Byte range: `262144-524288`
- Scope note: This report covers only content visible in this byte slice. The chunk starts mid-`tr` documentation and ends mid-`stty` input-settings list.

## 1. Chunk Overview

This slice is Texinfo manual source (documentation, not executable code) for GNU Coreutils. In this chunk, the manual spans:

- End of `tr` examples (partial continuation from previous chunk).
- Complete sections for `expand` and `unexpand`.
- Large contiguous body of command docs from:
  - `ls`/`dir`/`vdir`/`dircolors`
  - `cp`, `dd`, `install`, `mv`, `rm`, `shred`
  - `link`, `ln`, `mkdir`, `mkfifo`, `mknod`, `readlink`, `rmdir`, `unlink`
  - `chown`, `chgrp`, `chmod`, `touch`
  - `df`, `du`, `stat`, `sync`, `truncate`
  - `echo`, `printf`, `yes`, `false`, `true`, `test`, `expr`
  - `tee`, `basename`, `dirname`, `pathchk`, `mktemp`, `realpath`
  - `pwd`, and beginning of `stty` (through part of `Input settings`).

Observed structure count in this chunk:

- `@node` entries: 73
- `@section` command entries: 44 commands
- `@exitstatus` markers: 33

## 2. Visible APIs / CLI Contracts

## 2.1 Command-level API surface visible

The following command interfaces are documented in this chunk (section-level):

- `expand`, `unexpand`
- `ls`, `dir`, `vdir`, `dircolors`
- `cp`, `dd`, `install`, `mv`, `rm`, `shred`
- `link`, `ln`, `mkdir`, `mkfifo`, `mknod`, `readlink`, `rmdir`, `unlink`
- `chown`, `chgrp`, `chmod`, `touch`
- `df`, `du`, `stat`, `sync`, `truncate`
- `echo`, `printf`, `yes`
- `false`, `true`, `test`, `expr`
- `tee`
- `basename`, `dirname`, `pathchk`, `mktemp`, `realpath`
- `pwd`, `stty` (partial)

## 2.2 High-density option families captured here

This chunk contains a dense option contract set, including:

- `ls` behavior dimensions:
  - file inclusion (`-a/-A/-I/--ignore/--hide`)
  - metadata (`-l/-n/-o/-g/-G/--author/-Z/-s`)
  - sorting (`-t/-S/-X/-U/-v/-f/-r/--group-directories-first`)
  - formatting (`-1/-C/-m/-x/-w/-T/--zero`)
  - display features (`--color`, `--hyperlink`, `--indicator-style`, `--dired`)
  - timestamp and quoting policy (`--time-style`, `--quoting-style`, `-b/-N/-Q`)
- Recursive and symlink policies across file tree operations:
  - `cp` traversal/dereference: `-H/-L/-P/-R/-r`, `--preserve*`, `--reflink`, `--sparse`, `--update`
  - destructive/transform commands with root safety toggles (`rm/chown/chgrp/chmod` preserve-root families)
- Conversion/format interfaces:
  - `dd` operands (`if/of/ibs/obs/bs/cbs/skip/seek/count/status/conv/iflag/oflag`)
  - `stat` format string APIs (`--format`, `--printf`, `--terse`, `%` directives)
  - `printf` C-like formatting and escape processing
- Path and canonicalization interfaces:
  - `readlink` canonicalization modes (`-f/-e/-m`)
  - `realpath` logical/physical/no-symlink and relative output controls (`--relative-to`, `--relative-base`)
  - `pathchk` validity/portability checks
- Temporary object creation semantics via `mktemp` (`-d/-q/-u/-p/--tmpdir/--suffix/-t`).

## 2.3 Explicit option interaction rules (control contracts)

Documented precedence/implied behavior examples in this slice:

- `unexpand -t` implies `-a`; `--first-only` overrides `-a`.
- `ls --dired` implies long format and disables hyperlinks; it takes precedence over previously selected output format/hyperlink mode.
- `ls --zero` implies `--show-control-chars`, disables color, and uses no quoting style.
- `cp` states that last of conflicting dereference/traversal options silently wins.
- `cp --debug` implies `--verbose`.
- `cp --no-clobber` documented as deprecated and with distinct exit-status semantics vs newer `--update=` modes.
- `dd status=` uses “last one wins” precedence when repeated.
- `pwd`: if both `-L` and `-P` are specified, last one wins.

## 3. Visible Config/Data Surfaces

## 3.1 Environment variables referenced in this chunk

Observed env-var surface:

- Locale and collation/format behavior: `LC_ALL`, `LC_COLLATE`, `LC_CTYPE`, `LC_NUMERIC`, `LC_TIME`
- Size output defaults: `BLOCK_SIZE`, `BLOCKSIZE`, `DF_BLOCK_SIZE`
- Display/layout and style: `COLUMNS`, `TABSIZE`, `TIME_STYLE`, `QUOTING_STYLE`, `LS_COLORS`
- Path/session context: `PWD`, `TMPDIR`, `TZ`, `SHELL`
- Standards/compat controls: `POSIXLY_CORRECT`, `_POSIX2_VERSION`

## 3.2 Data grammars and structured inputs visible

This chunk documents several mini-grammars:

- Tab stop lists for `expand`/`unexpand`, including GNU `/N` and `+N` trailing patterns.
- Shell glob-style ignore patterns in `ls --ignore/--hide`.
- `dd` conversion/flag comma lists and byte-size operands.
- Time style selectors (`ls --time-style`, `du --time-style`) and date-format references.
- `stat` directive format language (`%a`, `%A`, `%C`, `%N`, etc., depending on mode).
- `pathchk` portability rule set driven by POSIX minima.
- `mktemp` template grammar (`X` run requirements, suffix constraints, absolute/relative restrictions).
- `realpath` canonicalization mode matrix (`-E/-e/-m`, `-L/-P/-s`, relative-to/base).
- `test` operators grouped into file-type/permission/characteristic/string/numeric/connective families.

## 4. Control Flow / Behavioral Logic (Documentation-level)

Because this is documentation source, control flow here means user-visible behavior transitions and decision logic.

## 4.1 Listing and formatting flow (`ls` family)

- Default behavior varies by output target (terminal vs non-terminal): columnar vs line output, quoting/control-char handling.
- Sorting defaults and mode shifts are explicit (`name` default; `-t`, `-S`, `-X`, `-v`, `-U`, etc. alter key).
- `--dired` adds machine-readable offset trailer lines (`//DIRED//`, `//SUBDIRED//`, `//DIRED-OPTIONS//`) enabling downstream parsers (e.g., Emacs) to map filenames robustly.
- Quoting and escaping influence byte offsets in dired output; docs explicitly warn consumers to pin quoting style if parsing.

## 4.2 Copy/move/remove traversal flow

- `cp` describes recursive descent behavior, symlink handling choices, metadata preservation paths, sparse/reflink strategy, and update/no-clobber control branches.
- `mv` describes same-filesystem rename vs fallback behavior and `--no-copy` constraint.
- `rm` includes interactive policy tiers (`-i`, `-I`, `--interactive=WHEN`), recursion, mount boundary guard (`--one-file-system`), and root-protection branch (`--preserve-root` vs override).

## 4.3 Canonicalization and path-resolution flow

- `readlink`: default “readlink mode” vs canonicalization mode (`-f/-e/-m`).
- `realpath`: canonicalization defaults, logical vs physical symlink resolution ordering, optional non-filesystem-only normalization (`-s` with `-m`), and relative path emission rules.
- The `realpath` examples section gives concrete behavior for combining `--relative-to` and `--relative-base` with constraint that `DIR1` must be under `DIR2`.

## 4.4 Temporary-file safety flow (`mktemp`)

- Docs contrast insecure historical PID-based naming with `mktemp`-based creation.
- `-u/--dry-run` explicitly called inherently unsafe due to TOCTOU window.
- Template validation constraints and directory selection order (`--tmpdir`, `TMPDIR`, fallback `/tmp`) are defined as deterministic selection flow.

## 4.5 `stty` mode/config flow (partial)

Visible logic includes:

- No settings -> print changed-from-`sane` state summary.
- `-a` human-readable full dump vs `-g` reusable machine form (not combinable with line settings).
- Device-target override via `--file` and rationale around tty open behavior.
- Beginning of control/input setting toggles, with many flags “may be negated” and some marked Non-POSIX.

## 5. Dependencies and Couplings

## 5.1 Intra-manual dependencies

The chunk has extensive cross-node coupling via `@ref/@xref/@pxref`, including references to:

- `Common options`, `Block size`, `File timestamps`, `Symbolic Modes`, `Mode Structure`
- `Treating / specially`, `Traversing symlinks`, `Standards conformance`
- command nodes such as `date invocation`, `rm invocation`, `realpath invocation`, `dircolors invocation`, `ln invocation`, `sync invocation`, `printf invocation`
- external/manual references like libc and bash manual nodes in specific contexts.

## 5.2 External runtime dependencies described

Behavior is documented as dependent on:

- Filesystem semantics (symlink handling, recursion, sparse files, reflink availability).
- Security labeling support (SELinux/SMACK context options and warnings).
- Locale and timezone configuration.
- Terminal interface availability for `stty` (POSIX terminal interface requirement).

## 6. Risks and Caveats Visible in this Chunk

## 6.1 Security and data-loss risks

- `mktemp` section explicitly documents race-condition risk in legacy temp-name patterns and unsafe use of `--dry-run` names.
- `rm --no-preserve-root` and recursive operations are documented as high-risk path.
- Recursive ownership/permission changes (`chown/chgrp/chmod -R`) include root-protection switches and symlink traversal caveats.
- `shred` caveats note storage/FS realities where secure overwrite assumptions may fail.

## 6.2 Portability and standards risks

- Multiple commands document obsolete/deprecated syntaxes (`expand/unexpand` old tabs syntax, `touch` old time syntax, `cp --no-clobber`, `mktemp -t`).
- Non-POSIX flags are explicitly marked in `stty` subsections (`cmspar`, `crtscts`, `cdtrdsr`).
- `POSIXLY_CORRECT` changes defaults/diagnostic behavior in several command docs.

## 6.3 Parser/consumer risks

- `ls --dired` offsets are byte-position sensitive to quoting style; environment-selected styles can break naive consumers.
- NUL-terminated modes (`--zero`) are required for robust machine parsing where filenames may contain newlines/control chars.

## 7. Unresolved Cross-Chunk References

Chunk-local unresolved points (cannot be closed without adjacent byte ranges):

- Start boundary: chunk opens in the middle of `tr` examples; complete surrounding `tr` narrative/options are split with previous chunk.
- End boundary: chunk terminates mid-`stty` `Input settings` subsection at `ixon` description; remaining input/local/output/special settings continue in next chunk.
- Many `@xref` targets resolve outside this slice (same file other ranges and external manuals), so this chunk alone cannot validate final consistency of all referenced definitions.

## 8. Notes for Merge Stage

When merging per-file reports later:

- Preserve the boundary facts above (mid-`tr` start, mid-`stty` end) so no false completeness is claimed.
- Consolidate repeated option-pattern logic across commands (`dereference`, recursive traversal, preserve-root, formatting env vars) into shared semantic sections to avoid duplication.
- Keep `mktemp` and `rm/chown/chgrp/chmod` warnings prominent; they carry the strongest operational risk signal in this slice.
