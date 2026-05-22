**Purpose**
Direct endpoint registration utility (`Media1.RegisterEndpoint`) supporting A2DP, HFP/HSP, and LC3 PAC endpoint modes.

**Important Symbols / Config**
- UUID constants include A2DP source/sink, HFP AG/HF, HSP AG, PAC sink/source.
- `Endpoint` class implements required callback methods and returns configurable codec selection.
- CLI selector changes properties/capabilities for modes like `sbcsink`, `mp3source`, `hfpag`, `hfphf`, `lc3sink`.

**Dependencies**
- `dbus`, `bluezutils`, GLib/GObject loop.

**Integration Role**
Quick endpoint stub for profile negotiation tests without full ObjectManager application wrapper.

**Risks**
- Capability blobs are static and may not be standards-complete.
- No validation of remote-proposed caps in `SelectConfiguration`.

**Study Notes**
Complements `example-endpoint`; this script is better for rapid mode switching in manual tests.
