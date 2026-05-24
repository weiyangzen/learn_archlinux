# Research: sources/virtualization-containers/libvirt/tools/virt-sanlock-cleanup.in

Source group: `group-032290-cb90474f60f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tools/virt-qemu-sev-validate`
- **Purpose**: CLI tool to validate AMD SEV/SEV-ES launch measurement and optionally build/inject launch secrets, with a strict trust model favoring guest-owner-supplied inputs.
- **Important symbols/configuration**:  
  `ConfidentialVM` (core flow), `LibvirtConfidentialVM`/`OfflineConfidentialVM` (online vs offline mode), `VMSA` (CPU state construction), `OVMF` (firmware GUID table parsing), `KernelTable`/`SecretsTable` (measured GUID payloads), `check_usage()` (argument constraints), `--insecure` and `--ignore-config` (safety bypasses), `--tk` vs `--tik/--tek` mutual exclusivity, SEV-ES policy bit handling.
- **Dependencies**: Python stdlib (`argparse`, `hmac`, `sha256`, `uuid`, etc.), `cryptography` (AES-CTR), `libvirt` Python bindings, `lxml`.
- **Integration role**: Bridges guest-owner artifacts (firmware/kernel/initrd/cmdline, TIK/TEK, VMSA) with libvirt runtime state (`launchSecurityInfo`, domain XML, pause state) to attest trust and perform `setLaunchSecurityState` secret injection.
- **Risks**: Security can degrade when `--insecure` allows host-derived config; remote mode blocks local file-path access; correctness is sensitive to exact VMSA generation and OVMF table parsing; misuse of reused TIK/TEK is explicitly insecure; many failure modes are runtime/environment dependent (domain state, libvirt capability fields).
- **Study notes**: Read top-file trust assumptions first, then trace `attest()` path (`check_usage` → loaders → `load_domain`/`build_vmsas` → `get_measurements`), then `build_secrets()` packet format/HMAC logic (SEV API sections 6.5/6.6 mapping).

### FILE: `sources/virtualization-containers/libvirt/tools/virt-sanlock-cleanup.in`
- **Purpose**: Shell cleanup utility for stale sanlock resource lease files created by libvirt lock plugin.
- **Important symbols/configuration**: `LOCKSPACE="__LIBVIRT__DISKS__"`, `LOCKDIR` from `augtool` (`qemu-sanlock.conf`) with fallback to `@localstatedir@/lib/libvirt/sanlock`, `-q` quiet flag, per-file `sanlock client command -r ... -c /bin/rm`.
- **Dependencies**: `sh`, `augtool`, `sanlock`, `/bin/rm`.
- **Integration role**: Operational maintenance tool for sanlock-backed disk lease directory.
- **Risks**: Relies on external command availability and correct Augeas path; broad `for MD5 in *` behavior depends on current dir and shell glob semantics; minimal error reporting in quiet mode.
- **Study notes**: Confirm substitution variables (`@sysconfdir@`, `@localstatedir@`) are expanded at build/install time.

### FILE: `sources/virtualization-containers/libvirt/tools/virt-validate-common.c`
- **Purpose**: Shared reporting helpers for validation tools (formatted check/pass/fail output).
- **Important symbols/configuration**: Global `quiet`; `virValidateCheck`, `virValidatePass(Details)`, `virValidateFail`; `virValidateWantEscape()` lazily enables ANSI colors when stdout is TTY.
- **Dependencies**: glib (`g_strdup_vprintf`, `G_N_ELEMENTS`), libc stdio/unistd, gettext macros (`_`, `N_`).
- **Integration role**: Common UX layer used by virt-validate style sanity-check binaries.
- **Risks**: Global static quiet state is process-wide; output formatting assumes terminal widths and line-oriented consumption.
- **Study notes**: Severity mapping is enum-driven (`VIR_VALIDATE_*`) with compile-time array size assertions.

### FILE: `sources/virtualization-containers/libvirt/tools/virt-validate-common.h`
- **Purpose**: Public header for common validation output API.
- **Important symbols/configuration**: `virValidateLevel` enum (`FAIL/WARN/NOTE`), `VIR_VALIDATE_FAILURE(level)` macro mapping FAIL→`-1`, others→`0`, function declarations for check/pass/fail/quiet.
- **Dependencies**: `internal.h` (project types/macros, glib annotations).
- **Integration role**: Contract layer for validation command implementations.
- **Risks**: Macro return semantics can hide warning/note outcomes if callers expect strict boolean failure.
- **Study notes**: Keep enum synchronized with C file message/color arrays (`VIR_VALIDATE_LAST` asserts this).

### FILE: `sources/virtualization-containers/libvirt/tools/virt-xml-validate.in`
- **Purpose**: Validate libvirt XML documents against Relax NG schemas via `xmllint`.
- **Important symbols/configuration**: CLI help/version handling, stdin mode (`XMLFILE="-"` with temp file), root-element-based schema type inference, `SCHEMA="@schemadir@/${TYPE}.rng"`.
- **Dependencies**: `sh`, `xmllint`, `grep`, `awk`, `mktemp`.
- **Integration role**: Developer/admin tool for schema conformance checks across domain/network/storage/etc XML.
- **Risks**: Type inference depends on root-name substring matching order; external tool chain failures propagate; temp-file path/security depends on `mktemp`.
- **Study notes**: `set -e` plus trap-based cleanup makes control flow strict; explicit TYPE argument bypasses auto-detection.

