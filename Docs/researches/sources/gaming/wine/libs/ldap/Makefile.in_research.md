# Research: sources/gaming/wine/libs/ldap/Makefile.in

Source group: `group-020159-22f360092b40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

**FILE: `sources/gaming/wine/libs/ldap/COPYRIGHT`**

- **Purpose:** Declares copyright ownership and redistribution terms for the bundled LDAP code.
- **Important symbols/configuration:** No code symbols; key legal anchors are:
  - OpenLDAP Foundation ownership (1998–2024)
  - Mixed “portions copyright” notices from multiple entities
  - Legacy University of Michigan LDAP derivation notice
  - Requirement that redistribution is authorized by OpenLDAP Public License (plus some per-portion notices)
- **Dependencies:** Legally depends on the accompanying `LICENSE` file and preservation of notices in downstream redistribution.
- **Integration role:** Compliance metadata for Wine’s vendored LDAP library; informs how source/binary packages may be shipped.
- **Risks:**
  - Multi-owner notices imply license-obligation complexity.
  - Missing or altered notice preservation in packaging could create compliance issues.
- **Study notes:** Track this as a “composite-license” component; verify packaging scripts copy both COPYRIGHT and LICENSE verbatim.

---

**FILE: `sources/gaming/wine/libs/ldap/LICENSE`**

- **Purpose:** Provides the OpenLDAP Public License v2.8 (17 Aug 2003) terms governing redistribution/use.
- **Important symbols/configuration:** No code symbols; operative conditions are:
  - Keep copyright/notice text in source
  - Reproduce notices/disclaimer in binaries/docs
  - Include verbatim license copy
  - No endorsement use of author/copyright-holder names without permission
  - Warranty/liability disclaimer (“AS IS”)
- **Dependencies:** Referenced by `COPYRIGHT`; applies to associated software/documentation in this subtree.
- **Integration role:** Primary legal contract for this LDAP component inside Wine’s source distribution.
- **Risks:**
  - Binary redistribution without reproduced notices is non-compliant.
  - Documentation pipelines must include full disclaimer text.
- **Study notes:** Confirm release artifacts include this exact license text and that attribution/disclaimer propagation is automated.

---

**FILE: `sources/gaming/wine/libs/ldap/Makefile.in`**

- **Purpose:** Build manifest for the static LDAP archive in this subtree.
- **Important symbols/configuration:**
  - `STATICLIB = libldap.a`
  - `EXTRAINCL = -I$(srcdir)/include`
  - `EXTRADEFS = -D_TIMEVAL_DEFINED`
  - `SOURCES = ...` enumerates compilation units from `liblber/*` and `libldap/*`
- **Dependencies:**
  - Internal source split:
    - `liblber/*` (BER encoding/decoding, I/O, memory, socket buffer utilities)
    - `libldap/*` (LDAP protocol operations: bind/search/modify/options/sasl/tls/url/etc.)
  - Requires headers under `$(srcdir)/include`.
- **Integration role:** Defines which upstream OpenLDAP-derived sources are compiled into Wine’s internal `libldap.a`.
- **Risks:**
  - Source list drift can silently omit needed protocol features.
  - Global define `_TIMEVAL_DEFINED` may mask/avoid platform type conflicts; could hide portability issues.
  - Static-link composition means ABI/feature changes require explicit source list maintenance.
- **Study notes:** Next pass should map each listed source to exposed symbols/APIs and verify whether SASL/TLS files are stubs, platform shims, or full implementations in this Wine fork.

