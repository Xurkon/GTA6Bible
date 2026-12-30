# Research tooling

I use local tools to inspect game data without modifying the installation.

## OpenRAGE

I use the OpenRAGE project for typed RPF9 listings and script inspection. I record the tool version and check each command's exit status. An inspection override can expose fields without establishing a lossless round trip.

## Native tracing

I compare short filtered captures against an idle control. I match native IDs when naming differs between tools. A zero-call trace is inconclusive without a positive control and a confirmed capture window.

## Search limits

I treat literal hash searches as incomplete because scripts can compute values or resolve them indirectly. I follow typed references and require independent evidence of persistence.

## Related research

- [Read-only methods](../field-notes/methods.md)
- [JaviMap script investigation](../javimap/auto-discovery-script-research.md)
- [ViceHook API reference](../vicehook-api/index.md)
