# Research: sources/security/gnupg/doc/a-decade-of-gnupg.txt

Source group: `group-026443-b8808709c73d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/doc/ChangeLog-2011`
- **Purpose:** Historical documentation change log (2002–2011) for the `doc/` tree; explicitly notes that after **2011-12-01** changes moved to Git commit logs.
- **Important symbols/config:** Mentions many doc artifacts (`gpg.texi`, `DETAILS`, `yat2m.c`, `Makefile.am`, help files, manpage generation inputs).
- **Dependencies:** Tied to Texinfo/manpage tooling (`makeinfo`, `yat2m`) and to component docs (`gpg`, `gpgsm`, `agent`, `scdaemon`, `dirmngr`).
- **Integration role:** Serves as migration bridge from file-based changelogs to VCS-based release process (`make dist` generated top-level changelog).
- **Risks:** Not authoritative after 2011-12-01; entries are useful for archeology but easy to misread as current behavior.
- **Study notes:** Use this to trace when documentation semantics changed (e.g., `--with-colons`, status codes), then confirm in current `DETAILS` and code.

## `sources/security/gnupg/doc/DCO`
- **Purpose:** Developer Certificate of Origin text contributors sign off against.
- **Important symbols/config:** Clauses (a)–(d), plus required `Signed-off-by: Name <mail>`.
- **Dependencies:** Referenced by contribution policy in `HACKING`.
- **Integration role:** Legal/process gate for accepting contributions without FSF assignment path.
- **Risks:** Signature format mismatch or incomplete certification can block contribution acceptance.
- **Study notes:** Treat as process contract; pair with commit message requirements in `HACKING`.

## `sources/security/gnupg/doc/DETAILS`
- **Purpose:** Core machine-interface and internal-format spec for GnuPG/GPGSM output and internals.
- **Important symbols/config:**  
  - `--with-colons` record model and fields 1–21 (`pub`, `uid`, `fpr`, `grp`, `cfg`, etc.).  
  - `--status-fd` status keywords (`GOODSIG`, `VALIDSIG`, `DECRYPTION_*`, `IMPORT_RES`, `TRUST_*`, etc.).  
  - TrustDB record formats (`RECTYPE_VER`, `HTBL`, `HLST`, `TRUST`, `VALID`, `FREE`).  
  - TOFU SQLite schema, GNU S2K extension types, TRUST packet extension, debug flag map.
- **Dependencies:** OpenPGP/CMS RFCs, Libgcrypt algorithm IDs, Assuan inter-component status lines.
- **Integration role:** Primary compatibility contract for frontends/parsers and automation that consume GnuPG output.
- **Risks:** Parsers that assume fixed field counts/order or exhaustive keyword sets will break; timestamps may be epoch or ISO-8601; many legacy/obsolete entries coexist with current ones.
- **Study notes:** Build parsers as forward-compatible (ignore unknown fields/records/extra args); validate against this file before relying on CLI output.

## `sources/security/gnupg/doc/FAQ`
- **Purpose:** Stub file redirecting users to online FAQ.
- **Important symbols/config:** Canonical URLs for HTML/text FAQ.
- **Dependencies:** External website availability.
- **Integration role:** Keeps tarball lightweight while pointing to live docs.
- **Risks:** Offline/docset users get minimal help; link rot risk over long term.
- **Study notes:** Treat this file as pointer only; content authority is on `gnupg.org`.

## `sources/security/gnupg/doc/HACKING`
- **Purpose:** Contributor handbook (workflow, coding rules, commit conventions, patch submission).
- **Important symbols/config:**  
  - “No more ChangeLog files” policy from **2011-12-01**.  
  - Commit format/scissor rules, subsystem prefixes (`gpg`, `scd`, `doc`, etc.).  
  - DCO-based contribution/legal flow and `Signed-off-by`.  
  - Coding standards (memory APIs, error variable naming, limited C99 usage).
- **Dependencies:** Git workflow, mailing list patch process, `DCO`.
- **Integration role:** Defines social/technical contract for patches and consistency across modules.
- **Risks:** Deviating from message format or sign-off expectations can break release tooling/review flow; some roadmap sections are explicitly outdated.
- **Study notes:** Use as process truth for contribution mechanics; verify technical architecture details against current code before acting.

