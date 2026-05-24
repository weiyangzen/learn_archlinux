# Research: sources/base-system/sudo/docs/schema.ActiveDirectory

Source group: `group-008238-1a640a278b48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/docs/CODEOWNERS`
- **Purpose:** Declares docs ownership/review responsibility.
- **Important symbols/config:** Single owner handle `@millert`.
- **Dependencies:** GitHub CODEOWNERS behavior.
- **Integration role:** Routes review requests and signals maintainer authority for docs changes.
- **Risks:** Single-person ownership can bottleneck review/merge throughput.
- **Study notes:** `@millert` aligns with Todd C. Miller’s maintainer role seen throughout docs.

## `sources/base-system/sudo/docs/CONTRIBUTING.md`
- **Purpose:** Contributor entrypoint for bugs, patches, PR flow, fuzzing, and translations.
- **Important symbols/config:** Bug channels (`bugzilla`, GitHub issues, mailing list), security handoff to `SECURITY.md`, oss-fuzz/CIFuzz references, Translation Project domains.
- **Dependencies:** GitHub workflows, sudo mailing lists, oss-fuzz infra, GNU gettext, Translation Project.
- **Integration role:** Governance/process contract for external contributions.
- **Risks:** Multiple channels may fragment triage; contributors may still misuse public channels for security issues.
- **Study notes:** Explicitly supports both PR-based and email-diff workflows (important for legacy/open-source contributor styles).

## `sources/base-system/sudo/docs/CONTRIBUTORS.md`
- **Purpose:** Historical attribution ledger for code contributors, translators, and site artwork.
- **Important symbols/config:** Contributor lists; translation contributor section tied to Translation Project.
- **Dependencies:** None at build/runtime; human-maintained metadata.
- **Integration role:** Community recognition, project history, legal/social provenance.
- **Risks:** Declared incomplete; manual updates can lag.
- **Study notes:** Useful for tracing domain expertise and long-term subsystem contributors.

## `sources/base-system/sudo/docs/HISTORY.md`
- **Purpose:** Narrative history of sudo’s origin, maintainership, and major evolution milestones.
- **Important symbols/config:** Key milestones (Root Group rewrite, parser rewrites, LDAP integration, Quest sponsorship ending Feb 2024).
- **Dependencies:** None technical; informational.
- **Integration role:** Context for architectural decisions and licensing lineage.
- **Risks:** Historical narrative may omit low-level technical nuance.
- **Study notes:** Confirms current maintainer and rationale behind long-term feature direction (plugins, logging, fuzzing).

## `sources/base-system/sudo/docs/Makefile.in`
- **Purpose:** Autoconf-templated docs build/install/uninstall pipeline for manpages and ancillary docs.
- **Important symbols/config:** `DOCS`, `DEVDOCS`, `OTHER_DOCS`, `OTHER_DOCS_LDAP`; tools (`SED`, `MANDOC`, `MANCOMPRESS`, `IGOR`); feature toggles (`@LDAP@`, `@LOGSRV@`, `@PYTHON_PLUGIN@`, `DEVEL`); man section macros (`mansectsu`, `mansectform`).
- **Dependencies:** `config.status`, `scripts/install-sh`, `scripts/check_man`, `fixman.sh`, `fixmdoc.sed`, mdoc/man inputs, platform tools (`sed`, `mandoc`, compression tool).
- **Integration role:** Converts `.mdoc.in` -> `.man.in` (in devel mode), instantiates final docs via configure substitutions, installs docs/man pages with optional feature gating.
- **Risks:** Complex sed/mandoc chains are fragile; generated/man source divergence is possible; install compression/symlink logic can vary across platforms.
- **Study notes:** Central place for docs feature-conditional output; good map of which manuals ship under which build flags.

