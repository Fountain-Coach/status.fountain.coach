# status.fountain.coach — authoritative public edition

> **FCIS architecture:** The [FCIS standalone Go stack specification](https://github.com/Fountain-Coach/.github/blob/main/FCIS-STACK.md) is the organization-owned reference for the Go service and its finite cutover DoD. This repository separately owns the public Status edition; documenting the target does not change observed service status or publish a new edition.

**Public URL:** https://status.fountain.coach/

This Git repository is the **sole authoritative source edition** for the
complete Fountain Coach company-status, business context and transparency
publication. Its content root is [site/](site/), not the repository root.

The initial baseline was fetched from the real public HTTPS domain on
14 October 2026. **All 25 publicly served files (12 HTML routes)** were
individually verified byte-for-byte against a fresh HTTPS GET using SHA-256.
It includes the published business-architecture data/schema, company and
transparency pages, machine discovery endpoints, original illustration and
assets. It is not a newly generated rewrite of the public status domain.

## Domain ownership

1. **This repository owns future Status text, company-status claims,
   publication routes, assets and legal/footer placement.** Reviewed changes
   go into `site/` and require an explicit canonical Git commit.
2. The old `midi2-gpu-fabric/estate/sites/status.fountain.coach/` checkout
   is a **downstream materialization**, not another authoring tree.
3. A change becomes *source-authored* on commit here. It becomes *published*
   only after independent authorization, an exact-host EstatePublisher
   operation and receipt, and independently verified public HTTPS read-back.
   Neither a Git push nor a local static preview deploys anything.
4. The persistent shared estate footer links to this host as **Company
   status & transparency**, grouped with Legal notices, Privacy,
   Accessibility, Copyright and EU compliance. Status is **not** a header
   rail destination. That new design rule is a **subsequent source edition**:
   the initial live-exact snapshot retains the old published header layout
   for historical byte parity.
5. This site supplies company status and transparency, **not a replacement**
   for a legally required Impressum, Privacy statement or accessibility
   declaration.

## Verify

For an institutional semantic edition, run `python3 scripts/verify_semantic_projection.py`
(with the JSON Schema validator installed). It verifies the connected graph, dated
claim identities, human projection, equivalent discovery endpoints, structured
metadata and internal links. The generator `scripts/render_semantic_projection.py`
uses the existing architecture JSON and source-owned shells; `--check` is read-only.

```sh
python3 scripts/verify_publication.py
python3 scripts/verify_publication.py --against-live
python3 scripts/reconcile_estate.py \
  --estate-site /absolute/estate/sites/status.fountain.coach
```

The first verifies every Git-owned byte against
[publication-files.sha256](publication-files.sha256), including exact file
inventory and expected routes. The second independently downloads the
entire public website for all-file HTTPS parity; run that **after** release
when the Git source has changed. `scripts/reconcile_estate.py` compares the
estate-derived files **read-only by default** and can materialize only that
site with an explicit `--apply`. It does not deploy.

The initial witness is preserved at
[docs/live-parity-audit.json](docs/live-parity-audit.json).
The original public parity tag is `status-public-snapshot-20261014`.
That audit does not imply a subsequent un-deployed source edition is live.

No GitHub workflows/CI, deployment credentials, private host data or
programmatic production mutation are stored here. Only the published
public site is in `site/`.

## Publication semantics

Status covers the business and published project state, not private runtime
state. Other Git-authoritative domains are siblings, not Status content
stores: `Fountain-Coach/governance.fountain.coach` owns Governance,
`Fountain-Coach/midi2` owns MIDI2 technical publication, and Fountain
Press may derive reader views without altering any owner.

## Current unpublished editorial revision

After the exact-public snapshot tag, the normalizer was admitted as the **owner repository source change**: all 12 pages now show Company Status & Transparency in their footer legal group, not in the header rail. The complete source checksum manifest has been updated. The historical HTTPS witness remains pinned to the original snapshot tag. The current source revision deliberately differs from the live domain until a separately authorized EstatePublisher release and independent HTTPS proof.

## References and correspondence (24 October 2026 — source candidate)

A supporting, off-reel static route is authored at [site/references/](site/references/index.html), linked quietly from Transparency. It documents public/discreet/private publication states, recipient return paths, privacy limits and the prohibition on placing private correspondence in public source or site files. No personal administrative records are included. See [the bounded decision](docs/reference-publication-boundary-2026-10-24.md). This Git change is not public deployment.
