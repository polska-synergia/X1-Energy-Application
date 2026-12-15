# X1 Energy — project overview

X1 Energy is a hybrid LTO×LFP energy storage system concept developed by Polska Synergia Sp. z o.o. for Polish energy communities (REC/CEC), residential complexes, and VPP and Smart Grid applications.

> **Status:** this is a reference model and architecture, not a deployed installation. The parameters in this documentation describe the reference model and require validation in a pilot.
>
> This is the English version of [`../overview.md`](../overview.md). In case of discrepancies, the Polish documentation in this repository is the source of truth.

## The problem

Energy communities and residential complexes need to do several things at once:

- increase the use of locally generated energy, including from PV installations,
- balance variable generation and demand over time,
- protect critical loads against power interruptions,
- prepare their infrastructure for grid cooperation, including VPP and Smart Grid services.

A single storage technology does not always serve all of these needs well. X1 Energy therefore combines two layers with different roles.

## The solution in brief

- **LFP core** — 135 kW / 261 kWh per node; provides the main energy storage capacity.
- **LTO buffer** — Smol Power Iron 6 kW / 6 kWh per node, 0 ms transition; forms the UPS buffer for critical loads.

One node is the integrated **X1 Energy Dual-Core LTO×LFP & Cloud VPP** platform rated 135 kW / 267 kWh. How the usable LFP capacity is split depends on the EMS profile: industrial C&I sites prioritise protecting critical equipment, while energy communities (REC/CEC) first secure self-consumption above the statutory 70% threshold plus residual flexible capacity for ancillary services.
- **Distributed architecture** — the reference model assumes 20 BESS nodes.
- **PV cooperation** — the storage is designed for high self-consumption of energy from a local PV installation.
- **Grid readiness** — the concept accounts for VPP and Smart Grid applications.

The division of roles between the LTO and LFP layers is described in [`../architecture.md`](../architecture.md) (Polish), and the numbers are justified in [`parameters.md`](parameters.md).

## Reference model parameters

| Parameter | Model value |
|---|---:|
| PV capacity | 1.37 MWp |
| BESS capacity | 5.34 MWh |
| Number of BESS nodes | 20 |
| Capacity per node | 267 kWh |
| Storage chemistry | LTO×LFP |
| Self-consumption | 71% |

These values are design parameters of the model, not measurements from an operating installation. In particular, the 71% self-consumption level should be treated as a model assumption; its reference to Art. 38a of the Polish Renewable Energy Act requires confirmation for a specific deployment.

## Who X1 Energy is for

- **Energy communities (REC/CEC)** — local energy balancing and higher self-consumption.
- **Residential complexes** — storing PV energy and protecting critical loads.
- **VPP / Smart Grid operators and integrators** — distributed storage nodes as a source of system flexibility.

## Status and the path to a pilot

The current stage is a public demonstration of the reference architecture and technical model. The next steps before deployment are:

1. validation of the model's parameters and assumptions,
2. specifying technical and formal requirements for a concrete location,
3. a pilot at limited scale,
4. evaluation of pilot results before any decision on wider deployment.

## Canonical sources

- X1 Energy system architecture: <https://x1-energy-system-architecture.netlify.app/>
- LTO×LFP operating system specification (Polish): <https://x1-energy-system-operacyjny-lto-lfp.netlify.app/>
- Smol Power Iron: <https://polska-synergia.pl/oferta/smol-power-iron>
- Polska Synergia: <https://polska-synergia.pl>

This repository contains an interactive demo and the model documentation. If numerical parameters differ between sources, the documentation in this repository is the source of truth, and the external pages serve as presentation.

## Further reading

- [`parameters.md`](parameters.md) — reference parameters and their justification (English)
- [`../architecture.md`](../architecture.md) — LTO and LFP layers, BESS nodes and energy flows (Polish)
- [`../use-cases.md`](../use-cases.md) — use cases (Polish)
- [`../assumptions.md`](../assumptions.md) — assumptions, limitations and pre-pilot questions (Polish)
- [`../glossary.md`](../glossary.md) — glossary of terms (Polish)
