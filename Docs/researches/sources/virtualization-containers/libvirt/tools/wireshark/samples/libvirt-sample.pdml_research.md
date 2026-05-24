# Research: sources/virtualization-containers/libvirt/tools/wireshark/samples/libvirt-sample.pdml

Source group: `group-032295-263afe011009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tools/wireshark/samples/libvirt-sample.pdml`

**Purpose**
- Sample PDML (Packet Details Markup Language) capture output for libvirt RPC traffic as decoded by Wireshark (`creator="wireshark/1.10.2"`).
- Demonstrates XML hierarchy and representative request/reply/error packet structures, explicitly noted as reduced vs real captures.

**Important symbols / configuration**
- Root metadata: `pdml version="0"`, stylesheet reference `pdml2html.xsl` for HTML rendering.
- Repeated protocol envelope fields under `proto name="libvirt"`: `libvirt.length`, `program`, `version`, `procedure`, `type`, `serial`, `status`.
- Program/procedure examples shown:
  - `REMOTE / AUTH_LIST (66)`
  - `REMOTE / CONNECT_OPEN (1)`
  - `REMOTE / DOMAIN_LOOKUP_BY_NAME (23)`
  - `REMOTE / NODE_GET_CPU_MAP (293)`
  - `REMOTE / DOMAIN_GET_BLKIO_PARAMETERS (206)`
  - Error example on `DOMAIN_GET_VCPUS (20)`.
- Type/status signaling:
  - `type: CALL (0)` vs `REPLY (1)`
  - `status: OK (0)` vs `ERROR (1)`.
- Example payload structs:
  - `remote_connect_open_args`, `remote_domain_lookup_by_name_args/ret`,
  - `remote_node_get_cpu_map_args/ret`,
  - `remote_domain_get_blkio_parameters_args/ret`,
  - `remote_error`.

**Dependencies**
- Depends on Wireshark libvirt dissector output format and field naming conventions.
- Optional presentation dependency on `pdml2html.xsl` (local `/usr/share/wireshark` or upstream Wireshark source tree).
- Implied dependency on libvirt remote protocol/XDR schema for semantic interpretation of procedure IDs and typed fields.

**Integration role**
- Serves as a reference/sample artifact for tooling, parser tests, docs, or dissector validation around libvirt-over-wire analysis.
- Useful for mapping RPC envelope (`procedure`, `serial`, `status`) to decoded argument/return structs in automation workflows.

**Risks / caveats**
- Marked as truncated sample; not representative of full packet variability or full field population.
- Very old capture/dissector version (`2013`, Wireshark `1.10.2`): field names or decoding behavior may differ in modern Wireshark/libvirt.
- Some values are environment-specific or placeholder-like (`(null)`, zeroed maps, negative ints in error payload), so hard-coding assumptions from this sample is risky.
- `nparams`/payload contents in examples may look inconsistent with caller expectations; treat as decode example, not protocol truth source.

**Study notes**
- Treat the top-level 7 envelope fields as the stable parsing backbone; branch by `procedure` + `type` for payload decoding.
- Use `serial` to correlate CALL/REPLY pairs in sequence analysis.
- Include explicit handling for `status=ERROR` and `remote_error` structure in any parser/tests.
- For protocol-accurate work, cross-check against current libvirt remote protocol definitions and modern dissector output rather than this sample alone.