## `sources/base-system/sudo/docs/SECURITY.md`
- **Purpose:** Security vulnerability reporting and disclosure policy.
- **Important symbols/config:** Private reporting email (`Todd.Miller@sudo.ws`), PGP fingerprint/key URLs, coordinated disclosure references.
- **Dependencies:** External email/PGP infrastructure; distro/oss-security coordination.
- **Integration role:** Security process contract separate from general bug reporting.
- **Risks:** Single primary contact may create response bottleneck; users may still report publicly despite warnings.
- **Study notes:** Strongly distinguishes vuln handling from standard bug channels.

## `sources/base-system/sudo/docs/TROUBLESHOOTING.md`
- **Purpose:** FAQ for common build, install, runtime, PAM, LDAP, container, and platform issues.
- **Important symbols/config:** Frequent config flags/options (`--sysconfdir`, `--without-sendmail`, `env_keep`, `use_pty`, etc.), operational fixes (`nosuid`, setuid ownership, PAM lines).
- **Dependencies:** Platform behavior (Linux containers, AIX RBAC, HP-UX PAM, OpenSSL versions), system tools/configs.
- **Integration role:** First-line operational support document, referenced by contributing docs.
- **Risks:** Advice can age with distro/system changes; commands/paths may differ by environment.
- **Study notes:** Good source of real-world failure modes and implied security assumptions.

## `sources/base-system/sudo/docs/UPGRADE.md`
- **Purpose:** Version-by-version compatibility and behavior-change notes for upgrades.
- **Important symbols/config:** Numerous transition points (plugin model, env handling, timestamp formats, sudoers parser semantics, LDAP/schema behavior, default security hardening changes).
- **Dependencies:** Specific sudo versions, OS/platform capabilities, admin config migration actions.
- **Integration role:** Upgrade safety checklist and backward-compatibility map.
- **Risks:** Missing these notes can cause policy breakage or silent behavior drift.
- **Study notes:** Critical reference when debugging regressions after package upgrades.

## `sources/base-system/sudo/docs/cvtsudoers.man.in`
- **Purpose:** Generated man-page source for `cvtsudoers` in classic `man` macro format.
- **Important symbols/config:** Full CLI surface (`-f/-i/-m/-M/-p/-O/-I/-P/-s` etc.), conversion formats (CSV/JSON/LDIF/sudoers), merge rules, config file keywords.
- **Dependencies:** Generated from `cvtsudoers.mdoc.in`; uses autoconf placeholders like `@sysconfdir@`, `@mansectform@`.
- **Integration role:** User-facing reference installed by docs build.
- **Risks:** As generated artifact, manual edits are overwritten; must modify `.mdoc.in` source.
- **Study notes:** Richest functional spec for `cvtsudoers` behavior and edge cases.

## `sources/base-system/sudo/docs/cvtsudoers.mdoc.in`
- **Purpose:** Canonical mdoc source for `cvtsudoers` manual.
- **Important symbols/config:** Same semantic content as `.man.in`, but structured with mdoc macros and cross-references.
- **Dependencies:** `mandoc` + sed pipeline in `docs/Makefile.in` to produce `.man.in`.
- **Integration role:** Authoritative documentation source for generated manual output.
- **Risks:** If `.man.in` is committed and stale, reader confusion is possible; source-of-truth discipline needed.
- **Study notes:** Prefer this file when changing docs; generated `man` output should be treated as derived.

## `sources/base-system/sudo/docs/fixman.sh`
- **Purpose:** Generates a sed script (`fixman.sed`) to post-process generated man pages.
- **Important symbols/config:** HP-UX `.TH` header/footer rewrite block; global substitution turning `0 minutes.` into `unlimited.`.
- **Dependencies:** `uname`, shell, sed script consumption in Makefile rules.
- **Integration role:** Normalizes/manages portability quirks after `mandoc` conversion and config substitution.
- **Risks:** Pattern-based rewrites may miss variant phrasing or unintentionally hit unrelated text.
- **Study notes:** Small but high-impact formatting fix step in docs pipeline.

