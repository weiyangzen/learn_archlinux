# Research: sources/base-system/systemd/src/getty-generator/getty-generator.c

Source group: `group-008642-57256902f5d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/getty-generator/getty-generator.c`

**Purpose**  
Boot-time systemd generator that decides which getty units should be auto-enabled, then writes `getty.target.wants/` symlinks into the generator output dir. It handles host consoles, virtualization consoles, container PTYs, and credential-driven lists.

**Important symbols / configuration**
- `GettySourceFlag`: source mask controlling auto-generation:
  - `credential`, `container`, `console`, `builtin`, plus `none/all`.
- Global state:
  - `arg_dest`: generator destination directory.
  - `arg_getty_sources`: enabled sources, default `GETTY_SOURCE_ALL`.
- Core helpers:
  - `add_getty_impl()`: validates tty instance name, escapes unit instance, creates symlink via `generator_add_symlink_full()`.
  - `add_serial_getty()`: uses `serial-getty@.service`.
  - `add_container_getty()`: uses `container-getty@.service`; only PTY-style names if path input.
  - `verify_tty()`: opens device nonblocking and checks `isatty`.
- Input parsing:
  - `parse_getty_sources()`: accepts empty (`all`), boolean (`true/false` => all/none), or CSV keywords.
  - `parse_proc_cmdline_item()`: parses `systemd.getty_auto=`.
  - `parse_env()`: parses PID1 env `SYSTEMD_GETTY_AUTO`.
  - `parse_credentials()`: parses credential `getty.auto`.
  - `add_credential_gettys()`: reads credentials `getty.ttys.serial` and `getty.ttys.container` (line-based lists, `#` comments).
- Main flow:
  - `run()` skips in initrd, parses cmdline/env/credentials, applies sources, handles container/non-container branches, adds built-in virtual console devices when present.

**Dependencies**
- systemd internal libraries/utilities: credential decryption, cmdline parsing, generator symlink API, tty/terminal helpers, container detection, unit-name escaping, string parsing, logging.
- Kernel/runtime interfaces: `/dev/*`, `open(2)`, `isatty`, `access`, PID1 environment.

**Integration role**
- Built as `systemd-getty-generator`; invoked during systemd generator phase.
- Produces transient dependency links to make `getty.target` pull in appropriate `*-getty@.service` instances or `console-getty.service`.

**Risks / edge cases**
- Precedence is last-writer-wins: kernel cmdline -> PID1 env -> credential `getty.auto` (credential can override earlier settings).
- Invalid source token returns `-EINVAL`; callers log and ignore input.
- TTY verification intentionally filters broken enumerated devices; may skip usable-but-unusual devices if `open/isatty` behavior differs.
- Container path handling is strict about PTY-style paths (`pts/...`), reducing accidental non-PTY activation.

**Study notes**
- Track exact behavior split:
  - Container: optional `console-getty.service` + `$container_ttys` only; no host console/builtin scan.
  - Host: kernel console scan (non-VC only) + built-in virtualizer device names.
- Useful follow-up is checking generator docs/man pages for expected precedence contract and credential format guarantees.

---

## FILE: `sources/base-system/systemd/src/getty-generator/meson.build`

**Purpose**  
Meson registration for building the generator executable.

**Important symbols / configuration**
- Appends to `executables`:
  - `name`: `systemd-getty-generator`
  - `sources`: `getty-generator.c`
- Uses `generator_template`, so common generator build settings come from shared Meson template logic.

**Dependencies**
- Meson variables defined elsewhere in systemd build (`executables`, `generator_template`).

**Integration role**
- Ensures this source is compiled and installed as a systemd generator binary participating in boot-time unit generation.

**Risks / edge cases**
- Minimal file; main risk is implicit dependency on correctness of shared `generator_template` and surrounding Meson context.

**Study notes**
- For build/packaging research, inspect where `generator_template` sets install path, linking flags, and generator execution directory.

