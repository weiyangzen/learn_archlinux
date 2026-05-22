# Research: `sources/arch-packaging/archiso/man/mkarchiso.1.rst`

## Purpose
This file is the reStructuredText man page for `mkarchiso(1)`, the Arch ISO build CLI. It defines user-facing behavior: command synopsis, option semantics, defaults, and build outputs (ISO, netboot artifacts, bootstrap tarball, optional signing).

## Important Symbols / Config
- Command interface: `mkarchiso [options] profile_directory`.
- Build modes via `-m`: `bootstrap`, `iso`, `netboot` (space-delimited list supported).
- Identity/customization flags:
- `-A` (`iso_application`), `-L` (`iso_label`), `-P` (`iso_publisher`), `-D` (`install_dir` with strict character/length constraint).
- Build environment flags:
- `-C` (`pacman.conf`), `-o` (`out_dir`), `-w` (`work_dir`), `-p` packages.
- Signing flags:
- `-c` certificate/key/optional CA tuple for codesigning netboot/rootfs artifacts.
- `-g` PGP key ID (`gpg --default-key`), `-G` signer mailbox (`gpg --sender`).
- Operational flags: `-r` cleanup workdir, `-v` verbose, `-h` help.

## Dependencies
- Includes `variables.rst` for substitution variables (defaults and profile path references).
- Transitively depends on included `version.rst` (via `variables.rst`) for rendered man-page version data.
- Functionally tied to the `mkarchiso` executable implementation and profile layout (`/usr/share/archiso/configs/releng`).

## Integration Role
- Serves as the canonical operator contract for CLI usage in packaging/docs output.
- Bridges implementation details into stable UX documentation consumed by `man` tooling and downstream users automating ISO builds.
- Encodes security-relevant signing input conventions and multi-mode build workflows expected by CI/release processes.

## Risks
- Documentation drift risk: if CLI options or defaults change in code without updating this page, users and automation may fail.
- `-D install_dir` constraints are easy to violate; mismatch between docs and runtime validation can break boot/install paths.
- Signing option tuple (`-c`) is positional and subtle; ambiguity can cause invalid or insecure artifact signing.

## Study Notes
- This page is concise but high-impact: it specifies not only flags but artifact classes and signing pathways.
- Variable substitution keeps defaults centralized; updating defaults should happen in included variable sources to avoid duplication.
