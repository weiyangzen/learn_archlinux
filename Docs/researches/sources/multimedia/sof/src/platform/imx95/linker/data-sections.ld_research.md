# Research: sources/multimedia/sof/src/platform/imx95/linker/data-sections.ld

Source group: `group-026003-d867223356c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/imx95/linker/data-sections.ld`

**Purpose**
- Defines a linker output section `.fw_metadata` for firmware metadata payloads.
- Ensures metadata input sections are retained and alignment-constrained during image link.

**Important symbols / configuration**
- `SECTION_PROLOGUE(.fw_metadata,,)` starts the section definition using SOF/linker macro conventions.
- `KEEP (*(*.fw_metadata))` prevents garbage collection of any input sections named `.fw_metadata`, even with `--gc-sections`.
- `. = ALIGN(16);` forces 16-byte alignment at section end (and effectively boundary discipline for subsequent layout).
- `GROUP_ROM_LINK_IN(RAMABLE_REGION, ROMABLE_REGION)` assigns placement through platform memory-region macros (first arg and fallback/paired region semantics are macro-defined elsewhere).

**Dependencies**
- Relies on macro definitions for `SECTION_PROLOGUE` and `GROUP_ROM_LINK_IN` from the broader SOF linker script framework.
- Relies on upstream objects actually emitting `.fw_metadata` input sections.

**Integration role**
- Part of platform linker composition for i.MX95; contributes metadata placement to final firmware image map.
- Acts as a contract point between build-time metadata producers and runtime/boot-time metadata consumers.

**Risks / caveats**
- If producers rename metadata sections or omit `.fw_metadata`, this block becomes inert.
- Misconfigured region macros could place metadata into inaccessible or unintended memory.
- Alignment fixed at 16 bytes may be insufficient/excessive depending on consumer ABI expectations (must match readers).

**Study notes**
- Verify macro expansions in shared linker include files to confirm exact memory placement behavior.
- Check map file output to confirm `.fw_metadata` address/size and retention.
- Cross-check runtime parser/loader code for expected alignment, bounds, and section naming.

