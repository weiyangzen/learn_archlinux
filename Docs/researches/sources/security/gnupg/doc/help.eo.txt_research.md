# Research: sources/security/gnupg/doc/help.eo.txt

Source group: `group-026448-08b443cc1c4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/doc/gpgsm.texi`
- **Purpose:** Full Texinfo/manpage source for `gpgsm` (S/MIME/CMS + X.509 tool), covering CLI, config files, unattended mode, and Assuan server protocol.
- **Important symbols/config:** Major command families (`--encrypt`, `--decrypt`, `--sign`, `--verify`, `--generate-key`, import/export/list/delete); trust/validation controls (`--validation-model`, CRL/OCSP toggles, `--always-trust`, `--require-compliance`); file anchors (`gpgsm.conf`, `policies.txt`, `qualified.txt`, `pubring.kbx`, `trustlist.txt` references); server commands (`RECIPIENT`, `SIGNER`, `ENCRYPT`, `DECRYPT`, `LISTKEYS`, `OPTION`, `GETINFO`).
- **Dependencies:** `gpg-agent`, `dirmngr`, `scdaemon`, `pinentry`, `gpg-protect-tool`, keybox/key storage; Assuan transport for server mode.
- **Integration role:** Canonical operator/developer contract for S/MIME backend behavior, frontend automation (`--status-fd`), and inter-process command semantics.
- **Risks:** Security-sensitive options can weaken guarantees (`--debug-no-chain-validation`, `--ignore-cert-extension`, `--always-trust`, `--no-protection`, disabling CRL/OCSP); some options marked obsolete/ignored can mislead operators; protocol clients must parse multiple status lines correctly.
- **Study notes:** Prioritize sections “Automated signature checking”, “CSR and certificate creation parameter file”, and server `OPTION` semantics; map doc options to runtime defaults in `gpgsm.conf`/`dirmngr.conf`.

### `sources/security/gnupg/doc/gpgv.texi`
- **Purpose:** Manpage source for `gpgv`, a minimal signature-verification-only OpenPGP tool.
- **Important symbols/config:** Trust model is keyring-whitelist based; default keyring lookup (`trustedkeys.kbx` then `trustedkeys.gpg`) unless `--keyring` specified; status/logging FDs (`--status-fd`, `--logger-fd`, `--log-file`); policy knobs like `--weak-digest`, `--assert-pubkey-algo`.
- **Dependencies:** GnuPG homedir (`--homedir`/`GNUPGHOME`), trusted keybox files, shared option include `opt-homedir.texi`.
- **Integration role:** Lightweight verifier for pipelines needing deterministic signature checks without full Web-of-Trust logic.
- **Risks:** Explicitly assumes listed keys are trustworthy and does not check expired/revoked keys; misuse can over-trust stale/compromised keys.
- **Study notes:** Treat `gpgv` as a policy-enforced verifier only when keyring curation is externalized and rigorous.

### `sources/security/gnupg/doc/gpl.texi`
- **Purpose:** Embedded GNU GPLv3 legal text for distribution in manuals/docs.
- **Important symbols/config:** Texinfo structure (`@node Copying`, numbered sections, application template text), legal definitions and redistribution/modification terms.
- **Dependencies:** Included into higher-level Texinfo manuals; no runtime code dependency.
- **Integration role:** Supplies licensing obligations and notices for GnuPG documentation/release artifacts.
- **Risks:** Any accidental edits can create legal inconsistency; should track exact upstream GPL wording.
- **Study notes:** Not an implementation spec; relevant mainly for compliance, packaging, and downstream redistribution workflows.

### `sources/security/gnupg/doc/help.be.txt`
- **Purpose:** Locale help text file intended for Belarusian (`be`) interactive prompts.
- **Important symbols/config:** Help-entry key format (`.<topic>` ... `.` terminator); most keys are disabled as `.#...` with `fixme` comments.
- **Dependencies:** Loaded by GnuPG/pinentry help lookup via locale filename convention.
- **Integration role:** Currently behaves as untranslated template/fallback source, not production-localized UX.
- **Risks:** Users in this locale likely get English placeholders; commented keys may be ignored entirely.
- **Study notes:** Translation completion requires removing `#` from key lines and providing localized strings consistently.

