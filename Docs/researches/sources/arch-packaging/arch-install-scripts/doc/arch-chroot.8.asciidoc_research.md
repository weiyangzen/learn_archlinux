# Research: `arch-chroot.8.asciidoc`

## Source Metadata
- Path: `sources/arch-packaging/arch-install-scripts/doc/arch-chroot.8.asciidoc`
- Size: 1502 bytes
- Type: text (Asciidoc man page source)

## Purpose
Documents `arch-chroot(8)`, an enhanced wrapper around `chroot(1)` that ensures required API filesystems and resolver setup are available inside the target root, with optional systemd or unshare execution modes.

## Important Symbols / Config
- Command contract: `arch-chroot [options] chroot-dir [command] [arguments...]`
- Default command: launches `/bin/bash` when no command is supplied.
- Core options:
  - `-S`: systemd transient service mode (`systemd-run`).
  - `-N`: unshare mode using mount+user namespaces (`unshare`).
  - `-u user[:group]`: run as non-root user/group.
  - `-r`: do not modify chroot `resolv.conf`.
  - `-h`: help output.
- Operational note: recommends `chroot-dir` be a mountpoint; suggests self-bind mount as workaround.

## Dependencies
- Runtime tools referenced by the doc: `chroot`, `systemd-run`, `unshare`, `pacman`, `findmnt`.
- Documentation dependency: `linkman:` macro (defined in local `asciidoc.conf`) for manpage cross-references.

## Integration Role
- Defines user-facing behavior and safety expectations for one of the primary install workflow helpers in `arch-install-scripts`.
- Serves as canonical CLI documentation used by generated manpages and downstream packagers/users.

## Risks / Caveats
- Resolver behavior can intentionally break with `-r`; users may lose DNS in chroot.
- Non-mountpoint chroot targets may cause tooling to misread mount hierarchy.
- `-N`/`-S` modes alter isolation semantics and can affect troubleshooting assumptions.

## Study Notes
- Closely related to `pacstrap` and `genfstab` in initial installation flow.
- The mountpoint note is operationally significant and easy to overlook in automation scripts.