## `sources/security/gnupg/doc/KEYSERVER`
- **Purpose:** Machine-readable keyserver listing protocol format (colon records).
- **Important symbols/config:** `info:` header, `pub:` and `uid:` line schemas, RFC-2440 algo/date semantics, `%` escaping rules.
- **Dependencies:** Keyserver implementations and client parsers.
- **Integration role:** Interop contract for listing/search responses in keyserver ecosystems.
- **Risks:** Trustworthiness caveat is explicit (server-side flags like revoked are untrusted until local crypto verification).
- **Study notes:** Implement tolerant parsing (empty trailing fields allowed; case-insensitive except escaped UID content).

## `sources/security/gnupg/doc/Makefile.am`
- **Purpose:** Automake build/distribution rules for documentation, manpages, help files, and generated artifacts.
- **Important symbols/config:**  
  - `EXTRA_DIST`, `dist_pkgdata_DATA`, `nobase_dist_doc_DATA`.  
  - Texinfo pipeline (`info_TEXINFOS`, `gnupg_TEXINFOS`).  
  - `yat2m` man/html generation and lock/stamp coordination.  
  - `defsincdate` from git timestamp or `SOURCE_DATE_EPOCH`.  
  - Maintainer-only image conversion rules (`convert`, `fig2dev`).
- **Dependencies:** Automake/autoconf, Texinfo, `yat2m`, image tools, git for reproducible dates.
- **Integration role:** Central doc build orchestrator used by release and packaging workflows.
- **Risks:** Non-maintainer environments may miss toolchain pieces; timestamp/date generation differs inside/outside git trees.
- **Study notes:** If docs/manpages mismatch, inspect `yat2m-stamp`, `defsincdate`, and maintainer-mode prerequisites first.

## `sources/security/gnupg/doc/Notes`
- **Purpose:** Informal operational notes/Q&A (mostly gpgsm, trustlist, CRL handling, legacy module overview).
- **Important symbols/config:** `--allow-mark-trusted`, `trustlist.txt`, `--call-dirmngr LOAD`, keygrip/private key file paths, `gpg-protect-tool` usage.
- **Dependencies:** `gpgsm`, `gpg-agent`, `dirmngr`, smartcard/keybox internals.
- **Integration role:** Supplemental practitioner knowledge beyond formal manual sections.
- **Risks:** Contains old terminology and CVS-era references; likely partially stale for modern versions.
- **Study notes:** Useful as historical troubleshooting context, but verify each command/flag against current manual before operational use.

## `sources/security/gnupg/doc/OpenPGP`
- **Purpose:** Legacy compatibility notes between GnuPG and OpenPGP/PGP implementations.
- **Important symbols/config:** Discusses RFC2440-era behavior, v3/v4 signature/key compatibility, `--force-v3-sigs`, GNU S2K mode 101 reference.
- **Dependencies:** Historical PGP version behaviors and old RFC lineage.
- **Integration role:** Background for why compatibility flags and historical constraints exist.
- **Risks:** File explicitly predates RFC4880 and includes updates inline; easy to misapply to modern defaults.
- **Study notes:** Use for historical reasoning only; prefer current manuals/`DETAILS` for active behavior.

## `sources/security/gnupg/doc/TRANSLATE`
- **Purpose:** Translation policy and mechanics note.
- **Important symbols/config:** Alternate-match syntax (`yes|yes` patterns), `help.LL.txt` workflow, enabling entries by removing `#` after leading dot keys.
- **Dependencies:** `.po` translation flow plus text-based help files.
- **Integration role:** Prevents i18n regressions in security-sensitive prompts/help.
- **Risks:** Incorrect translations can cause security misunderstandings; process intentionally routes updates via mailing list rather than robot.
- **Study notes:** Focus on prompt-matching strings and help file key conventions to avoid breaking interactive logic.

## `sources/security/gnupg/doc/a-decade-of-gnupg.txt`
- **Purpose:** Historical narrative of GnuPG’s first decade and ecosystem context.
- **Important symbols/config:** Timeline, patent/export-control background, project milestones and references.
- **Dependencies:** None at build/runtime; documentation-only.
- **Integration role:** Context-setting artifact for project history and design motivations.
- **Risks:** Not a technical spec; includes external links likely partially stale.
- **Study notes:** Good for architectural/policy rationale, not for implementation details.

## `sources/security/gnupg/doc/ad-query-hints.org`
- **Purpose:** Practical Active Directory LDAP query hints and filter examples.
- **Important symbols/config:** `ad_query` examples, `userAccountControl` bit flags, LDAP matching rules OIDs (`1.2.840.113556.1.4.803/.804`).
- **Dependencies:** AD schema/LDAP behavior and external Microsoft docs.
- **Integration role:** Aids directory integration troubleshooting and query construction.
- **Risks:** Warns about naive bitmask filters; incorrect filters can include disabled/locked accounts.
- **Study notes:** Validate returned flags explicitly in client logic, not only in LDAP filter predicates.

