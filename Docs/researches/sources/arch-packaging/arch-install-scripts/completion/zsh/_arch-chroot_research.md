# Research: `sources/arch-packaging/arch-install-scripts/completion/zsh/_arch-chroot`

## Purpose
Zsh completion definition for `arch-chroot`. It exposes core flags and supports completing the target root directory plus optional command arguments.

## Important Symbols And Config
- `#compdef arch-chroot`: binds this completion file to the `arch-chroot` command.
- `args` array:
  - `-h` / `--help`
  - `-N` (unshare mode as regular user)
  - `-u` (user[:group] selector)
  - `-r` (do not modify `resolv.conf` in chroot)
  - positional `1:new root directory:_directories`
  - trailing `*:::command:_normal`
- `ret`: completion status return value.
- `state == userspecs` branch: custom parsing for `user[:group]` using `compset` and `_users` / `_groups`.

## Dependencies
- Zsh completion system primitives: `_arguments`, `_directories`, `_normal`, `compset`.
- User/group completers: `_users`, `_groups`.

## Integration Role
Part of `arch-install-scripts` Zsh completions. It improves shell UX during installation/chroot workflows by validating common flags and guiding `-u` user/group syntax.

## Risks / Edge Cases
- `-u` parsing is heuristic (`compset` pattern-based) and may not handle unusual account names or complex separators beyond `user:group`.
- Script comment notes this logic is borrowed and has TODO-level reuse concerns (no shared helper function yet).

## Study Notes
- Completion intentionally mirrors generic `chroot` behavior, then layers `arch-chroot`-specific flags.
- The `userspecs` state machine is the most specialized logic in this file; the rest is straightforward argument declaration.
