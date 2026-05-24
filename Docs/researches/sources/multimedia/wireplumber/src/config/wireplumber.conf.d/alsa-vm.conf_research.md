# Research: sources/multimedia/wireplumber/src/config/wireplumber.conf.d/alsa-vm.conf

Source group: `group-026372-c010fe7b4da7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/src/config/wireplumber.conf.d/alsa-vm.conf`

### Purpose
Provides WirePlumber ALSA node overrides specifically for virtual machines to reduce audio glitches/stuttering by increasing ALSA buffering parameters.

### Important symbols / configuration
- `monitor.alsa.rules = [ ... ]`: rule list applied to ALSA-monitored nodes.
- Rule 1 (“Generic PCI cards on any VM type”):
  - `matches`: `node.name` regex for `alsa_input.pci.*` and `alsa_output.pci.*` plus `cpu.vm.name = "~.*"` (any VM name).
  - `actions.update-props`:
    - `api.alsa.period-size = 1024`
    - `api.alsa.headroom = 2048`
- Rule 2 (“VMware & VirtualBox on Windows hosts”):
  - `matches`: same node patterns, but `cpu.vm.name = "~^(vmware)|(oracle)$"`.
  - `actions.update-props`:
    - `api.alsa.period-size = 1024`
    - `api.alsa.headroom = 8192` (larger safety buffer).

### Dependencies
- WirePlumber rule engine and ALSA monitor pipeline (`monitor.alsa.rules` semantics).
- Runtime metadata/properties:
  - `node.name`
  - `cpu.vm.name`
- PipeWire/ALSA properties honored by nodes:
  - `api.alsa.period-size`
  - `api.alsa.headroom`

### Integration role
This is a drop-in config fragment under `wireplumber.conf.d`, likely merged with other policy snippets at startup. It tunes only matching ALSA PCI input/output nodes in VM environments, leaving non-matching nodes untouched.

### Risks / caveats
- Increased `headroom` can reduce underruns but may increase latency.
- Regex for VM vendor match (`~^(vmware)|(oracle)$`) may be broader/narrower than intended depending on regex precedence; worth validating against expected `cpu.vm.name` values.
- Scope is limited to `node.name` patterns `alsa_* .pci.*`; non-PCI virtual audio devices may not be covered.

### Study notes
- Confirm rule ordering/merge behavior if multiple fragments also set `api.alsa.*`.
- Verify exact regex semantics in WirePlumber config language for `~` matches.
- Test latency vs stability tradeoff across VM types (generic vs VMware/VirtualBox-specific rule).

