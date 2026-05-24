# Research: sources/security/gnutls/devel/perlasm/sha1-ssse3-x86_64.pl.license

Source group: `group-026522-b75feaf328e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/devel/perlasm/aes-aarch64.pl.license`
- **Purpose:** License header for the AArch64 AES perlasm generator source.
- **Important symbols/config:** No code symbols; legal terms only. Dual path: BSD-style terms or GPL alternative; marked auto-generated.
- **Dependencies:** Tied to corresponding `aes-aarch64.pl` provenance and distribution packaging.
- **Integration role:** Provides redistributor obligations for ARM64 AES assembly-generation source in GnuTLS/OpenSSL-derived perlasm set.
- **Risks / study notes:** Track dual-licensing choice consistently in downstream packaging; avoid editing generated license files manually.

### `sources/security/gnutls/devel/perlasm/aes-ssse3-x86.pl.license`
- **Purpose:** License notice for x86 SSSE3 constant-time AES core script.
- **Important symbols/config:** Public-domain statement (Mike Hamburg, vpaes references); no code/config primitives.
- **Dependencies:** Legal provenance depends on vpaes upstream attribution links.
- **Integration role:** Documents permissive status of SSSE3 AES implementation material in perlasm tree.
- **Risks / study notes:** “Public domain” treatment can vary by jurisdiction; keep attribution text intact.

### `sources/security/gnutls/devel/perlasm/aes-ssse3-x86_64.pl.license`
- **Purpose:** License notice for x86_64 SSSE3 AES core variant.
- **Important symbols/config:** Same vpaes public-domain declaration; auto-generated marker.
- **Dependencies:** Corresponding x86_64 vpaes perlasm source.
- **Integration role:** Legal metadata for 64-bit SSSE3 AES path.
- **Risks / study notes:** Ensure this stays aligned with `license-vpaes.txt` and any NOTICE aggregation.

### `sources/security/gnutls/devel/perlasm/aesni-gcm-x86_64.pl.license`
- **Purpose:** License for AES-NI + GCM x86_64 perlasm script.
- **Important symbols/config:** Andy Polyakov BSD-style grant with GPL alternative; warranty disclaimer.
- **Dependencies:** Linked to assembly-generation source for AES-GCM acceleration.
- **Integration role:** Governs distribution of high-performance x86_64 AES-GCM implementation source.
- **Risks / study notes:** Confirm chosen effective license in distro manifests to avoid ambiguity.

### `sources/security/gnutls/devel/perlasm/aesni-x86.pl.license`
- **Purpose:** License metadata for x86 AES-NI perlasm generator.
- **Important symbols/config:** No functional symbols; same dual-license wording and disclaimer.
- **Dependencies:** Associated `aesni-x86.pl`.
- **Integration role:** Compliance artifact for 32-bit AES-NI path.
- **Risks / study notes:** Preserve endorsement restriction clause text during repackaging.

### `sources/security/gnutls/devel/perlasm/aesni-x86_64.pl.license`
- **Purpose:** License metadata for x86_64 AES-NI perlasm generator.
- **Important symbols/config:** BSD-style + GPL alternative; auto-generated.
- **Dependencies:** Associated `aesni-x86_64.pl`.
- **Integration role:** Compliance for 64-bit AES-NI source generation path.
- **Risks / study notes:** Keep attribution and disclaimer carried into binary redistribution docs if required.

### `sources/security/gnutls/devel/perlasm/e_padlock-x86.pl.license`
- **Purpose:** License for x86 VIA PadLock-related perlasm source.
- **Important symbols/config:** Standard Polyakov dual-license header; no runtime config.
- **Dependencies:** Corresponding PadLock assembly script.
- **Integration role:** Legal coverage for legacy hardware crypto acceleration path.
- **Risks / study notes:** Legacy path may be rarely built/tested; licensing still must remain complete.

### `sources/security/gnutls/devel/perlasm/e_padlock-x86_64.pl.license`
- **Purpose:** License for x86_64 PadLock perlasm source.
- **Important symbols/config:** Same dual-license/disclaimer block.
- **Dependencies:** `e_padlock-x86_64.pl`.
- **Integration role:** Compliance metadata for 64-bit PadLock path.
- **Risks / study notes:** Verify whether this path is active in current builds; if removed, prune license references carefully.

