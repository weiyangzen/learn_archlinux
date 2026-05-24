# Research: sources/multimedia/ffmpeg/compat/windows/mswindres

Source group: `group-023276-5a9629a3cc07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/compat/windows/makedef`

**Purpose**
- Generates a Windows-style `EXPORTS` list from a GNU-style version script plus object files.
- Bridges FFmpeg’s symbol visibility model to MSVC/COFF toolchains.

**Important symbols/configuration**
- `mktemp()` shim: non-POSIX fallback name generator (`"${2%%XXX*}.${HOSTNAME}.${UID}.$$"`).
- Inputs: `vscript` (version script) + object files; hard-fails if missing.
- Tool selection:
  - Archive creation: `$AR rcs` or `lib.exe`.
  - Symbol dump: `$NM --defined-only -g` or `dumpbin.exe -linkermember`.
- Windows/ABI knobs:
  - `LDFLAGS` check for `machine:arm64ec` changes `lib.exe` machine flag and `dumpbin` member mode.
  - `EXTERN_PREFIX` stripped from symbol names.
- Parsing behavior:
  - Only `global:` section entries are collected; stops at `local:`.
  - Wildcards `*` transformed to regex-like `.\+`.
  - Filters out `$entry_thunk`/`$exit_thunk`.
- Output: prints `EXPORTS`, then sorted/uniq symbol lines.

**Dependencies**
- POSIX shell utilities: `grep`, `sed`, `cut`, `tr`, `tail`, `sort`, `uniq`.
- Windows tools in PATH: `lib.exe`, `dumpbin.exe` (or GNU `ar`/`nm` via env vars).

**Integration role**
- Build-time helper for producing `.def`-style exports used when linking FFmpeg DLLs on Windows.

**Risks**
- Uses `eval` for `$NM` and option expansion; malformed env/input could cause shell injection in hostile environments.
- Regex conversion is simplistic (`*` only), may mismatch complex version-script patterns.
- Temp filename generation is weak vs real `mktemp` (collision risk).
- Parsing relies on formatting conventions in version scripts and tool output.

**Study notes**
- Verify expected version-script grammar used by FFmpeg (`global:`/`local:` blocks).
- Check ARM64EC path correctness (`-linkermember:32`) against current MSVC tool output.
- Compare generated exports against Linux symbol map for drift.

---

## `sources/multimedia/ffmpeg/compat/windows/mslink`

**Purpose**
- Wrapper to prefer `link` located beside detected `cl` compiler, with fallback to `link.exe` in PATH.

**Important symbols/configuration**
- `LINK_EXE_PATH=$(dirname "$(command -v cl)")/link`
- Executes `"$LINK_EXE_PATH" $@` if executable, else `link.exe $@`.
- Exits with wrapped linker’s status.

**Dependencies**
- `command -v`, `dirname`, executable `cl`, and Microsoft linker binary.

**Integration role**
- Stabilizes tool resolution in mixed environments (multiple Visual Studio installs / PATH conflicts) during FFmpeg Windows linking.

**Risks**
- Unquoted `$@` forwarding may alter argument grouping when args contain spaces/shell metacharacters.
- Assumes `cl` exists and adjacent `link` is the intended linker.

**Study notes**
- Replace `$@` with `"$@"` for safer argument forwarding.
- Validate behavior when using clang-cl or custom toolchain shims.

---

## `sources/multimedia/ffmpeg/compat/windows/mswindres`

**Purpose**
- Emulates `windres`-like interface while invoking Microsoft `rc.exe` to compile `.rc` resources.

**Important symbols/configuration**
- `--version` path maps to `rc.exe -?`.
- Accepts `-D*`, `-I*`, optional `-o output.o`, `input.rc [output.o]`.
- Builds `EXTRA_OPTS` with:
  - `-Dfoo` -> `-dfoo`
  - `-Ipath` -> `-ipath`
  - always adds `-nologo`
- Output selection: explicit `-o` overrides positional output.
- Final invocation: `rc.exe "$@" -fo "$OUT" "$IN"` after `eval set -- $EXTRA_OPTS`.

**Dependencies**
- `rc.exe`, `sed`, POSIX shell.

**Integration role**
- Build compatibility shim so Unix-style build scripts can drive Windows resource compilation in FFmpeg.

**Risks**
- `eval set -- $EXTRA_OPTS` can mis-handle special characters and is injection-prone with untrusted flags.
- Parsing only handles concatenated `-Dfoo`/`-Ipath`, not split forms (`-D foo`).
- Escaping strategy for spaces is fragile.

**Study notes**
- Audit caller patterns in FFmpeg build scripts to confirm only supported flag styles are used.
- Consider robust arg accumulation without `eval` (array-safe approach not portable in `/bin/sh`, but safer quoting patterns are possible).

