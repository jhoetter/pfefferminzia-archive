# Falk dataset integration

## Decision

This application treats the teaching dataset by Falk Uebernickel (formerly
[`falkue/Pfefferminzia`](https://github.com/falkue/Pfefferminzia)) as the
canonical teaching-domain source. Since December 2026 it lives in this
repository as the folder `dataset/`, merged with its full Git history (it was a
Git submodule before). `FALK_UPSTREAM_COMMIT` names the upstream commit the
snapshot derives from (`f147e9f4090ecf34325bf1609da1a893986e085c`). We adapt
this application's data and identifiers to the dataset, not the reverse.

The deterministic tariff-sheet renderer was contributed upstream in
[`falkue/Pfefferminzia#1`](https://github.com/falkue/Pfefferminzia/pull/1) and
is now part of the canonical dataset. Any further upstream contribution still
requires explicit prior agreement with the repository owner and the workshop
project owner.

## What is imported

The importer verifies `data/manifest_S.json` and each manifest-listed CSV hash,
then rebuilds local read models:

| Upstream layer | Local prefix | Operational use |
| --- | --- | --- |
| `data/curated/S/csv` | `core_*` | Customer, organisation, product, policy, claim, interaction, and document views |
| `data/migration/S/csv` | `migration_*` | Source-system IDs, mappings, and migration provenance |
| `data/reference` | `reference_*` | Tariff generations and other controlled reference values |
| `data/truth/S` | not imported | Instructor-only solutions remain outside the service |
| raw HAPO/VERA/MINT exports | not imported | Preserved upstream; not needed by the current operational UI |

The current scale-S snapshot produces 68 imported tables and 29,575 rows. The
import records the upstream commit, dataset/schema versions, manifest hash,
per-table hashes, row counts, generation time, import time, and attribution.

## Upstream coverage and local adapters

### Rendered tariff documents

Finding: the tariff reference CSVs define canonical document IDs for 14 tariff
generations in CH and DE. The upstream render stage now creates 28 deterministic,
condensed Markdown/PDF tariff sheets from those values.

Local adapter: `data/tariffs/catalog.json` provides application-facing metadata.
The database index points directly to
`dataset/data/documents/S/tarife`; no local PDF renderer or
duplicate document copy remains. The application embeds the upstream PDF next
to its Markdown source. The documents are synthetic teaching material, not
complete or binding terms.

### Claims and interactions

Finding: upstream now supplies 16 persona claims, 58 claim positions, 62
interactions, and 37 document records plus their Markdown/EML files. The
participant-safe curated tables are imported as `core_schaden`,
`core_schaden_position`, `core_interaktion`, and `core_dokument`; the truth
layer remains excluded.

Local adapter: `workshop_*` tables retain only mutable exercise workflow for
four selected upstream claims: recommendations, tasks, audit events, and a
point-in-time operational snapshot. Seeding verifies the exact upstream claim,
contract, and partner linkage. It never writes back to the imported facts.

Possible later work: expose the complete upstream interaction and document
history in Customer 360 and the claim workspace. This is an application adapter,
not a missing upstream dataset contribution.

### Persona narrative versus generated tables

Finding: some amounts, dates, and terms in narrative persona documents do not
exactly match the current generated scale-S policy rows. The importer preserves
the generated tables as canonical operational records and reports this as a
warning; it never edits upstream values to hide the discrepancy.

Local rule: operational contract values come from `core_vertrag` and related
tables. Persona narrative is used only to frame exercises. A claim source note
states that it is a workshop extension. Where a demonstration depends on a
specific contract fact, the UI and MCP tools show the generated policy value
and the matching generation-specific document.

Possible later upstream contribution, only after agreement: generator contract
tests that reconcile the ten fixed personas with their generated policies and
declared storyline invariants.

## Update procedure

Falk and Johannes now work in the same repository, so there is no upstream
pointer to update. A change to `dataset/` is a normal commit:

1. Change the generator, reference data or course material inside `dataset/`.
2. If the dataset changed, regenerate it as described in `dataset/README.md`.
3. Run `uv run pfefferminzia data-import --force`; all manifest and CSV hashes
   must verify.
4. Run `uv run pytest`. There is no separate frontend build step.
5. Compare row counts, persona invariants, contract/document resolution, and
   participant truth-layer exclusion.
6. Review local `workshop_*` adapters for changed dataset facts before merging.