## `sources/base-system/sudo/docs/fixmdoc.sed`
- **Purpose:** mdoc-side textual normalization for specific phrase output.
- **Important symbols/config:** Replaces `.Li 0` + `minutes.` with `unlimited.`.
- **Dependencies:** Sed invocation in Makefile (`sudoers.mdoc` generation path).
- **Integration role:** Keeps semantic wording consistent in generated mdoc/man outputs.
- **Risks:** Very narrow pattern; changes in upstream phrasing may bypass rewrite.
- **Study notes:** Complements `fixman.sh`; same intent at different stage.

## `sources/base-system/sudo/docs/schema.ActiveDirectory`
- **Purpose:** LDIF schema extension for Active Directory/AD LDS to support LDAP sudoers (`sudoRole` + attributes).
- **Important symbols/config:** OIDs under `1.3.6.1.4.1.15953.9.*`, attributes (`sudoUser`, `sudoHost`, `sudoCommand`, `sudoRunAsUser`, `sudoNotBefore`, `sudoOrder`, etc.), class `sudoRole`.
- **Dependencies:** AD schema modification tooling (`ldifde`), schema naming context, privileged directory admin access.
- **Integration role:** Enables AD-backed sudo policy storage/query compatibility with sudo LDAP mode.
- **Risks:** Schema changes are high-impact and hard to roll back; includes deprecated `sudoRunAs`; AD-specific operational complexity.
- **Study notes:** Includes operator guidance comments and immediate `schemaUpdateNow` modify step.

## `sources/base-system/sudo/docs/schema.IBM_LDAP`
- **Purpose:** IBM Directory Server schema definitions for sudo LDAP attributes/object class.
- **Important symbols/config:** Repeated `dn: cn=schema` modify blocks adding `attributeTypes` + `ibmattributetypes`, plus `objectClasses` for `sudoRole`.
- **Dependencies:** `ldapmodify` with proper bind credentials; IBM-specific schema fields (`DBNAME`, `ACCESS-CLASS`, `LENGTH`).
- **Integration role:** Vendor-specific schema compatibility layer for sudo LDAP deployments.
- **Risks:** Multi-step schema updates can partially apply; case variants (`attributetypes` vs `attributeTypes`) rely on server tolerance.
- **Study notes:** Explicit product naming history (Tivoli/ISDS/ISVD) helps identify target environments.

## `sources/base-system/sudo/docs/schema.OpenLDAP`
- **Purpose:** Static OpenLDAP schema file (`sudo.schema`) for slapd file-based schema config.
- **Important symbols/config:** `attributetype` and `objectclass` definitions matching sudo OIDs and `sudoRole` object.
- **Dependencies:** OpenLDAP schema include/restart workflow.
- **Integration role:** Base schema for traditional (non-OLC) OpenLDAP sudoers LDAP setups.
- **Risks:** Must match deployed sudo/LDAP expectations; deprecated `sudoRunAs` still present for compatibility.
- **Study notes:** References separate OLC-formatted file for dynamic config mode.

## `sources/base-system/sudo/docs/schema.iPlanet`
- **Purpose:** iPlanet/389-style schema entry blob for sudo LDAP object model.
- **Important symbols/config:** `attributeTypes` + `objectClasses` with `X-ORIGIN 'SUDO'`.
- **Dependencies:** Directory server accepting schema entry via `dn: cn=schema` style import.
- **Integration role:** Vendor-specific schema variant enabling same `sudoRole` semantics.
- **Risks:** One-line dense format is harder to review; schema import errors can be opaque.
- **Study notes:** Semantically aligned with OpenLDAP schema, adapted formatting/metadata for iPlanet-family servers.

## `sources/base-system/sudo/docs/schema.olcSudo`
- **Purpose:** OpenLDAP OLC (cn=config) schema object for online configuration.
- **Important symbols/config:** `dn: cn=sudoschema,cn=schema,cn=config`, `olcAttributeTypes`, `olcObjectClasses`.
- **Dependencies:** LDAP add tooling against `cn=config`, proper ACL/admin rights.
- **Integration role:** Dynamic-config alternative to `schema.OpenLDAP`.
- **Risks:** Typographic consistency (`olcattributetypes` vs `olcattributeTypes`) may rely on parser case-insensitivity; cn=config mistakes can affect live directory.
- **Study notes:** Includes attribution for conversion to OLC format.

