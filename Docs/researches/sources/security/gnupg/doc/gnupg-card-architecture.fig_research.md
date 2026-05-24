# Research: sources/security/gnupg/doc/gnupg-card-architecture.fig

Source group: `group-026444-2d45f0e6fd85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/doc/faq.org`
- **Purpose:** User-facing FAQ for GnuPG usage, interoperability, installation, and troubleshooting.
- **Important symbols/config:** Org metadata and export controls (`#+TITLE`, `#+OPTIONS`, `#+LINK`, `#+STYLE`), extensive `CUSTOM_ID` anchors for stable section links, and many CLI examples (`gpg --verify`, `--batch`, `--homedir`, `--encrypt-to`, etc.).
- **Dependencies:** Org-mode/Texinfo-style doc workflow, GnuPG CLI behavior, and external web links (docs, mailing lists, keyservers, bug tracker).
- **Integration role:** Historical support document and migration knowledge source; not runtime code, but influences user/operator behavior.
- **Risks:** File explicitly warns it is heavily outdated; many recommendations are version-specific (1.0.x/1.1.x era), with obsolete interoperability/security guidance if applied blindly today.
- **Study notes:** Treat as historical context; verify any operational guidance against current manpages/manuals before reuse.

### `sources/security/gnupg/doc/fdl.texi`
- **Purpose:** Bundled GNU Free Documentation License (GFDL) text for manual redistribution/modification terms.
- **Important symbols/config:** Texinfo structural nodes (`@node`, `@appendix`, `@enumerate`), defined legal terms (Invariant Sections, Cover Texts, Transparent/Opaque copies), and addendum template.
- **Dependencies:** Texinfo build chain for rendering into manuals.
- **Integration role:** Legal appendix included in generated documentation artifacts.
- **Risks:** Legal text is normative; accidental edits can create compliance issues. Version here is GFDL 1.1 (historical).
- **Study notes:** Cross-check with top-level manual license notice to confirm expected GFDL version in this tree.

### `sources/security/gnupg/doc/glossary.texi`
- **Purpose:** Short glossary for certificate/OpenPGP terminology used in docs.
- **Important symbols/config:** `@table @samp` entries for ARL, CRL, CSR, CMS, OCSP, Keygrip, Shell/Chain model, X.509.
- **Dependencies:** Texinfo include/render path and surrounding manual sections that reference terms.
- **Integration role:** Terminology normalization for readers of smartcard/X.509/OpenPGP docs.
- **Risks:** Some references/wording are historically dated (older RFC references; minor typos), which can mislead if treated as current standards text.
- **Study notes:** Useful as conceptual map; validate standards references against current RFC set when doing protocol work.

### `sources/security/gnupg/doc/gnupg-badge-openpgp.jpg`
- **Purpose:** Raster badge asset (OpenPGP branding/illustration) for docs/web outputs.
- **Important symbols/config:** JPEG/JFIF binary; compressed image stream only (no editable vector structure).  
- **Dependencies:** Image consumers (HTML, PDF, doc build packaging).
- **Integration role:** Static visual asset referenced by documentation/publishing flows.
- **Risks:** Binary asset is hard to diff/review; provenance/edit history not self-describing. Likely duplicated content with PDF badge variant.
- **Study notes:** If updates are needed, keep source/editable original in sync and document generation path.

### `sources/security/gnupg/doc/gnupg-badge-openpgp.pdf`
- **Purpose:** PDF container version of the OpenPGP badge image.
- **Important symbols/config:** Single-page PDF 1.3; embedded `/Subtype/Image` with `/Filter /DCTDecode`; metadata shows Ghostscript/GIMP pipeline and 2006 creation/modification timestamps.
- **Dependencies:** PDF renderers and doc toolchains that embed/link PDF graphics.
- **Integration role:** Print/document-friendly alternative to raster web asset.
- **Risks:** Legacy producer toolchain and old metadata suggest stale asset path; binary-only diffs are opaque.
- **Study notes:** If replacing branding, update both JPG/PDF consistently and verify downstream references.

### `sources/security/gnupg/doc/gnupg-card-architecture.fig`
- **Purpose:** Xfig source diagram of GnuPG smartcard architecture and IPC/data paths.
- **Important symbols/config:** Labels for `gpg 1.4`, `gpg-agent`, `scdaemon`, `pinentry`, `Assuan`, `PC/SC`, `CCID`, `CT-API`, `OpenPGP`, `PKCS#15`, `NKS`, `ssh-agent`, `pcsd`, plus line-style legend for IPC/internal/alternative paths.
- **Dependencies:** Xfig/fig2dev tooling to render into distributable formats; architecture assumptions from specific GnuPG generation.
- **Integration role:** Developer documentation artifact explaining component boundaries and access routes.
- **Risks:** Diagram appears era-specific (explicit `gpg 1.4` and older component naming), so it may not match current architecture.
- **Study notes:** Render and compare against current agent/scdaemon docs before using for design decisions.

### `sources/security/gnupg/doc/gnupg-logo-tr.png`
- **Purpose:** Transparent PNG logo asset for documentation/web branding.
- **Important symbols/config:** PNG with alpha channel (`IHDR` color type 6), sRGB/profile chunks, fixed raster dimensions.
- **Dependencies:** Web/doc frontends that display project branding.
- **Integration role:** Shared static logo for pages/manual front matter.
- **Risks:** Binary-only reviewability; branding consistency issues if multiple logo variants drift.
- **Study notes:** Keep canonical source and exported PNG variants tracked; verify all references when refreshing branding.