### `sources/security/gnutls/devel/perlasm/ghash-aarch64.pl.license`
- **Purpose:** License for ARM64 GHASH perlasm source.
- **Important symbols/config:** Polyakov BSD-style or GPL alternative.
- **Dependencies:** `ghash-aarch64.pl`.
- **Integration role:** Covers GCM authentication primitive generation source on AArch64.
- **Risks / study notes:** GHASH is security-critical; although this file is legal-only, provenance tracking matters for audits.

### `sources/security/gnutls/devel/perlasm/ghash-x86.pl.license`
- **Purpose:** License for x86 GHASH perlasm source.
- **Important symbols/config:** Same dual-license legal block.
- **Dependencies:** `ghash-x86.pl`.
- **Integration role:** Legal header for 32-bit GHASH acceleration source.
- **Risks / study notes:** Keep consistent with top-level perlasm `license.txt` during syncs.

### `sources/security/gnutls/devel/perlasm/ghash-x86_64.pl.license`
- **Purpose:** License for x86_64 GHASH perlasm source.
- **Important symbols/config:** Polyakov terms + GPL fallback; auto-generated.
- **Dependencies:** `ghash-x86_64.pl`.
- **Integration role:** Compliance for 64-bit GHASH generator source.
- **Risks / study notes:** Mismatch between per-file and bundled license docs is a common packaging failure mode.

### `sources/security/gnutls/devel/perlasm/license-gnutls.txt`
- **Purpose:** GnuTLS project license notice specific to this imported/maintained area.
- **Important symbols/config:** LGPL-2.1-or-later statement; FSF/Nikos copyright.
- **Dependencies:** Applies to GnuTLS-side wrapper/integration work rather than all upstream perlasm code.
- **Integration role:** Clarifies that not all files here share one upstream license; this text anchors GnuTLS-authored pieces.
- **Risks / study notes:** Must separate LGPL-covered local files from externally licensed perlasm imports in SBOM/license scan.

### `sources/security/gnutls/devel/perlasm/license-vpaes.txt`
- **Purpose:** Centralized license text for vpaes-derived AES implementation.
- **Important symbols/config:** Public-domain declaration and source references.
- **Dependencies:** Related to `aes-ssse3-*` license files.
- **Integration role:** Shared legal reference for vpaes-origin files.
- **Risks / study notes:** Retain URLs/attribution for provenance even if links age.

### `sources/security/gnutls/devel/perlasm/license.txt`
- **Purpose:** Generic/shared Polyakov license text for many perlasm files in this subtree.
- **Important symbols/config:** BSD-like conditions + GPL alternative + warranty disclaimer.
- **Dependencies:** Mirrors many `*.pl.license` files.
- **Integration role:** Canonical license body likely reused by generation tooling.
- **Risks / study notes:** If this file changes, regenerate/check all per-file license stubs for consistency.

### `sources/security/gnutls/devel/perlasm/md5-x86_64.pl.license`
- **Purpose:** License for x86_64 MD5 perlasm source.
- **Important symbols/config:** Standard Polyakov dual-license block.
- **Dependencies:** `md5-x86_64.pl`.
- **Integration role:** Compliance metadata for legacy hash acceleration source.
- **Risks / study notes:** MD5 may be disabled for security policy, but source-license obligations remain.

### `sources/security/gnutls/devel/perlasm/ppc-xlate.pl.license`
- **Purpose:** License for PowerPC translation/helper perlasm script.
- **Important symbols/config:** Same dual-license legal template.
- **Dependencies:** `ppc-xlate.pl` tooling used in assembly generation pipeline.
- **Integration role:** Covers helper infrastructure, not just algorithm implementations.
- **Risks / study notes:** Build-tool scripts are easy to overlook in license audits; include them explicitly.

### `sources/security/gnutls/devel/perlasm/readme`
- **Purpose:** Functional documentation for the perlasm framework (how Perl emits assembler for multiple syntaxes).
- **Important symbols/config:** Core APIs include `asm_init`, `asm_finish`, `function_begin/end`, addressing helpers (`BP`, `DWP`), label/comment/data helpers, and `cbc(...)` generator interface; assembler types include `cpp/sol/a.out/elf/win32`.
- **Dependencies:** Requires Perl include path setup (`push @INC`) and backend modules (`x86asm.pl`, `x86ms.pl`, `x86unix.pl`); integrates with perlasm script arguments (`$ARGV[0]`).
- **Integration role:** Primary usage contract for writing/maintaining perlasm scripts that generate architecture-specific crypto assembly.
- **Risks / study notes:** Documentation appears legacy and x86-centric; verify API assumptions against current scripts and calling conventions before refactors.

