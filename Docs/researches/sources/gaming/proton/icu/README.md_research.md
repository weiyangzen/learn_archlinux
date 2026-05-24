# Research: sources/gaming/proton/icu/README.md

Source group: `group-017943-35a1516c386f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/icu/LICENSE`

**Purpose**
- Canonical licensing bundle for the vendored ICU payload used in Proton.
- Defines primary license (`Unicode-3.0`) plus legacy ICU terms and notices for embedded third-party components/data.

**Important symbols/configuration**
- `SPDX-License-Identifier: Unicode-3.0` is the key machine-readable tag.
- Includes additional notice blocks for:
  - Legacy ICU license (ICU 1.8.1–57.1).
  - Dictionary datasets (`cjdict.txt`, `laodict.txt`, `burmesedict.txt`).
  - Time Zone Database public-domain statement.
  - `double-conversion` (BSD-style).
  - `nlohmann/json` (MIT, ICU4C-only path).
  - Autotools/build helper files with GPL + autoconf exception (`aclocal.m4`, `config.guess`), and `install-sh` MIT-style grant.

**Dependencies**
- Legal dependency graph includes Unicode/ICU upstream plus multiple embedded upstream projects and lexical corpora.
- Some notices apply only to ICU4C build tooling, not necessarily runtime DLLs.

**Integration role**
- Enables compliant redistribution of repackaged ICU binaries in Proton.
- Serves as the required attribution source when distributing reduced ICU subsets.

**Risks**
- Compliance drift risk if repackaged files change but notice set is not updated.
- Mixed-license notice complexity (Unicode/BSD/MIT/GPL-exception/public-domain) can cause packaging mistakes if scope (runtime vs build-only) is misunderstood.
- Attribution propagation requirement is explicit; omission in downstream docs would be a licensing defect.

**Study notes**
- Treat this file as authoritative for third-party attribution in this subtree.
- If updating ICU version or repack contents, re-validate notice applicability per included artifacts.

---

## `sources/gaming/proton/icu/README.md`

**Purpose**
- Provenance and packaging note for Proton’s ICU binaries.
- Documents upstream source/release and the exact redistributed DLL checksum set.

**Important symbols/configuration**
- Upstream pointers:
  - Project: `unicode-org/icu`
  - Source tag/tree: `release-68-2`
  - Release page: `release-68-2`
- Binary artifacts referenced: `icu4c-68_2-Win64-MSVC2019.zip`, `icu4c-68_2-Win32-MSVC2019.zip`.
- Runtime DLL set for x86/x86_64:
  - `icudt68.dll`, `icuin68.dll`, `icuuc68.dll`
  - SHA256 hashes provided for integrity verification.
- Build constraint statement: DLLs export C++ symbols, so build requires MSVC or Windows clang; not built as part of Proton pipeline.

**Dependencies**
- Depends on prebuilt ICU Windows binaries from Unicode Consortium.
- Toolchain dependency implication: Windows C++ ABI-compatible compiler required for local rebuild.

**Integration role**
- Explains why ICU is vendored as prebuilt DLLs and only subset is repackaged “to save space.”
- Provides checksum anchors for reproducibility/security checks in packaging workflows.

**Risks**
- Version-string ambiguity risk: paths use `icu-6.8.2-*` while upstream refs are `68_2`/`68-2`; could confuse audits unless intentional naming convention is known.
- Supply-chain risk if checksums are not enforced during fetch/repackage.
- ABI/toolchain coupling risk on Windows due to C++ symbol exports.

**Study notes**
- For updates, verify: upstream tag, selected DLL list, and checksum refresh happen together.
- Add/confirm automated checksum verification in packaging scripts if not already present.

