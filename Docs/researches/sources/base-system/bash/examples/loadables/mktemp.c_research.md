# Research: sources/base-system/bash/examples/loadables/mktemp.c

## Purpose
`mktemp` builtin generates and optionally creates unique temp files/directories, with variable assignment support.

## Important Symbols/Config
- Options: `-d` dir, `-q` quiet, `-t prefix`, `-u` dry-name/unlink, `-v varname` assign.
- Uses Bash helpers `sh_mktmpfd` / `sh_mktmpdir` with `MT_USETMPDIR|MT_USERANDOM` flags.
- Supports multiple template arguments or one default template.

## Dependencies
- Temp helpers from Bash support library, variable assignment APIs, file unlink/rmdir syscalls.

## Integration Role
Shell-native secure temp name primitive reducing need for external `mktemp` process.

## Risks
- `-u` intentionally reintroduces TOCTOU risk by printing names without persistent objects.
- Prefix/template semantics differ subtly from GNU coreutils behavior.

## Study Notes
Good example of option-rich builtin with repeated operation loop and optional variable side effects.
