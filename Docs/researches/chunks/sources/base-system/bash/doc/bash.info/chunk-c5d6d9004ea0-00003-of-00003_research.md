# Chunk Research: `sources/base-system/bash/doc/bash.info` (chunk-c5d6d9004ea0-00003-of-00003)

## Scope
- Source file: `sources/base-system/bash/doc/bash.info`
- Byte range analyzed: `524288-639890`
- Chunk id: `chunk-c5d6d9004ea0-00003-of-00003`
- This chunk begins mid-node (tail of `Installing Bash` -> `Optional Features`) and reaches file end (`Tag Table`, local variables footer).

## What This Chunk Contains
- Tail of installation/configuration docs: `Optional Features` (`--with-*`, `--enable-*` configure switches).
- Appendix A: `Reporting Bugs`.
- Appendix B: `Major Differences From The Bourne Shell` and `B.1 Implementation Differences From The SVR4.2 Shell`.
- Appendix C: `GNU Free Documentation License` (GFDL v1.3).
- Appendix D index nodes:
  - `Builtin Index`
  - `Reserved Word Index`
  - `Variable Index`
  - `Function Index`
  - `Concept Index`
- Full `Tag Table` and `End Tag Table`, then local variables footer (`coding: utf-8`).

## Visible APIs / Config / Data

### 1) Build-time configuration interface (from `Optional Features` tail)
Visible configure flags in this chunk:
- Dependency location flags:
  - `--with-libintl-prefix[=PREFIX]`
  - `--with-libiconv-prefix[=PREFIX]`
- High-level build behavior flags:
  - `--enable-minimal-config`
  - `--enable-largefile`
  - `--enable-profiling`
  - `--enable-separate-helpfiles`
  - `--enable-static-link`
- Feature toggles (`--enable-*`), including parser/expansion/runtime capabilities:
  - `--enable-alias`
  - `--enable-alt-array-implementation`
  - `--enable-arith-for-command`
  - `--enable-array-variables`
  - `--enable-bang-history`
  - `--enable-bash-source-fullpath-default`
  - `--enable-brace-expansion`
  - `--enable-casemod-attributes`
  - `--enable-casemod-expansion`
  - `--enable-command-timing`
  - `--enable-cond-command`
  - `--enable-cond-regexp`
  - `--enable-coprocesses`
  - `--enable-debugger`
  - `--enable-dev-fd-stat-broken`
  - `--enable-direxpand-default`
  - `--enable-directory-stack`
  - `--enable-disabled-builtins`
  - `--enable-dparen-arithmetic`
  - `--enable-extended-glob`
  - `--enable-extended-glob-default`
  - `--enable-function-import`
  - `--enable-glob-asciiranges-default`
  - `--enable-help-builtin`
  - `--enable-history`
  - `--enable-job-control`
  - `--enable-multibyte`
  - `--enable-net-redirections`
  - `--enable-process-substitution`
  - `--enable-progcomp`
  - `--enable-prompt-string-decoding`
  - `--enable-readline`
  - `--enable-restricted`
  - `--enable-select`
  - `--enable-single-help-strings`
  - `--enable-strict-posix-default`
  - `--enable-translatable-strings`
  - `--enable-usg-echo-default` (alias of xpg echo default)
  - `--enable-xpg-echo-default`

Documented data-level behavior tied to these flags:
- `--enable-minimal-config` disables a large set of features first, with later `enable-FEATURE` able to re-enable selected pieces.
- Most feature flags are enabled by default except enumerated exceptions (`alt-array-implementation`, `disabled-builtins`, `direxpand-default`, `strict-posix-default`, `xpg-echo-default`) or when OS support is missing.
- Feature toggles set defaults for named `shopt`/shell options (`bash_source_fullpath`, `direxpand`, `extglob`, `globasciiranges`, `xpg_echo`).
- Documentation points to `config-top.h` for additional compile-time `#define` values that are not configurable through `configure` options.

### 2) Bug-reporting interface
`Reporting Bugs` defines expected bug report fields:
- Bash version
- Hardware + OS
- Compiler
- Behavior description
- Repro script/recipe

It specifies supported reporting channels (`bashbug`, Savannah project form, `bug-bash@gnu.org`, `help-bash@gnu.org`) and notes `bashbug` auto-populates system/version/compiler metadata.

### 3) Shell language and runtime feature catalog (difference appendix)
Appendix B enumerates externally visible Bash interfaces relative to historical Bourne shell, including:
- Invocation options, restricted mode, command-line editing (`bind`), programmable completion (`complete`, `compgen`, `compopt`)
- Prompt/control variables (`PS0/PS1/PS2/PS4`, `PROMPT_COMMAND`)
- History + expansion behavior
- Quoting/translation forms (`$'...'`, `$"..."`)
- Expansion families (brace, tilde, parameter substring/replacement/transforms, indirect expansion, array support)
- Control syntax and builtins (`[[ ]]`, `(( ))`, `select`, arithmetic `for`, `coproc`, `time`, case terminators `;&` and `;;&`)
- Redirection operators (`<>`, `&>`, `<<<`, fd move ops, `/dev/tcp`/`/dev/udp` behavior)
- Debugger-related variables/traps (`BASH_ARGC`, `BASH_ARGV`, `BASH_LINENO`, `BASH_SOURCE`, `DEBUG`, `RETURN`, `ERR`)
- Directory stack/job control/function namespace behavior and builtin resolution (`builtin`, `command`)

