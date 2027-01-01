# JaviMap research

I want JaviMap to recognize genuine story progress while retaining manual checks for unsupported tasks.

## Investigation index

- [Research handoff](auto-discovery-research-handoff.md) summarizes the candidate inventory and validation plan.
- [Script investigation](auto-discovery-script-research.md) records the Victor searches, scenario metadata and trace limitations.
- [Evidence standards](../field-notes/evidence.md) define the promotion gate.

## Current state

My baseline contains 4,999 markers across 69 groups. I recorded 1,673 candidate mappings and 66 title-level book candidates. The research catalog has zero new live-verified mappings.

## Discovery Watch

I am developing Discovery Watch on the separate `research/discovery-watch` branch as a read-only verification tool for identifiers and event transitions. It currently covers keyed collectibles, cards, style magazines, weapon variants and weapon discovery names. I keep its source and tests outside the JaviMap PR commits.

## Victor

Ambrosia and Starlet Motel share the collectible key `0xd4fbc37a` in the existing mapping. I have observed an ambiguous collected state. I need an independent persistent signal before assigning completion to either physical copy.
