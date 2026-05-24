# Research: sources/gaming/wine/dlls/cryptxml/cryptxml.spec

Source group: `group-018589-ce742bf8085e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/cryptxml/Makefile.in`

**Purpose**
- Declares Wine module build metadata for `cryptxml.dll` and its import library `cryptxml`.
- Defines a single compilation unit: `cryptxml.c`.

**Important symbols/config**
- `MODULE = cryptxml.dll`
- `IMPORTLIB = cryptxml`
- `SOURCES = cryptxml.c`

**Dependencies**
- Relies on Wine’s DLL build system conventions (`Makefile.in` fields consumed by Wine build tooling).

**Integration role**
- Hooks this DLL into Wine’s build graph so exported `cryptxml` APIs are linkable by Windows apps expecting `cryptxml.dll`.

**Risks**
- Single-source module means all functionality concentration and no separation between parsing/verification/resource-lifecycle logic.

**Study notes**
- Good first anchor for understanding scope: only one C file currently implements the entire DLL surface.

---

## `sources/gaming/wine/dlls/cryptxml/cryptxml.c`

**Purpose**
- Provides a minimal/partial `cryptxml` runtime for Wine, centered on decode-open, handle/context accessors, status queries, close, and a stubbed “success” verify path.

**Important symbols/configuration**
- Handle type tagging:
  - `DOC_MAGIC` (`0x584d4c44`) for document objects.
  - `SIG_MAGIC` (`0x5349474e`) for signature objects.
- Core internal structs:
  - `struct object` with `magic` and `CRYPT_XML_STATUS`.
  - `struct xmldoc` wrapping `CRYPT_XML_DOC_CTXT`.
  - `struct signature` wrapping `CRYPT_XML_SIGNATURE`, `CRYPT_XML_KEY_INFO`, and back-pointer to owning doc.
- Allocation helpers:
  - `alloc_doc()` sets doc context and one-signature pointer storage.
  - `alloc_sig()` copies input blob into `SignatureValue`.
- Implemented APIs:
  - `CryptXmlOpenToDecode`: currently logs `FIXME`, builds synthetic doc+single signature from raw blob.
  - `CryptXmlClose`: frees doc and associated signature; signature-handle close returns `S_FALSE`.
  - `CryptXmlGetDocContext`, `CryptXmlGetSignature`, `CryptXmlGetStatus`: direct accessors with basic handle validation.
  - `CryptXmlVerifySignature`: logs `FIXME`; marks status as valid without cryptographic verification.

**Dependencies**
- Windows/Wine headers: `windef.h`, `winbase.h`, `cryptxml.h`, `wine/debug.h`.
- C runtime: `calloc`, `free`, `memcpy`.
- Wine debug macros: `WINE_DEFAULT_DEBUG_CHANNEL`, `TRACE`, `FIXME`.

**Integration role**
- Acts as a compatibility shim so callers can open XML signature-like data, inspect context/signature/status, and receive “valid” status from verify.
- Supports app code paths that require API presence/handle lifecycle, even though cryptographic semantics are mostly unimplemented.

**Risks**
- Security/semantic gap: `CryptXmlVerifySignature` does not verify signatures; it always sets valid status for correct handle type.
- `CryptXmlOpenToDecode` ignores most inputs (`config`, `flags`, properties) beyond null checks and blob copy.
- `CryptXmlClose` assumes one signature in doc (`rgpSignature[0]`), matching current construction but fragile if multi-signature support is added.
- Handle misuse behavior is partly nonstandard (`S_FALSE` on closing signature object) and may diverge from Windows behavior.
- Status objects initialized as “not resolved” then flipped to valid in verify without intermediate processing.

**Study notes**
- This file is an early scaffold/stub implementation, not full XML DSIG logic.
- Focus future study on expected Windows `cryptxml` behavior for: transform chains, canonicalization, key import/use, signature/reference digest validation, and multi-signature docs.
- When auditing callers, treat `S_OK` from `CryptXmlVerifySignature` here as compatibility-only, not trust evidence.

---

## `sources/gaming/wine/dlls/cryptxml/cryptxml.spec`

**Purpose**
- Defines DLL export table and calling conventions for `cryptxml.dll`.

**Important symbols/config**
- Implemented exports (`stdcall`):
  - `CryptXmlClose`
  - `CryptXmlGetDocContext`
  - `CryptXmlGetSignature`
  - `CryptXmlGetStatus`
  - `CryptXmlOpenToDecode`
  - `CryptXmlVerifySignature`
- Remaining API surface marked `stub` (e.g., encode/sign/reference/algorithm APIs).

**Dependencies**
- Consumed by Wine’s loader/build tooling to generate export thunks and symbol visibility.

**Integration role**
- Presents partial ABI-compatible surface so binaries can resolve `cryptxml` entry points.
- Makes explicit which APIs are callable vs currently stubbed.

**Risks**
- Large stubbed surface means many real-world XML signature workflows will still fail or degrade.
- ABI exists before full semantics, increasing chance of app behavior mismatches versus native Windows.

**Study notes**
- Use this file as the authoritative “implemented vs missing” map when triaging app compatibility issues.

