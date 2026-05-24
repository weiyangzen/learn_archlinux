# Research: sources/security/gnupg/doc/gpg-agent.texi

Source group: `group-026446-8ad8bd3789dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/doc/gnupg.texi`

- **Purpose:** Top-level Texinfo master document for the full GnuPG manual (`gnupg.info` / HTML / PDF), including licensing block, front matter, global menu, and inclusion of all major subsystem chapters.
- **Important symbols/configuration:** Defines indexing strategy (`@defcodeindex op`, `@defcodeindex ef`, several `@syncodeindex` merges), manpage helper macros (`@manpage`, `@mansect`, etc. for `yat2m`), formatting macros (`@gnupgtabopt`, `@gnupgoptlist`), title metadata (`@settitle`, `@value{VERSION}`, `@value{UPDATED-MONTH}`), and directory entries for tools (`gpg2`, `gpgsm`, `gpg-agent`, `dirmngr`, `dirmngr-client`).
- **Dependencies:** Heavy use of `@include` for chapter files (`gpg-agent.texi`, `dirmngr.texi`, `gpg.texi`, `gpgsm.texi`, `scdaemon.texi`, etc.) plus shared `defs.inc`; output depends on Texinfo conditionals (`@iftex`, `@ifhtml`, `@ifnottex`).
- **Integration role:** Canonical documentation assembly point; determines user-facing navigation structure and index generation across the whole suite.
- **Risks:** Structural breakage if included filenames/nodes drift; index consistency issues if option/env indexing conventions are not followed by included docs; macro changes can impact manpage conversion tooling.
- **Study notes:** Treat this as documentation “root module”; when tracking behavior docs, follow `@include` chain and node/menu ordering first.

---

## `sources/security/gnupg/doc/gnupg7.texi`

- **Purpose:** Minimal Texinfo source for `gnupg(7)` suite overview man page.
- **Important symbols/configuration:** Uses `@manpage gnupg.7`, `@mansect description`, `@mansect see also`; content is guarded by `@ifset isman` / `@ifset manverb`.
- **Dependencies:** Includes `see-also-note.texi`; relies on manpage-generation macros defined globally in the doc toolchain.
- **Integration role:** Entry-point manpage that frames relationships among `gpg`, `gpgv`, `gpgsm`, `gpg-agent`, `dirmngr`, and `scdaemon`.
- **Risks:** Very concise, so stale tool relationships or missing cross-references are easy to overlook; intended only for man output, not full Texinfo navigation.
- **Study notes:** Use as suite taxonomy reference, not operational detail source.

---

## `sources/security/gnupg/doc/gpg-agent.texi`

- **Purpose:** Full reference for `gpg-agent`: invocation, command/options, config files, signals, usage examples, and detailed Assuan protocol command semantics.
- **Important symbols/configuration:**  
  - Runtime/env: `GPG_TTY`, `SSH_AUTH_SOCK`, `SHELL`.  
  - Core files: `gpg-agent.conf`, `trustlist.txt`, `sshcontrol`, `private-keys-v1.d/`.  
  - Security/control options: `--allow-loopback-pinentry`, `--default-cache-ttl`, `--max-cache-ttl`, `--no-allow-mark-trusted`, `--extra-socket`, `--enable-ssh-support`, `--pinentry-program`, `--s2k-count`, `--s2k-calibration`.  
  - Deprecated/obsolete markers explicitly documented (`--deprecated-supervised`, `--use-standard-socket*`, extended-key-format toggles).  
  - Protocol command set includes `PKDECRYPT`, `PKSIGN`, `GENKEY`, `GET_PASSPHRASE`, `PRESET_PASSPHRASE`, `PASSWD`, `OPTION`, etc.
- **Dependencies:** Includes shared `defs.inc` and `opt-homedir.texi`; tightly coupled conceptually to `gpg`, `gpgsm`, `gpgconf`, `gpg-connect-agent`, `scdaemon`, pinentry, and Libgcrypt behavior.
- **Integration role:** Central behavioral contract for private-key mediation across OpenPGP, S/MIME, SSH-agent emulation, and smartcard-backed operations.
- **Risks:**  
  - Misconfiguration can weaken security (loopback pinentry, long cache TTLs, debug/insecure random options).  
  - Some options are platform-specific or deprecated, creating portability/maintenance traps.  
  - Trust and certificate handling (`trustlist.txt`, marking trusted roots) has high operational/security impact if mishandled.
- **Study notes:** This file mixes end-user flags with protocol internals; separate “operator config” from “client protocol” when extracting requirements.

---

## `sources/security/gnupg/doc/gpg-card.texi`

- **Purpose:** Manual chapter/manpage for `gpg-card`, the smartcard/USB-token administration frontend over `scdaemon` via `gpg-agent`.
- **Important symbols/configuration:**  
  - CLI/global options: `--no-autostart`, `--agent-program`, `--gpg-program`, `--gpgsm-program`, `--chuid`, `--status-fd`.  
  - High-impact commands: `FACTORY-RESET`, `GENERATE`, `WRITEKEY`, `WRITECERT`, `PASSWD`, `UNBLOCK`, `CHECKKEYS`, `YUBIKEY ENABLE|DISABLE`.  
  - Card/app selection flows: `LIST --cards/--apps/--info`, numeric selection, serial selection.  
  - PIV/OpenPGP application routing guidance via `scdaemon.conf` (`disable-application openpgp`, `application-priority piv`).
- **Dependencies:** Includes `defs.inc`; operationally depends on `scdaemon`, `gpg-agent`, plus `gpg`/`gpgsm` for key/cert lifecycle and import/export workflows.
- **Integration role:** Practical operator interface for card provisioning, key slot management, and bridging on-card keys into OpenPGP/X.509/SSH usage.
- **Risks:**  
  - Destructive commands (`FACTORY-RESET`, deletion options in `CHECKKEYS`) can irreversibly remove keys/data.  
  - Examples include default PIV credentials and manual auth-key handling; unsafe if copied without hardening.  
  - Mixed interactive/non-interactive command syntax (`--` delimiter, shell redirection quoting) is error-prone.
- **Study notes:** The long PIV/YubiKey walkthrough is effectively an operational runbook; extract step checkpoints and security hardening actions before automation.

