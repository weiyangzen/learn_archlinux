# Research: sources/base-system/openssh-portable/contrib/aix/inventory.sh

Source group: `group-004277-420ce098d2b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/contrib/aix/README`

- **Purpose**: Documents how to build an AIX-native OpenSSH package (`.bff`) suitable for `installp`/SMIT.
- **Important configuration knobs**:
  - `PERMIT_ROOT_LOGIN` (`no|yes`, default `no`)
  - `X11_FORWARDING` (`no|yes`, default `no`)
  - `AIX_SRC` (`no|yes`, default `no`)
  - Values come from `config.local` or environment.
- **Dependencies/assumptions**: Run `./configure` first, then `contrib/aix/buildbff.sh`; expects AIX packaging toolchain.
- **Integration role**: Entry-point documentation tying together `buildbff.sh` + `inventory.sh` into an AIX distribution workflow.
- **Risks/limitations**:
  - Notes package handling is USR-only (not ROOT+USR split), potentially non-ideal for strict AIX packaging conventions.
  - Mentions external patch location that may drift or be unavailable.
- **Study notes**: Historical context (2002), attribution chain (Solaris script ancestry), and SRC/PrivSep support origins are useful for maintenance intent.

## `sources/base-system/openssh-portable/contrib/aix/buildbff.sh`

- **Purpose**: End-to-end builder that stages OpenSSH install tree, generates AIX LPP metadata/control files, and emits `openssh-<version>.bff`.
- **Important symbols/configuration**:
  - Tunables: `PERMIT_ROOT_LOGIN`, `X11_FORWARDING`, `AIX_SRC` (defaults set early; override via env or `config.local`).
  - Derived install paths from `Makefile`: `prefix`, `bindir`, `sbindir`, `sysconfdir`, etc.
  - PrivSep settings parsed from `config.h`: `SSH_PRIVSEP_USER`, `PRIVSEP_PATH` with fallbacks.
  - Packaging vars: `PKGNAME=openssh`, `PKGDIR=package`, computed `BFFVERSION` (4-part).
- **Dependencies**:
  - Build artifacts: `Makefile`, `config.h`, built `ssh` binary.
  - Tools: `perl`, `make`, `awk`, `grep/egrep/sed`, `du`, `ar`, AIX `backup`, and AIX admin commands in postinstall (`mkgroup`, `mkuser`, `mkssys`, `rmssys`).
  - Local helper: `inventory.sh`.
- **Integration role**:
  - Bridges OpenSSH build outputs into AIX installp format.
  - Injects operational post-install behavior:
    - create config files from `.default`,
    - ensure PrivSep user/group/dir,
    - generate host keys,
    - register startup via `rc.tcpip` or SRC subsystem based on `AIX_SRC`.
- **Risks**:
  - Performs direct edits to `/etc/rc.tcpip` in postinstall; fragile if format/customizations differ.
  - Parsing config from `Makefile`/`config.h` via text tools is brittle to format changes.
  - Uses unquoted variable expansions in many paths/commands; path-space safety is weak.
  - Postinstall executes privileged account/system changes automatically.
  - `backup ... $filelist` references `$filelist` without visible assignment (likely harmless/empty, but suspicious).
- **Study notes**:
  - Key flow: fake-root install (`make install-nokeys DESTDIR=...`) -> mutate configs -> generate `openssh.al/inventory/size/post_i/lpp_name` -> archive `liblpp.a` -> build `.bff`.
  - Good place to inspect when debugging AIX install behavior is generated `openssh.post_i`.

## `sources/base-system/openssh-portable/contrib/aix/inventory.sh`

- **Purpose**: Produces AIX inventory metadata for every staged file/dir/symlink, consumed by package build.
- **Important symbols/configuration**:
  - Hardcoded inventory class: `apply,inventory,openssh`.
  - Hardcoded ownership defaults: `owner=root`, `group=system`.
  - File mode extracted from stat bits (`$mod & 07777`).
  - Type-specific fields:
    - symlink: `type=SYMLINK`, `target=...`
    - file: `type=FILE`, `size=<bytes>`, `checksum=VOLATILE`
    - dir: `type=DIRECTORY`
- **Dependencies**: `find` + `perl`; assumes execution in staged root tree (`.`).
- **Integration role**: Supplies `openssh.inventory`, one of the LPP control artifacts later packed into `liblpp.a`.
- **Risks**:
  - Ownership/group are not discovered from filesystem metadata (always root/system), which may mask intended non-root ownership.
  - `checksum=VOLATILE` weakens strict content verification semantics.
- **Study notes**: Path normalization strips leading `.`; inventory format matches AIX installp expectations shown in script comments.

## `sources/base-system/openssh-portable/contrib/aix/pam.conf`

- **Purpose**: Example `/etc/pam.conf` entries for OpenSSH on AIX 5.2.
- **Important symbols/configuration**:
  - Service entries for `sshd` and fallback `OTHER`.
  - All PAM stacks (`auth`, `account`, `password`, `session`) use `required /usr/lib/security/pam_aix`.
- **Dependencies**: AIX PAM module `pam_aix` at `/usr/lib/security/pam_aix`.
- **Integration role**: Reference configuration for enabling OpenSSH PAM integration on target AIX systems; not part of build automation logic.
- **Risks**:
  - It is an example, not an installer-managed template; manual adoption can overwrite site-specific PAM policy.
  - `OTHER` catch-all lines may affect non-SSH services if copied blindly.
- **Study notes**: Useful baseline for legacy AIX PAM setup validation when troubleshooting sshd authentication behavior.