Appendix `B.1` adds implementation-level runtime behavior deltas vs SVR4.2 `sh` (e.g., quote balancing policy, signal handling limitations, option parsing differences, builtin-failure exit behavior).

### 4) Index data structures (documentation lookup maps)
The chunk contains full top-level index nodes and entry inventories:
- Builtin index: 61 entry lines mapping command names to target nodes (Bourne/Bash/Job Control/etc.).
- Reserved-word index: 21 entry lines.
- Variable index: 179 entry lines across `Bash Variables`, `Special Parameters`, `Bourne Shell Variables`, `Job Control Variables`, and Readline init vars.
- Function index: 116 Readline bindable function entries.
- Concept index: 130 conceptual entries pointing to topical nodes.

These are stable doc data maps rather than executable logic, but are API-adjacent lookup surfaces for command/variable/function discoverability.

### 5) Navigation metadata
`Tag Table` provides node->byte-offset map for the full Info file. In this chunk, the tail includes offsets for all major nodes, ending with:
- `Reporting Bugs` at `534283`
- `Major Differences From The Bourne Shell` at `535640`
- `GNU Free Documentation License` at `557066`
- `Indexes` at `582243`
- `Builtin Index` at `582694`
- `Reserved Word Index` at `589792`
- `Variable Index` at `592237`
- `Function Index` at `609650`
- `Concept Index` at `623645`

## Control Flow / Structure
This chunk is documentation, so “flow” is document-control and reference flow:
1. Mid-section continuation from installation options (`Optional Features`) completes configure-time feature matrix.
2. Moves into maintenance workflow (`Reporting Bugs`).
3. Enumerates behavioral surface differences (`Major Differences...` + implementation sub-section).
4. Switches to licensing block (`GNU FDL`) with legal redistribution/modification rules.
5. Ends with index/navigation infrastructure (index nodes + tag table).

Cross-reference control is Info-node based (`*note ...::` links and menu/index entries). Many bullet points in Appendix B delegate detailed semantics to earlier nodes.

## Dependencies
Documented (not runtime-linked by this chunk) dependencies and external references:
- Build/toolchain dependencies implied by options:
  - local `Readline`, `libintl`, `libiconv` installs
  - compiler support for long string literals (`--enable-single-help-strings` caveat)
  - OS support for job control, multibyte, process substitution, `/dev/tcp`-style redirections
- Distribution/bug workflow dependencies:
  - `bashbug` utility
  - Savannah project infrastructure
  - GNU FTP/Git snapshot endpoints listed in docs
- Info-format dependency:
  - Tag table and node offsets rely on Info reader conventions and control separators.

## Risks / Footguns
- `--enable-minimal-config` can silently remove expected shell capabilities unless specific features are re-enabled afterward.
- Options that force defaults (`strict-posix-default`, `xpg-echo-default`, `direxpand-default`, `globasciiranges-default`, `extglob-default`) can change script behavior globally and break assumptions.
- `--enable-alt-array-implementation` explicitly trades higher memory usage for speed; sparse-array workloads may incur large memory overhead.
- `--enable-disabled-builtins` weakens assumptions that disabled builtins are unreachable (`builtin xxx` may still invoke them).
- `--enable-function-import` has security implications in hostile environments if environment-sourced functions are not tightly controlled.
- `--enable-dev-fd-stat-broken` indicates platform quirks around `/dev/fd` stat semantics that can affect file-test conditionals.
- `--enable-single-help-strings` can stress/overflow older compilers because of very long literals.

## Unresolved Cross-Chunk References
Because this chunk starts inside an existing node and references many prior nodes:
- Missing beginning of `Installing Bash` / `Optional Features` section is in earlier chunks (exact intro framing and any preceding `--with-*` options not visible here).
- Appendix B bullets reference many detailed nodes not present in this byte range (`Pipelines`, `Shell Parameter Expansion`, `Redirections`, `Bash Variables`, `The Shopt Builtin`, etc.).
- Index entries are pointers only; their target content is mostly outside this chunk.
- Tag-table offsets can be validated against full-file parses, but this chunk alone cannot verify completeness of prior node bodies.

## Chunk-End Status
- This is the final chunk (`00003-of-00003`) and includes end-of-file metadata (`End Tag Table`, local variables footer).
- No forward in-file content remains; only backward cross-chunk context remains for merged-file synthesis.

## Constraints Compliance
- Analysis restricted to byte range `524288-639890` of `sources/base-system/bash/doc/bash.info`.
- Output written only to chunk research path for this chunk.
- No merged per-file report created.