### `sources/security/gnupg/doc/help.ca.txt`
- **Purpose:** Intended Catalan (`ca`) help prompts.
- **Important symbols/config:** Same key/value block structure; entries remain mostly `.#...` with `fixme`.
- **Dependencies:** Locale-based help dispatch in GnuPG docs/help system.
- **Integration role:** Placeholder localization file.
- **Risks:** Incomplete localization, inconsistent user guidance.
- **Study notes:** Low-hanging i18n task: activate keys and translate high-frequency prompts first (keygen/sign/revocation/passphrase).

### `sources/security/gnupg/doc/help.cs.txt`
- **Purpose:** Intended Czech (`cs`) help prompts.
- **Important symbols/config:** Untranslated template format; commented-out keys.
- **Dependencies:** Same help loader mechanism.
- **Integration role:** Stub locale file.
- **Risks:** No effective Czech UX text for prompts.
- **Study notes:** Needs full translation and key activation pass.

### `sources/security/gnupg/doc/help.da.txt`
- **Purpose:** Intended Danish (`da`) help prompts.
- **Important symbols/config:** Template entries still commented with `fixme`.
- **Dependencies:** GnuPG help text resolver.
- **Integration role:** Placeholder locale asset.
- **Risks:** Likely fallback to default language; untranslated security prompts may reduce usability.
- **Study notes:** Same remediation pattern as other stub locale files.

### `sources/security/gnupg/doc/help.de.txt`
- **Purpose:** German (`de`) localized online help with active entries.
- **Important symbols/config:** Active keys (`.gpg.*`) plus sample commented pinentry tooltip; includes localized command-letter mappings in keygen UI text.
- **Dependencies:** UTF-8 encoding, `help.txt` format compatibility, pinentry/GnuPG help lookup.
- **Integration role:** Production-quality locale reference; useful as model for translating other locales.
- **Risks:** Minor typos/legacy phrasing can persist; command-letter localization must stay aligned with actual UI choices.
- **Study notes:** Best comparative baseline against stub locales to identify missing key coverage.

### `sources/security/gnupg/doc/help.el.txt`
- **Purpose:** Intended Greek (`el`) help prompts.
- **Important symbols/config:** Mostly English template text with commented keys and `fixme`.
- **Dependencies:** Standard locale help loading.
- **Integration role:** Non-final localization stub.
- **Risks:** Greek users may not get localized guidance.
- **Study notes:** Same activation/translation workflow needed.

### `sources/security/gnupg/doc/help.eo.txt`
- **Purpose:** Intended Esperanto (`eo`) help prompts.
- **Important symbols/config:** Commented template entries; untranslated.
- **Dependencies:** GnuPG locale help mechanism.
- **Integration role:** Placeholder.
- **Risks:** Inactive help keys.
- **Study notes:** Requires full i18n completion.

### `sources/security/gnupg/doc/help.es.txt`
- **Purpose:** Spanish (`es`) localized help prompts.
- **Important symbols/config:** Active `.gpg.*` keys with translated guidance for trust, keygen, signatures, revocation.
- **Dependencies:** UTF-8 text, parser expecting dot-delimited entry blocks.
- **Integration role:** Functional user-facing locale.
- **Risks:** A few wording/orthography inconsistencies; ensure command-letter mappings match runtime prompts.
- **Study notes:** Good candidate as another mature translation baseline.

### `sources/security/gnupg/doc/help.et.txt`
- **Purpose:** Intended Estonian (`et`) help prompts.
- **Important symbols/config:** Stubbed `.#...` keys with untranslated English content.
- **Dependencies:** Locale lookup path.
- **Integration role:** Placeholder localization.
- **Risks:** No native-language help despite locale file presence.
- **Study notes:** Same translation backlog category as `be/ca/cs/da/el/eo/gl`.

