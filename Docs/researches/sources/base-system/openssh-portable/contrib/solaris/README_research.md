# Research: sources/base-system/openssh-portable/contrib/solaris/README

Source group: `group-004281-448cd9cba8c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/contrib/solaris/README`

### Purpose
This README documents the Solaris/SVR4 packaging workflow for OpenSSH (introduced around OpenSSH 3.0+, noted as broadly working by 3.1p2). Its goal is to simplify package creation by using a staged “dummy install” into a fakeroot and then building a Solaris package.

### Important Symbols / Configuration
- `buildpkg.sh`: central package build script referenced as configurable.
- `openssh-config.local`: local override file for configurable options at top of `buildpkg.sh`.
- Build command sequence:
  1. `make -F Makefile.in distprep` (only for CVS-tree sources)
  2. `./configure --with-pam [...]`
  3. prepare local config/hooks
  4. `make package`
- Packaging install mode:
  - `make install-nokeys DESTDIR=[fakeroot]`
  - Defers host key generation until first `sshd` start.
- Optional hook/customization scripts sourced by `buildpkg.sh`:
  - `pkg_post_make_install_fixes.sh`
  - `pkg-post-prototype-edit.sh`
  - `pkg-preinstall.local`
  - `pkg-postinstall.local`
  - `pkg-preremove.local`
  - `pkg-postremove.local`
  - `pkg-request.local`

### Dependencies
- SVR4-style package tools (explicit requirement for broad platform support claim).
- Standard OpenSSH build toolchain (`make`, `configure` flow).
- PAM support is shown as a typical configure option (`--with-pam`).

### Integration Role
This file is contributor/operator guidance for Solaris packaging under `contrib/solaris`. It ties normal source build steps to packaging automation (`make package`) and defines extension points for site-specific package behavior via sourced hook scripts.

### Risks / Caveats
- Version-era assumptions are old (OpenSSH 3.x context); compatibility with modern Solaris/Illumos packaging environments is not guaranteed by this file alone.
- Hook script naming is mixed (`_` and `-` variants); operator error is possible if filenames are mistyped.
- “Dummy install” defers key generation, so first boot/start behavior of `sshd` becomes operationally critical.
- References CVS-tree `distprep`, indicating flow differences depending on source provenance.

### Study Notes
- Start by reading `buildpkg.sh` to confirm actual hook load order and variable names.
- Verify how `make package` is wired in top-level makefiles for this source snapshot.
- Check whether modern packaging paths still rely on SVR4 `pkg*` tooling or if this is now legacy-only within `contrib/`.

