# Group Research Trace: group-000441-178ae3e9d5c5

## Scope Summary
This group covers the Arch Linux `gnupg` packaging subtree under `sources/arch-packaging/packages/gnupg`, including:
- Build metadata and automation (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `REUSE.toml`, `.git`, install hooks, LICENSE).
- A substantial downstream patch stack (security hardening, import correctness, compliance-mode behavior, default crypto policy, systemd/keyboxd support, UX hardening).
- Runtime integration assets (user/system template systemd units/sockets, keyboxd manpage).

## Overall Integration Picture
- `PKGBUILD` is the orchestration center: applies all patches, builds/tests upstream gnupg, installs binaries/docs/licenses, and deploys systemd units.
- Patchset indicates strong downstream policy preferences:
  - modern digest defaults (SHA-512)
  - interoperability-focused compliance defaults (`openpgp`)
  - stricter parser acceptance in signature/key contexts
  - active systemd supervised daemon support (including keyboxd)
- Unit files create a complete socket-activation matrix for default and per-homedir instances across `dirmngr`, `gpg-agent`, and `keyboxd`.

## Cross-Cutting Risks
- Large local patch delta increases maintenance/rebase burden each upstream release.
- Compliance/default changes can alter user-visible cryptographic behavior and interoperability assumptions.
- Supervised mode reliance ties package behavior to systemd integration details and daemon option stability.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/gnupg/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0001-gpg-accept-subkeys-with-a-good-revocation-but-no-sel.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0002-gpg-allow-import-of-previously-known-keys-even-witho.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0003-tests-add-test-cases-for-import-without-uid.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0004-gpg-drop-import-clean-from-default-keyserver-import-.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0005-avoid-systemd-deprecation-warning.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0006-Add-systemd-support-for-keyboxd.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0007-Ship-sample-systemd-unit-files.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0008-gpg-default-El-Gamal-to-3072-bit-keys.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0009-gpg-Always-support-and-default-to-using-SHA-512.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0010-gpg-Prefer-SHA-512-and-SHA-384-in-personal-digest-pr.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0011-Avoid-simple-memory-dumps-via-ptrace.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0012-Disallow-compressed-signatures-and-certificates.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0013-ssh-agent-emulation-under-systemd-inject-SSH_AUTH_SO.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0014-gpg-Sync-compliance-mode-cleanup-with-master.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0015-gpg-emit-RSA-pubkey-algorithm-when-in-compatibility-.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0016-gpg-Reintroduce-openpgp-as-distinct-from-rfc4880.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0017-gpg-Emit-LibrePGP-material-only-in-compliance-gnupg.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0018-gpg-gpgconf-list-report-actual-compliance-mode.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0019-gpg-Default-to-compliance-openpgp.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0020-gpg-Fix-newlines-in-Cleartext-Signature-Framework-CS.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0021-Add-keyboxd-systemd-support.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0022-Support-large-RSA-keygen-in-non-batch-mode.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0023-gpg-Verify-Text-mode-Signatures-over-binary-Literal-.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/0024-gpg-Do-not-use-a-default-when-asking-for-another-out.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/REUSE.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/dirmngr.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/dirmngr.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/dirmngr@.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/dirmngr@.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gnupg-2.4-avoid_beta_warning.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gnupg.install_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent-browser.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent-browser@.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent-extra.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent-extra@.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent-ssh.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent-ssh@.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent@.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/gpg-agent@.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/keyboxd.8_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/keyboxd.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/keyboxd.socket_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/keyboxd@.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/gnupg/keyboxd@.socket_research.md`