### `sources/security/gnupg/doc/help.fi.txt`
- **Purpose:** Finnish (`fi`) help prompts, partially translated.
- **Important symbols/config:** Mix of active translated entries and remaining commented `fixme` keys (`gpg.keygen.algo`, `gpg.keyedit.sign_all.okay`).
- **Dependencies:** Help parser + locale loader.
- **Integration role:** Partially usable localization.
- **Risks:** Mixed-language UX in security prompts can confuse users.
- **Study notes:** Prioritize finishing the remaining commented keys for consistency.

### `sources/security/gnupg/doc/help.fr.txt`
- **Purpose:** French (`fr`) localized help prompts.
- **Important symbols/config:** Active comprehensive `.gpg.*` entries for trust/keygen/sign/revocation flows.
- **Dependencies:** Standard help system and UTF-8 handling.
- **Integration role:** Mature locale file likely used in production.
- **Risks:** Terminology drift versus current UI wording over time.
- **Study notes:** Strong reference for style and completeness in Romance-language translations.

### `sources/security/gnupg/doc/help.gl.txt`
- **Purpose:** Intended Galician (`gl`) help prompts.
- **Important symbols/config:** Entirely/mostly commented template with `fixme`.
- **Dependencies:** Locale help dispatch.
- **Integration role:** Stub.
- **Risks:** False sense of locale support.
- **Study notes:** Needs same full translation activation pass as other stub locales.

### `sources/security/gnupg/doc/help.hu.txt`
- **Purpose:** Hungarian (`hu`) help prompts, partially translated.
- **Important symbols/config:** Most keys active and localized; some still commented/untranslated (e.g., keygen algorithm, sign-all).
- **Dependencies:** Help file parser, locale matching.
- **Integration role:** Mostly usable locale with gaps.
- **Risks:** Inconsistent language switches during critical operations.
- **Study notes:** Patch missing keys and verify mnemonic letters align with Hungarian prompt commands.

### `sources/security/gnupg/doc/help.id.txt`
- **Purpose:** Indonesian (`id`) help prompts, partially translated.
- **Important symbols/config:** Many active translations; some keys remain commented/untranslated; visible terminology inconsistency (`yes`/`ya`, mixed English labels).
- **Dependencies:** Locale help infrastructure.
- **Integration role:** Usable but uneven localization quality.
- **Risks:** Mixed-language and phrasing quality may degrade operator decisions in trust/revocation flows.
- **Study notes:** Needs editorial normalization plus completion of remaining `fixme` entries.

### `sources/security/gnupg/doc/help.it.txt`
- **Purpose:** Italian (`it`) help prompts, mostly translated.
- **Important symbols/config:** Active prompt set with remaining commented untranslated entries (e.g., keygen algo, sign-all).
- **Dependencies:** Standard GnuPG help loading.
- **Integration role:** Mostly functional locale with minor gaps.
- **Risks:** Partial English fallback in key steps.
- **Study notes:** Finish untranslated keys and run consistency review for quote style and command labels.

### `sources/security/gnupg/doc/help.ja.txt`
- **Purpose:** Japanese (`ja`) localized help, including extended entries beyond basic `gpg.*` prompts.
- **Important symbols/config:** Active entries for `pinentry`, `gnupg.agent-problem`, `gnupg.dirmngr-problem`, `gpgsm.*` audit/help topics, TOFU conflict guidance; includes operational troubleshooting text.
- **Dependencies:** Pinentry integration, GnuPG component error/help hooks, UTF-8/multibyte handling.
- **Integration role:** Rich locale file that covers both user prompts and component-level diagnostic guidance.
- **Risks:** Longer explanatory text can drift from current behavior/options; references to external URLs or behavior may age.
- **Study notes:** High-value file for understanding help key taxonomy beyond `gpg.*`; use as reference for adding localized operational diagnostics in other locales.