### `sources/security/gnutls/devel/perlasm/sha1-armv8.pl.license`
- **Purpose:** License for ARMv8 SHA-1 perlasm source.
- **Important symbols/config:** Polyakov dual-license text; no executable content.
- **Dependencies:** `sha1-armv8.pl`.
- **Integration role:** Compliance for ARMv8 SHA-1 acceleration source generation.
- **Risks / study notes:** SHA-1 deprecation in policy does not remove redistribution obligations.

### `sources/security/gnutls/devel/perlasm/sha1-ssse3-x86.pl.license`
- **Purpose:** License for x86 SSSE3 SHA-1 perlasm source.
- **Important symbols/config:** Same dual-license block/disclaimer.
- **Dependencies:** `sha1-ssse3-x86.pl`.
- **Integration role:** Legal metadata for 32-bit SSSE3 SHA-1 path.
- **Risks / study notes:** Keep license present even if algorithm is gated off at runtime/build time.

### `sources/security/gnutls/devel/perlasm/sha1-ssse3-x86_64.pl.license`
- **Purpose:** License for x86_64 SSSE3 SHA-1 perlasm source.
- **Important symbols/config:** Polyakov dual-license terms.
- **Dependencies:** `sha1-ssse3-x86_64.pl`.
- **Integration role:** Compliance artifact for 64-bit SHA-1 accelerated source.
- **Risks / study notes:** Ensure SPDX mapping in tooling can represent “BSD-like OR GPL” where applicable.

### `sources/security/gnutls/devel/perlasm/sha256-armv8.pl.license`
- **Purpose:** License for ARMv8 SHA-256 perlasm source.
- **Important symbols/config:** Same legal template; auto-generated note.
- **Dependencies:** `sha256-armv8.pl`.
- **Integration role:** Governs distribution of ARMv8 SHA-256 acceleration source.
- **Risks / study notes:** Auto-generated files should be regenerated from source templates, not hand-edited.

### `sources/security/gnutls/devel/perlasm/sha256-ssse3-x86.pl.license`
- **Purpose:** License for x86 SSSE3 SHA-256 perlasm source.
- **Important symbols/config:** Dual-license + disclaimer block.
- **Dependencies:** `sha256-ssse3-x86.pl`.
- **Integration role:** Legal metadata for 32-bit SHA-256 acceleration source.
- **Risks / study notes:** Verify inclusion in source tarballs and binary-license bundles.

### `sources/security/gnutls/devel/perlasm/sha256-ssse3-x86_64.pl.license`
- **Purpose:** License for x86_64 SSSE3 SHA-256 perlasm source.
- **Important symbols/config:** Same Polyakov licensing text.
- **Dependencies:** `sha256-ssse3-x86_64.pl`.
- **Integration role:** Compliance for 64-bit SHA-256 accelerated implementation source.
- **Risks / study notes:** Keep in sync with master `license.txt` if upstream updates legal wording.

### `sources/security/gnutls/devel/perlasm/sha512-armv8.pl.license`
- **Purpose:** License for ARMv8 SHA-512 perlasm source.
- **Important symbols/config:** BSD-style terms or GPL alternative; no code symbols.
- **Dependencies:** `sha512-armv8.pl`.
- **Integration role:** Legal wrapper for ARMv8 SHA-512 source generation path.
- **Risks / study notes:** Important for compliance in ARM-focused distributions where this path is primary.

### `sources/security/gnutls/devel/perlasm/sha512-ssse3-x86.pl.license`
- **Purpose:** License for x86 SSSE3 SHA-512 perlasm source.
- **Important symbols/config:** Standard Polyakov dual-license/disclaimer.
- **Dependencies:** `sha512-ssse3-x86.pl`.
- **Integration role:** Compliance metadata for 32-bit SHA-512 acceleration source.
- **Risks / study notes:** Legacy 32-bit targets may be low-coverage; retain legal completeness regardless.

### `sources/security/gnutls/devel/perlasm/sha512-ssse3-x86_64.pl.license`
- **Purpose:** License for x86_64 SSSE3 SHA-512 perlasm source.
- **Important symbols/config:** Same legal terms; auto-generated marker.
- **Dependencies:** `sha512-ssse3-x86_64.pl`.
- **Integration role:** Legal metadata for 64-bit SHA-512 acceleration source.
- **Risks / study notes:** For audits, group with other Polyakov-licensed perlasm files under one normalized license expression plus exceptions.

