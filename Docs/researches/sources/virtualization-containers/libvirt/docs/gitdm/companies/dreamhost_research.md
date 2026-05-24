# Research: sources/virtualization-containers/libvirt/docs/gitdm/companies/dreamhost

Source group: `group-029544-49afe553899c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/docs/gitdm/companies/canonical`
- **Purpose:** Company-affiliation mapping for Canonical contributors in libvirt `gitdm` analysis.
- **Important symbols/configuration:**  
  - Primary domain: `canonical.com`  
  - Explicit exception list of `@ubuntu.com` addresses treated as Canonical employees (`jamie`, `serge.hallyn`, `smoser`, `soren`, `wgrant`).
- **Dependencies:** Relies on `gitdm`-style identity parsing (email/domain based); comments document policy exceptions.
- **Integration role:** Prevents over-attribution of all `@ubuntu.com` emails while still crediting known Canonical staff.
- **Risks:** Employee status is time-sensitive; manual whitelist can go stale or miss contributors.
- **Study notes:** This file shows a pattern: broad caution + explicit per-address overrides for ambiguous community domains.

### FILE: `sources/virtualization-containers/libvirt/docs/gitdm/companies/datto`
- **Purpose:** Domain mapping for Datto contributor attribution.
- **Important symbols/configuration:** `datto.com`, `dattobackup.com`.
- **Dependencies:** Parsed as domain aliases for one company.
- **Integration role:** Merges corporate and legacy/brand domain identities into one affiliation bucket.
- **Risks:** Missing additional Datto-owned domains could undercount contributions.
- **Study notes:** Minimal alias file; useful model for multi-domain company entries.

### FILE: `sources/virtualization-containers/libvirt/docs/gitdm/companies/dreamhost`
- **Purpose:** DreamHost affiliation mapping.
- **Important symbols/configuration:** `dreamhost.com`, `dreamhost.net`, `newdream.com`, `newdream.net`.
- **Dependencies:** Domain normalization by `gitdm`.
- **Integration role:** Captures both DreamHost and New Dream naming variants.
- **Risks:** If contributors use other hosted/personal addresses, attribution is incomplete.
- **Study notes:** Demonstrates historical/rebranded domain coverage in one file.

### FILE: `sources/virtualization-containers/libvirt/docs/gitdm/companies/ibm`
- **Purpose:** IBM attribution rules including personal-email exception.
- **Important symbols/configuration:**  
  - Domain: `ibm.com`  
  - Personal email explicitly tied to IBM: `danielhb413@gmail.com`.
- **Dependencies:** Requires exception handling beyond pure-domain match.
- **Integration role:** Ensures known IBM employee contributions are counted even without `@ibm.com`.
- **Risks:** Personal-email mappings are fragile and can be hard to verify over time.
- **Study notes:** Same pattern as Red Hat/SUSE exception files; comments are critical provenance.

### FILE: `sources/virtualization-containers/libvirt/docs/gitdm/companies/nec`
- **Purpose:** NEC domain-to-company mapping.
- **Important symbols/configuration:** `nec.co.jp`, `nec.com`.
- **Dependencies:** Simple domain matching.
- **Integration role:** Combines regional and global NEC domains in one attribution group.
- **Risks:** Could miss NEC subsidiaries or alternate mail domains.
- **Study notes:** Straightforward two-domain alias mapping.

### FILE: `sources/virtualization-containers/libvirt/docs/gitdm/companies/others`
- **Purpose:** Consolidated mapping of many smaller/less-frequent companies not split into dedicated files.
- **Important symbols/configuration:** `domain company-name` pairs (e.g., `amd.com AMD`, `oracle.com Oracle`, `zte.com.cn ZTE`), unlike single-token domain-only files.
- **Dependencies:** Parser must support two-column format (domain + display/company label).
- **Integration role:** Long-tail catch-all that avoids proliferating one-file-per-company for low-volume contributors.
- **Risks:**  
  - Inconsistent naming style/capitalization may affect report readability.  
  - File can become stale/noisy; easier to introduce duplicates or outdated brands.
- **Study notes:** This file uses a different schema than most peers; edits must preserve `domain <label>` formatting.

### FILE: `sources/virtualization-containers/libvirt/docs/gitdm/companies/redhat`
- **Purpose:** Red Hat mapping with personal-email exceptions.
- **Important symbols/configuration:**  
  - Domain: `redhat.com`  
  - Personal emails mapped to Red Hat: `lkundrak@v3.sk`, `jcfaracco@gmail.com`.
- **Dependencies:** Domain + manual identity exceptions.
- **Integration role:** Preserves attribution accuracy for known employees using non-corporate addresses.
- **Risks:** Exception list may age; employment/status changes are not auto-tracked.
- **Study notes:** Mirrors IBM/SUSE structure; good reference for documenting non-domain identity mappings.

### FILE: `sources/virtualization-containers/libvirt/docs/gitdm/companies/suse`
- **Purpose:** SUSE affiliation mapping with regional domain and personal-email exception.
- **Important symbols/configuration:**  
  - Domains: `suse.com`, `suse.de`  
  - Personal email exception: `olaf@aepfle.de`.
- **Dependencies:** Domain aliases plus explicit personal identity mapping.
- **Integration role:** Handles both corporate domains and known non-corporate contributor identity.
- **Risks:** Similar maintenance burden as other personal-email exception lists.
- **Study notes:** Regional TLD support (`.de`) is important in enterprise attribution datasets.

### FILE: `sources/virtualization-containers/libvirt/docs/gitdm/companies/virtuozzo`
- **Purpose:** Virtuozzo/OpenVZ affiliation mapping.
- **Important symbols/configuration:** `openvz.org`, `virtuozzo.com`.
- **Dependencies:** Domain alias resolution.
- **Integration role:** Groups related project/corporate domains under one company attribution context.
- **Risks:** Relationship between project and company domains may evolve over time.
- **Study notes:** Useful example where upstream project domain maps to vendor affiliation.

