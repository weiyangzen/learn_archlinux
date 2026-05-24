# Research: sources/base-system/gawk/pc/awklib/igawk.awk

Source group: `group-002140-0bc9dfbcbb88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/pc/awklib/igawk`
- **Purpose**: Shell wrapper that emulates `gawk` invocation while adding preprocessing for `@include` directives.
- **Key flow**: Parses CLI flags, collects program text and `-f/--file` inputs into temp source (`$igs`), runs `gawk -f igawk.awk` to expand includes into `$ige`, then `eval gawk -f '$ige' $opts -- "$@"`.
- **Important symbols/config**:  
  - `igs`, `ige`: temp files under `${TMP:-/tmp}`.  
  - `opts`: rebuilt option string (notably `-v`, `-F`, `-W*`, `--*` variants).  
  - `trap 'rm -f $igs $ige' 0 2 15`: cleanup on exit/INT/TERM.
- **Dependencies**: `/bin/sh`, `gawk`, `sed`, writable temp directory, companion `igawk.awk`.
- **Integration role**: Entry point users call instead of raw `gawk`; delegates include-resolution to AWK script then runs generated flattened program.
- **Risks/quirks**:  
  - Uses `eval` with assembled option strings; quoting/injection risk if hostile arguments are passed.  
  - Trap omits SIGHUP/QUIT (commented old trap shows broader intent).  
  - Temp filename pattern (`igs$$`) is predictable.
- **Study notes**: Option normalization logic is the core compatibility layer; include expansion itself is intentionally separated into `igawk.awk`.

## `sources/base-system/gawk/pc/awklib/igawk.awk`
- **Purpose**: Preprocessor that reads AWK source, resolves `@include` directives, and prints expanded program to stdout.
- **Important symbols/config**:  
  - `pathto(file)`: resolves include targets; absolute/relative path handling via `AWKPATH`.  
  - `AWKPATH` from `ENVIRON`, split with `;` delimiter; empty entries mapped to `"."`.  
  - `input[]` + `stackptr`: explicit include stack (iterative DFS-like processing).  
  - `processed[]`: de-dup map to avoid re-including same resolved file.
- **Dependencies**: GNU awk runtime features (`ENVIRON`, `getline`, associative arrays, `tolower`), include files reachable through `AWKPATH`.
- **Integration role**: Called by `igawk` wrapper to transform mixed inline/program-file input into a single flattened AWK script file.
- **Risks/quirks**:  
  - Path separator assumption is `;` (PC-style), not `:`.  
  - Missing include only logs to stderr and continues (non-fatal).  
  - Duplicate include warning references first includer, but processing continues.
- **Study notes**: The script is non-recursive in implementation (manual stack), which avoids deep call recursion and keeps include handling deterministic.

## `sources/base-system/gawk/pc/awklib/igawk.bat`
- **Purpose**: Windows batch shim to invoke the shell script version.
- **Important symbols/config**: `@sh igawk %1 ... %9` forwards first nine positional args to `sh`.
- **Dependencies**: `sh` must be available in PATH on Windows environment; `igawk` script must be discoverable.
- **Integration role**: Compatibility launcher for DOS/Windows users in this `pc/awklib` layout.
- **Risks/quirks**: Limited to `%1`–`%9`; arguments beyond 9 are dropped. Quoting behavior depends on `cmd.exe` and `sh` interop.
- **Study notes**: Minimal bridge file; all substantive behavior remains in `igawk` + `igawk.awk`.

