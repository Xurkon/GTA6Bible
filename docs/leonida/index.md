# Leonida Collectibles

I reviewed Leonida Collectibles as a reference for read-only progress providers. Its working behavior helps identify candidate APIs. I still verify each JaviMap mapping independently.

## Provider review

| Provider | My interpretation |
| --- | --- |
| Keyed collectible count | Useful for a confirmed item key. Shared keys need separate identity review. |
| Qualified stats | I require all relevant qualifiers and the correct threshold. |
| Burnt IPL | I preserve the 64-bit hash and test whether streaming affects the result. |
| Discovery name | I distinguish discovering a model or species from completing a location. |
| Category count | I use totals for context. They cannot identify individual completed markers. |

## Limits

I found proximity-based inference in the reviewed source. I treat it as provisional and keep manual progress separate. I also check save switches and failed reads before trusting a cached result.

## Provenance

I review the applicable license and source terms before adapting code or data. I keep original source material and private evidence outside this site.