## `sources/base-system/sudo/docs/sudo.conf.man.in`
- **Purpose:** Generated man-page source for `sudo.conf` (front-end config file spec).
- **Important symbols/config:** Directives `Plugin`, `Path`, `Set`, `Debug`; paths (`askpass`, `devsearch`, `intercept`, `noexec`, `plugin_dir`, conditional `sesh`); settings (`disable_coredump`, `group_source`, `max_groups`, `probe_interfaces`).
- **Dependencies:** Generated from `sudo.conf.mdoc.in`; patched by `sudo.conf.man.in.sed`; autoconf macros.
- **Integration role:** Primary admin reference for configuring sudo front-end/plugin loading.
- **Risks:** Generated artifact drift if edited directly; versioned behavior notes may be overlooked by operators.
- **Study notes:** Documents compatibility behavior around `sudoers_audit` transition (1.9.1+).

## `sources/base-system/sudo/docs/sudo.conf.man.in.sed`
- **Purpose:** Sed transform to inject conditional troff guards into generated `sudo.conf` man source.
- **Important symbols/config:** Prepends `.nr SL @SEMAN@`; wraps `sesh` section with `.if \n(SL` guard.
- **Dependencies:** Applied during docs generation from mdoc/man pipeline.
- **Integration role:** Ensures SELinux-specific docs appear only when relevant build macro is enabled.
- **Risks:** Pattern-sensitive; upstream formatting changes can break insertion points.
- **Study notes:** Mirrors similar conditionalization strategy used for `sudo.man.in.sed`.

## `sources/base-system/sudo/docs/sudo.conf.mdoc.in`
- **Purpose:** Canonical mdoc source for `sudo.conf` manual.
- **Important symbols/config:** Full authoritative syntax/semantics for plugin config and debug subsystem taxonomy.
- **Dependencies:** `mandoc` and sed post-processing in docs Makefile.
- **Integration role:** Source-of-truth doc for generated man page and administrator guidance.
- **Risks:** Contains version-conditional statements; stale assumptions can mislead if not kept aligned with code.
- **Study notes:** Valuable for mapping runtime behavior flags to config keys.

## `sources/base-system/sudo/docs/sudo.man.in`
- **Purpose:** Generated `man` source for core `sudo`/`sudoedit` command reference.
- **Important symbols/config:** Exhaustive CLI/options, execution model, signal handling, plugin architecture, security notes, env vars, diagnostics; build-conditional sections via macros (`@SEMAN@`, `@BAMAN@`, `@LCMAN@`, `@PSMAN@`).
- **Dependencies:** Generated from `sudo.mdoc.in` (not shown here) plus `sudo.man.in.sed` and configure substitutions.
- **Integration role:** Canonical user/admin runtime behavior spec.
- **Risks:** Very large and macro-conditioned; easy for implementation/doc divergence if generation pipeline is not consistently run.
- **Study notes:** “Process model” and “Security notes” sections are key for understanding post-1.9.14 PTY defaults and operational implications.

## `sources/base-system/sudo/docs/sudo.man.in.sed`
- **Purpose:** Sed post-processor adding conditional troff wrappers and macro registers to generated `sudo.man.in`.
- **Important symbols/config:** Injects `.nr` values; conditionally includes options/sections for BSD auth (`BA`), login class (`LC`), SELinux (`SL`), Solaris project/privileges (`PS`).
- **Dependencies:** Relies on exact textual anchors (`.TP` blocks, option headings) in generated man output.
- **Integration role:** Platform-specific documentation shaping without duplicating full manual variants.
- **Risks:** Fragile to textual shifts; missed anchors can silently expose/hide wrong sections.
- **Study notes:** Essential piece of doc portability layer across OS feature matrices.