### FILE: `sources/virtualization-containers/libvirt/tools/vsh-completer.c`
- **Purpose**: Shared completion helpers for virsh-like shells.
- **Important symbols/configuration**: `vshEnumComplete`, `vshCommaStringListComplete`, placeholder completers `vshCompletePathLocalExisting` and `vshCompleteEmpty` (currently no-op).
- **Dependencies**: glib string/vector helpers, vsh abstractions.
- **Integration role**: Reusable completer primitives consumed by command option definitions.
- **Risks**: No-op completers defer behavior to readline defaults, which may expose undesired file completion in some contexts.
- **Study notes**: `vshCommaStringListComplete` avoids re-suggesting already selected comma-list items.

### FILE: `sources/virtualization-containers/libvirt/tools/vsh-completer.h`
- **Purpose**: Header for common completer APIs.
- **Important symbols/configuration**: Function contracts for enum completion, comma-list completion, path/empty completers.
- **Dependencies**: `vsh.h` types (`vshControl`, `vshCmd`).
- **Integration role**: Interface boundary for completer reuse across shell commands.
- **Risks**: Minimal; mostly declaration sync risk with implementation.
- **Study notes**: Keep signatures stable because option tables store completer function pointers.

### FILE: `sources/virtualization-containers/libvirt/tools/vsh-table.c`
- **Purpose**: Generic table builder/formatter for aligned terminal output.
- **Important symbols/configuration**: `vshTable`, `vshTableRow`, `vshTableNew`, `vshTableRowAppend`, `vshTableRowAppendFlags`, `vshTablePrintToStdout/String`, `vshTableCellFlags` behavior in spacing/alignment.
- **Dependencies**: glib memory/string utilities, libvirt utility macros (`VIR_APPEND_ELEMENT`, `virBuffer`), wide-char APIs (`mbrtowc`, `iswprint`).
- **Integration role**: Shared presentation layer for commands needing structured tabular output.
- **Risks**: Width computation complexity for multibyte/invalid sequences; destructive in-place cell replacement during safe-encoding; mismatched column counts are runtime errors.
- **Study notes**: `vshTableSafeEncode` is key to predictable width and escaping control chars (`\xNN`), preventing terminal control issues.

### FILE: `sources/virtualization-containers/libvirt/tools/vsh-table.h`
- **Purpose**: Public API for table creation/population/rendering.
- **Important symbols/configuration**: opaque `vshTable`, `vshTableCellFlags` bitmask, null-terminated variadic row APIs.
- **Dependencies**: `vsh.h`, glib autoptr cleanup macro.
- **Integration role**: Encapsulates table formatting internals for broader vsh command code.
- **Risks**: Variadic API misuse (missing NULL terminator, wrong tuple ordering in flags variant) can cause undefined behavior.
- **Study notes**: Prefer `vshTableRowAppendFlags` when precise spacing/alignment is needed.

### FILE: `sources/virtualization-containers/libvirt/tools/vsh.c`
- **Purpose**: Core virt-shell runtime: command definitions/runtime parsing, option conversion, execution, readline completion, tty/event helpers, logging, and generic built-in commands.
- **Important symbols/configuration**:  
  `vshControl` lifecycle (`vshInit`, `vshInitReload`, `vshDeinit`), parser pipeline (`vshCommandStringParse`/`vshCommandArgvParse` → `vshCommandParse`), option getters (`vshCommandOpt*` family), execution (`vshCommandRun`), error funnel (`last_error`, `vshReportError`), readline completion (`vshReadlineParse`, completer dispatch), built-ins (`help`, `cd`, `echo`, `pwd`, `quit`, `self-test`, `complete`), event wait API (`vshEventStart/Wait/Done/Cleanup`), logging (`*_LOG_FILE`, debug levels).
- **Dependencies**: libvirt client APIs and event loop, glib, optional readline/history, POSIX terminal/signal/file APIs.
- **Integration role**: Foundational shared engine used by virsh-family tools for CLI behavior and command execution semantics.
- **Risks**: Large surface area and many global/static states (`cmdGroups`, readline globals, error globals) increase coupling; parser behavior is nuanced (aliases, positional compatibility, quoting states); mixed stdout/stderr handling can surprise wrappers.
- **Study notes**: Best reading order is parser state machine, then option accessor semantics, then execution/error handling; built-in `self-test` is valuable for validating command-definition invariants and missing completers.

### FILE: `sources/virtualization-containers/libvirt/tools/vsh.h`
- **Purpose**: Public/shared header defining vsh shell data model, command grammar/types, helper APIs, and option-validation macros.
- **Important symbols/configuration**:  
  Core structs (`vshControl`, `vshCmdDef`, `vshCmdOptDef`, `vshCmd`, `vshClientHooks`, `vshCmdGrp`), option types (`VSH_OT_*`), command flags (`VSH_CMD_FLAG_*`), event reason enums, generic command declarations/macros (`VSH_CMD_HELP`, etc.), validation macros (`VSH_EXCLUSIVE_OPTIONS*`, `VSH_REQUIRE_OPTION*`, `VSH_ALTERNATIVE_OPTIONS*`), logging constants and file modes.
- **Dependencies**: project `internal.h`, threading, termios (non-Windows), libvirt types.
- **Integration role**: Central contract between shell core and command modules.
- **Risks**: Macro-based early-return helpers require careful placement before resource allocations; ABI/API drift risk if structs/functions evolve without synchronized callers.
- **Study notes**: Understand `vshCmdOptDef` semantics (`positional`, `unwanted_positional`, `allowEmpty`, completer fields) since parser and completer behavior depends on these flags.

