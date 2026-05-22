# Research: sources/base-system/bluez/doc/bluetoothctl-endpoint.rst

- Purpose: Endpoint submenu reference for media endpoint registration, configuration, and LE Audio preset management.
- Important symbols/config: `list`, `show`, `register`, `unregister`, `config`, `presets`; extensive LC3/BAP examples (unicast/broadcast, QoS fields, custom preset prompts).
- Dependencies: `org.bluez.MediaEndpoint(5)` + `org.bluez.Media(5)` D-Bus interfaces; often coexists with audio server ownership (PipeWire).
- Integration role: Control surface for endpoint lifecycle and codec/preset negotiation in advanced LE Audio setups.
- Risks: Endpoint ownership conflicts with audio servers can block manual operations; incorrect codec/QoS inputs can produce nonfunctional streams.
- Study notes: The file emphasizes practical workflows; when debugging, first verify whether endpoints are daemon-registered or audio-server-registered.