## `sources/security/gnupg/doc/announce-2.0.txt`
- **Purpose:** Release announcement for GnuPG 2.0.0 (feature and distribution messaging).
- **Important symbols/config:** Module split summary (`gpg-agent`, `gpgsm`, `scdaemon`, `gpgconf`), integrity-check instructions, SHA-1 checksum.
- **Dependencies:** Historical release infra (FTP/mirrors, signing practices at that time).
- **Integration role:** Captures intended positioning of 2.0 vs 1.4 branches.
- **Risks:** Operational instructions and links are historical; cryptographic verification guidance reflects period practices.
- **Study notes:** Use as release-history context, not as current install/security procedure.

## `sources/security/gnupg/doc/announce-2.1.txt`
- **Purpose:** Release announcement for GnuPG 2.1.0 (“modern” branch introduction).
- **Important symbols/config:** Migration notes (`secring.gpg` removal, ECC availability, dirmngr integration), release signing key list, SHA-1 checksums.
- **Dependencies:** Historical mirror/wiki/signing-key state.
- **Integration role:** Documents major architectural transition points relevant to later behavior.
- **Risks:** Co-installation and operational guidance is release-era specific; key expiry dates and URLs are archival.
- **Study notes:** Helpful for understanding why modern key storage/listing changed; verify all procedures against present docs.

## `sources/security/gnupg/doc/com-certs.pem`
- **Purpose:** Bundled common certificates for initial keybox creation.
- **Important symbols/config:** PEM blocks plus metadata comments; includes CAcert root and STEED self-signing cert.
- **Dependencies:** X.509 trust processing in GnuPG/gpgsm.
- **Integration role:** Seed trust material for documentation/examples and bootstrap workflows.
- **Risks:** Embedded roots can age out or become policy-inappropriate; shipping trust anchors is high-sensitivity.
- **Study notes:** Treat as curated historical bundle; review trust relevance and validity windows before operational trust decisions.

## `sources/security/gnupg/doc/contrib.texi`
- **Purpose:** Contributor acknowledgment section for manual.
- **Important symbols/config:** Texinfo node `Contributors`.
- **Dependencies:** Included in `gnupg.texi` build.
- **Integration role:** Human/project credit record in published docs.
- **Risks:** Staleness/omissions likely over time; not technical.
- **Study notes:** No protocol impact; doc-maintenance artifact only.

## `sources/security/gnupg/doc/debugging.texi`
- **Purpose:** Manual chapter for troubleshooting, tools, common failures, and architecture overview pointers.
- **Important symbols/config:** `kbxutil` usage, known failure patterns (`GPG_TTY`, OCSP config, Wine console, keyserver anomalies), module diagrams.
- **Dependencies:** Runtime tools (`kbxutil`, `watchgnupg`, `gpg-connect-agent`) and component configuration.
- **Integration role:** Frontline operational debugging guide tying user-visible errors to subsystem boundaries.
- **Risks:** Some examples are environment/version specific; users may apply fixes too broadly.
- **Study notes:** Start here for symptom triage, then deep-dive into `DETAILS`/component manuals for protocol-level diagnosis.

## `sources/security/gnupg/doc/dirmngr.texi`
- **Purpose:** Full manual for `dirmngr` command, config, signals, examples, and Assuan protocol.
- **Important symbols/config:**  
  - Commands (`--daemon`, `--server`, CRL load/list/fetch).  
  - Network/security options (`--use-tor`, resolver/proxy controls, LDAP/OCSP/TLS settings).  
  - Cert trust inputs (`trusted-certs`, `extra-certs`, `hkp-cacert`).  
  - Assuan commands (`LOOKUP`, `ISVALID`, `CHECKCRL`, `CHECKOCSP`, `CACHECERT`, `VALIDATE`).
- **Dependencies:** `gpg/gpgsm/gpg-connect-agent`, LDAP/HTTP/TLS stack, system trust stores, Tor/proxy environment.
- **Integration role:** Authoritative interface and behavior contract for network-facing certificate/keyserver services.
- **Risks:** Misconfiguration can leak metadata (OCSP/privacy, proxying), weaken trust validation (ignored extensions/certs), or break availability.
- **Study notes:** For integrations, prioritize Assuan command semantics and trust-store precedence; for ops, review Tor/proxy and OCSP defaults carefully.

