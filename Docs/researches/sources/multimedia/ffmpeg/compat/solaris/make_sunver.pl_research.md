# Research: sources/multimedia/ffmpeg/compat/solaris/make_sunver.pl

Source group: `group-023274-278b0ccf6874`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/compat/solaris/make_sunver.pl`

### Purpose
Converts a GNU linker version script into a Solaris/Sun `mapfile`-style version script by expanding symbol patterns against real exported symbols from provided `.o`/`.a` inputs. It preserves traceability by emitting commented original patterns and matched concrete symbols.

### Important Symbols / Configuration
- `LC_ALL`, `LANG` forced to `C` for stable tool output parsing.
- Inputs:
  - `$symvers`: GNU-style version script path (first arg).
  - `@ARGV`: object/archive inputs.
- Key state:
  - `%sym_hash`: collected eligible global symbols.
  - `@OBJECTS`, `@SHAREDOBJS`: archives are omitted when matching `.so` exists (`.a` -> `.so`).
  - `$glob`: current pattern mode (`glob`, `cxx`, `ign`).
  - `$in_extern`: tracks `extern "C++"` blocks (commented out for Sun ld compatibility).
  - `$current_version`, `$matches_attempted`, `$matched_symbols`: per-version match tracking.
- Tool paths/vars:
  - Native preferred: `/usr/ccs/bin/elfdump`.
  - Fallback: `readelf -s -W`.
  - Demangler: `$ENV{CXXFILT}` or `c++filt` (must be GNU; script enforces this).

### Dependencies
- Perl modules: `FileHandle`, `IPC::Open2`.
- External binaries:
  - `elfdump` (Solaris native) or GNU `readelf`.
  - GNU `c++filt` for demangled C++ matching.
- Assumes specific output formats from these tools; parser is strict.

### Integration Role
Part of FFmpeg Solaris compatibility tooling (`compat/solaris`): bridges GNU symbol-versioning syntax to Sun linker mapfiles (`$mapfile_version 2` + `SYMBOL_VERSION ...`) during Solaris builds/packaging.

### Risks / Edge Cases
- Fragile parsing: unexpected tool output causes hard `die`.
- Pattern handling is limited (`*`, `?`, `[]` style via regex transform); unsupported GNU version-script constructs fail.
- Uses unescaped regex interpolation from patterns/symbols; malformed/complex patterns may misbehave.
- Re-runs `c++filt` per C++ pattern (intentional to avoid memory growth), potentially slow on large symbol sets.
- Strict symbol filters can reject uncommon bindings/visibilities (`unhandled symbol`).
- Relies on GNU `c++filt`; non-GNU environments fail fast.

### Study Notes
- The script intentionally prioritizes correctness/safety over permissiveness: many sanity checks and explicit failure on unknown syntax.
- Special handling for empty version matches inserts a dummy hidden symbol (`.force_WEAK_off_*`) to avoid Solaris marking version nodes as weak.
- `extern "C++"` blocks are semantically processed but textually commented out because Sun ld syntax support differs.

