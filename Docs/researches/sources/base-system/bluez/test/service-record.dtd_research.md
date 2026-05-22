**Purpose**
Defines DTD grammar for XML Bluetooth SDP service records used by test record files in this directory.

**Important Symbols / Config**
- Root element: `record` containing zero or more `attribute` entries.
- `attribute` payload supports nested `sequence`/`alternate` and typed scalars (`uuid`, `text`, `uint*`, `int*`, `boolean`, `url`, `nil`).
- `id` required on each attribute; many scalar elements allow optional `name` annotations.

**Dependencies**
- Consumed conceptually by XML record files (`service-*.xml`).

**Integration Role**
Schema reference ensuring test SDP XML files use valid element/type structure before conversion/registration.

**Risks**
- DTD validates structure, not semantic correctness of assigned Bluetooth attribute IDs/values.

**Study Notes**
Handy checklist when crafting new SDP test records; confirms allowed primitive type tags.
