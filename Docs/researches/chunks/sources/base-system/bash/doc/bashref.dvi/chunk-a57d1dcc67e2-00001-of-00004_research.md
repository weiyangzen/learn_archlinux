# Chunk Research: `sources/base-system/bash/doc/bashref.dvi` (chunk-a57d1dcc67e2-00001-of-00004)

## Scope
- Source file: `sources/base-system/bash/doc/bashref.dvi`
- Byte range analyzed: `0-262144`
- Method: decode/printable-string inspection of DVI payload in this chunk only.
- Constraint: findings below are limited to text visible in this chunk and may be incomplete due to binary formatting artifacts.

## High-level Observations
- This chunk contains front matter and a large table-of-contents segment for the Bash Reference Manual.
- It also contains readable portions of Chapter 4 (`Shell Builtin Commands`), including detailed entries for several builtins.
- The visible text indicates manual version context:
  - Bash version `5.3`
  - Edition `5.3`
  - Last updated around `18 May 2025`

## Visible APIs / Commands / Config Surface

### Builtins with visible synopsis/behavior in this chunk
- `pwd [-LP]`
  - Mentions interaction with `set -o physical`.
  - `-P`: print physical path (without symbolic links).
  - `-L`: allow logical path (may include symlinks).
  - Return status: non-zero on resolution/option errors.

- `readonly [-aAf] [-p] [name[=value]]`
  - Marks names readonly.
  - `-f`: function names.
  - `-a`: indexed array variable.
  - `-A`: associative array variable.
  - If both `-a` and `-A` are supplied, text indicates `-A` precedence.
  - `-p`: print reusable output format.
  - Supports assignment-at-marking form `name=value`.

- `return [n]`
  - Stops shell function or sourced file execution and returns status to caller.
  - If `n` omitted: uses last command status.
  - Notes behavior in traps (`RETURN`, `DEBUG`) and sourced script context (`.` / `source`).
  - Mentions least significant 8 bits used for numeric return value.

- `shift [n]`
  - Shifts positional parameters left by `n`.
  - Default `n=1`.
  - `n` must be non-negative and `<= $#`.
  - Non-zero return on invalid `n` conditions.

- `test expr` and `[` form
  - Evaluates conditional expressions with strict arg-shape rules.
  - Notes `[` requires closing `]` as last argument.
  - Documents evaluation behavior for 0/1/2/3/4/5+ arguments.
  - Explicitly mentions precedence/ambiguity concerns for historical parsing.
  - Mentions POSIX-related sorting behavior for `<` and `>` and mode-dependent behavior.
  - Recommends replacing `-a`/`-o` with shell list operators `&&` / `||` for reliability.

- `times`
  - Prints user/system CPU times for shell and children.

- `trap [-lpP] [action] [sigspec ...]`
  - Defines signal/action handlers.
  - `-l`: list signal names/numbers.
  - `-p`: print trap commands in reusable format.
  - `-P`: similar printing mode scoped to supplied `sigspec` args.
  - Special specs visible: `0` / `EXIT`, `DEBUG`.
  - Mentions behavior in subshell contexts and parent trap state visibility.
  - Signal names case-insensitive and optional `SIG` prefix.

### Other visible command references
- `hash` appears in nearby text fragments with option-priority statements (`-t`, `-p`, `-d` precedence relationships are partially visible).
- `set` referenced through `set -o physical`.
- `shopt` / `extdebug` referenced indirectly via cross-references in trap/debug description.

### Documented data/parameters visible
- Positional parameters and special vars: `$#`, `$1`..`
- Signals and `sigspec` values including symbolic and numeric.
- Readonly attributes for scalar/function/indexed-array/associative-array names.

## Control Flow / Semantics Observed
- The chunk is documentation, but describes execution/control semantics of builtins:
  - `return` alters control flow of function or sourced script and interacts with trap execution ordering.
  - `shift` mutates positional parameter mapping (`$n` remapping and unsetting tail).
  - `test` / `[` dispatches by argument count and then applies precedence/primary rules.
  - `trap` registers deferred actions triggered by signal/exit/debug events.
- For `test`, explicit control-dispatch tiers are visible:
  - 0 args -> false
  - 1 arg -> true iff non-null
  - 2 args -> unary/not/null-rule branch
  - 3/4+ args -> binary/negation/parenthesized parse branches, then precedence parsing

## Dependencies / Cross-References Mentioned
- Cross-reference to section `4.3.1` (`set` builtin) for `-o physical`.
- Cross-reference to section `4.3.2` (`shopt` builtin) for `extdebug` behavior.
- Cross-reference to section `6.4` (`Bash Conditional Expressions`) for `test` primaries/operators.
- These references imply additional normative details are outside this chunk.

## Risks / Ambiguities / Parsing Caveats
- DVI decoding artifacts are present (glyph corruption, broken ligatures, occasional missing punctuation), so exact phrasing may be partially distorted.
- Option details for some commands (especially `hash`) are only partially visible in this range and should not be treated as complete.
- `test` precedence rules are historically subtle; the chunk itself warns about ambiguity with 4+ args and discourages `-a`/`-o` usage.
- `trap` behavior is context-sensitive (subshell, parent state, DEBUG/RETURN ordering), and this chunk may not contain all edge-case qualifiers.

## Unresolved Cross-Chunk References
The following are referenced but not fully defined in this chunk and should be verified in later chunks:
- Full `hash` builtin synopsis and complete option semantics.
- Full `set` builtin (`-o physical`) normative behavior text.
- Full `shopt` and `extdebug` semantics.
- Complete Section `6.4` conditional primary/operator matrix.
- Remainder of Chapter 4 builtin entries not yet visible/complete in this chunk.
- Any appendices/index pages that provide canonical grammar tables or compatibility notes.

## Chunk Completeness Note
- This is `00001-of-00004`; by definition it is partial.
- No per-file merged report is produced here.
