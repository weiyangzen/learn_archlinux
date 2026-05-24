# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/pkg/v3/LICENSE

Source group: `group-034100-5e3547199dcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/pkg/v3/LICENSE`

**Purpose**
- Provides the full Apache License 2.0 terms governing this vendored `etcd/pkg/v3` code inside Moby.
- Defines redistribution, modification, patent grant, attribution, and liability boundaries for downstream users/distributors.

**Important Symbols / Configuration**
- No code symbols or runtime configuration.
- Key legal “controls” are the Apache 2.0 sections:
  - `§2` copyright license grant
  - `§3` patent license grant + patent-claim termination trigger
  - `§4` redistribution conditions (`LICENSE` copy, change notices, notice retention, `NOTICE` handling)
  - `§7-§8` warranty disclaimer and liability limitation

**Dependencies**
- Legal dependency on including license text with redistribution.
- Conditional dependency on `NOTICE` file behavior if upstream distribution includes one (explicitly referenced in `§4(d)`).

**Integration Role**
- Compliance artifact in the vendor tree; supports lawful inclusion of third-party `etcd` code in container/runtime-related source distributions.
- Important for packaging, source release, and binary redistribution workflows.

**Risks**
- Compliance risk if redistribution omits required license/attribution notices.
- Legal risk if modified vendored files are distributed without prominent change notices.
- Patent risk if entity initiates patent litigation over covered contributions (`§3` termination clause).

**Study Notes**
- Treat as a policy boundary, not implementation logic.
- When auditing repository licensing, pair this with any adjacent `NOTICE` files and top-level distribution metadata.
- For derivative distributions, verify build/release pipelines preserve required license and notice artifacts.

