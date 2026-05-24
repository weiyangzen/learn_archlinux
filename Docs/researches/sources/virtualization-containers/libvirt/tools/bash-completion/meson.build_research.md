# Research: sources/virtualization-containers/libvirt/tools/bash-completion/meson.build

Source group: `group-032291-4655ba175a5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tools/bash-completion/meson.build`

- **Purpose**: Generates and installs bash completion scripts for multiple libvirt CLI tools from one template.
- **Important symbols/configuration**:
  - `completion_commands = ['virsh', 'virt-admin']`: canonical list of supported commands.
  - `configuration_data({'command': command})`: injects command name into template token `@command@`.
  - `configure_file(input: 'vsh.in', output: command, ...)`: materializes one completion file per command.
  - `install_data(..., install_dir: bash_completion_dir)`: installs generated files into distro/system bash-completion path.
- **Dependencies**:
  - Meson build features: `foreach`, `configuration_data`, `configure_file`, `install_data`.
  - External variable `bash_completion_dir` must be defined elsewhere in build configuration.
  - Template file `vsh.in`.
- **Integration role**: Build-time bridge between shell-completion template and packaged runtime completion files for `virsh` and `virt-admin`.
- **Risks/edge cases**:
  - If `bash_completion_dir` is misconfigured, completion installs to wrong location or fails packaging checks.
  - Adding a new CLI command requires explicit inclusion in `completion_commands`; otherwise no completion is produced.
- **Study notes**:
  - This is a classic Meson templating pattern: one generic shell script, per-command token substitution.
  - The output filename equals command name, matching bash-completion conventions.

## FILE: `sources/virtualization-containers/libvirt/tools/bash-completion/vsh.in`

- **Purpose**: Shared bash completion implementation for libvirt shell-like tools, parameterized by `@command@`.
- **Important symbols/configuration**:
  - Function name and registration are templated: `_@command@_complete` and `complete ... -F _@command@_complete @command@`.
  - `_get_comp_words_by_ref -n "\"'><=;|&(:" ...`: custom word-break handling to preserve libvirt-style tokens (notably URIs).
  - Argument scan loop detects:
    - `-r|--readonly` → `RO=1`
    - `-c|--connect <uri>` → captures `URI`
    - first non-option boundary index `i` for subcommand/input slicing.
  - `CMDLINE` always includes `-q`, and conditionally appends `-r` / `-c URI`.
  - Completion backend call: `$1 ${CMDLINE[@]} complete -- "${INPUT[@]}"`.
  - `COMPREPLY` built via `compgen`, stripping trailing `--` markers with `"${A[*]%--}"`.
  - `__ltrim_colon_completions "$cur"` cleans colon completion behavior.
- **Dependencies**:
  - Bash completion framework helpers: `_get_comp_words_by_ref`, `__ltrim_colon_completions`.
  - Target command must implement `complete -- ...` mode (here expected for `virsh`/`virt-admin`).
  - Bash array semantics (uses negative index `INPUT[-1]`), so behavior depends on bash version compatibility.
- **Integration role**: Runtime adapter that converts shell cursor state into libvirt command-native completion queries, then maps results back to bash `COMPREPLY`.
- **Risks/edge cases**:
  - If command-side `complete` output format changes, shell completion may degrade silently (`2>/dev/null` suppresses diagnostics).
  - Negative array index usage can be fragile on older bash releases.
  - Complex quoting/escaping in user input may still break despite custom word-break handling.
  - Reliance on first-argument command name (`$1`) assumes bash completion invocation contract remains stable.
- **Study notes**:
  - Design keeps completion intelligence in the command binary, minimizing duplicated parser logic in shell script.
  - Good example of preserving connection context (`readonly`, `URI`) so completion reflects the actual target libvirt endpoint.

