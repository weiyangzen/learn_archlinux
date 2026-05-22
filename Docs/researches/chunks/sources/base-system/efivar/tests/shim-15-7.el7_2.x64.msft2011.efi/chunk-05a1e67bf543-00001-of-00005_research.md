# Chunk Research: `shim-15-7.el7_2.x64.msft2011.efi` (chunk `00001/00005`)

## Scope
- Source file: `sources/base-system/efivar/tests/shim-15-7.el7_2.x64.msft2011.efi`
- Byte range analyzed: `0..262144` (`0x00000000..0x0003FFFF`)
- File total size (for boundary context): `1,252,576` bytes
- SHA-256 of analyzed chunk: `0e814de64eadb9a42a8bcffb3435142082cbd611f3d07ba4f15f3f902bf49783`
- Format detected from this chunk: `PE32+ executable (EFI application) x86-64`

## Visible Binary Structure In This Chunk

### PE/COFF headers (fully visible in this chunk)
- DOS magic: `MZ`
- PE header offset (`e_lfanew`): `0x80`
- PE signature: `PE\0\0`
- Machine: `0x8664` (x86_64)
- Number of sections: `9`
- TimeDateStamp: `0x00000000`
- SizeOfOptionalHeader: `240`
- COFF characteristics: `0x0206` (executable + stripped debug/line info flags)

### Optional header (PE32+)
- Magic: `0x20b` (PE32+)
- Entry point RVA: `0x1f000`
- Image base: `0x0`
- Subsystem: `10` (`EFI application`)
- DllCharacteristics: `0x0`
- SizeOfCode: `640000`
- SizeOfInitializedData: `471040`
- SizeOfImage: `1163264` (`0x11c000`)
- SizeOfHeaders: `1024`
- NumberOfRvaAndSizes: `16`

### Data directories declared in header
Only non-zero directories observed in this chunked header:
- Directory[4] Security: `VA/ptr=0x12fb98`, `size=0x2148`
- Directory[5] Base Reloc: `RVA=0xbc000`, `size=0x000a`

Note: For `IMAGE_DIRECTORY_ENTRY_SECURITY`, the address field is a file pointer, not an RVA. The security blob location is outside this chunk.

### Section table (fully visible; contents mostly outside this chunk)
- `section[0] /4`: `raw=0x400..0x19600`, `vaddr=0x5000`, `rawsz=0x19200`
- `section[1] .text`: `raw=0x19600..0xb5a00`, `vaddr=0x1f000`, `rawsz=0x9c400`
- `section[2] .reloc`: `raw=0xb5a00..0xb5c00`
- `section[3] /14`: `raw=0xb5c00..0xb5e00`
- `section[4] .data`: `raw=0xb5e00..0xe2000`
- `section[5] /26`: `raw=0xe2000..0xe6400`
- `section[6] .dynamic`: `raw=0xe6400..0xe6600`
- `section[7] .rela`: `raw=0xe6600..0x101800`
- `section[8] .dynsym`: `raw=0x101800..0x10f800`

## Chunk Coverage vs Sections
This chunk (`0x0..0x40000`) includes:
- `100%` of section `"/4"`
- `24.7%` of section `.text`
- `0%` of `.reloc`, `/14`, `.data`, `/26`, `.dynamic`, `.rela`, `.dynsym`

Implication: this chunk is header-heavy and early-code-heavy; most metadata/symbol/relocation/data material is deferred to later chunks.

## Visible APIs / Config / Data Markers

### APIs (indirect evidence only)
- No import table entries are visible in this chunk.
- Section naming strongly suggests GNU-EFI-style runtime/link metadata exists in later chunks: `.dynamic`, `.rela`, `.dynsym`.
- Because those sections are not present in this slice, concrete imported symbols/API names cannot be extracted from chunk `00001` alone.

### Config/data markers present
- DOS stub string: `"This program cannot be run in DOS mode."`
- Section-name strings visible in header area: `.text`, `.reloc`, `.data`, `.dynamic`, `.rela`, `.dynsym`, and long-name references (`/4`, `/14`, `/26`).
- No clearly readable SBAT/MOK/certificate subject strings are visible in this byte range.

## Control Flow Observations From Visible Code

### Entry point placement
- Entry point RVA `0x1f000` maps to raw file offset `0x19600`, which is inside this chunk.

### First instructions at entry (raw bytes decoded manually)
- Prologue-like setup appears immediately at entry:
  - `sub rsp, 0x8`
  - register save/restore around pointer setup
  - two `call` instructions to internal targets
  - epilogue `add rsp, 0x8; ret`
- Early `.text` content appears to perform dispatcher/initializer-style setup before transferring control to deeper routines.

### Limitations
- Full disassembly with local `objdump` fails on truncated file input (`unexpected EOF`), so only byte-level/manual control-flow inference is possible in this chunk.

## Dependencies Inferred
- Runtime format dependency: UEFI PE/COFF loader (x86_64 EFI application subsystem).
- Build/runtime metadata dependency (inferred by section layout): dynamic symbol/relocation handling artifacts (`.dynamic`, `.rela`, `.dynsym`) likely consumed by shim’s internal loader/runtime glue.
- Authenticode/security directory presence indicates external trust/signature verification context, but actual certificate blob lies outside this chunk.

## Risks / Security-Relevant Notes
- Signature/certificate content is not inspectable in this slice despite security directory pointer being visible; trust-chain conclusions cannot be made yet.
- Relocation and dynamic symbol records are absent from this range; incorrect assumptions about API surface or relocation safety would be premature.
- `TimeDateStamp=0` and stripped characteristics reduce provenance detail available from header-only analysis.

## Unresolved Cross-Chunk References
To resolve in later chunks (`00002`-`00005`):
- Security directory blob at file offset `0x12fb98` size `0x2148` (certificate/signature data).
- `.reloc` at `0xb5a00` (relocation entries).
- `/14` and `/26` long-name sections (true names require COFF string table/related metadata).
- `.data` for static config/constants and possible policy strings.
- `.dynamic`, `.rela`, `.dynsym` for callable symbol names, relocation graph, and dependency mapping.
- Remaining `.text` (~75.3%) for main control flow and code paths.

## Analyst Notes
- This report intentionally covers only byte range `0..262144` and avoids whole-file behavioral conclusions.
- No merged per-file report is produced, per worker contract.
