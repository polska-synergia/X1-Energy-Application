# X1 Energy — reference model parameters

This document collects the numerical parameters of the X1 Energy reference model in one place. It is the source of truth for the numbers used in the rest of this repository's documentation, including [`overview.md`](overview.md).

> **Status:** the parameters describe a concept and reference model, not a deployed installation. They are not measurement results and require validation in a pilot.
>
> This is the English version of [`../parameters.md`](../parameters.md). In case of discrepancies, the Polish documentation in this repository is the source of truth.

## Core parameters

| Parameter | Symbol | Value | Unit | Notes |
|---|---|---:|---|---|
| PV capacity | P_PV | 1.37 | MWp | Peak capacity of the local PV installation |
| BESS capacity | E_BESS | 5.34 | MWh | Total capacity of the reference model |
| Number of BESS nodes | N | 20 | pcs | Distributed architecture |
| Capacity per node | E_node | 267 | kWh | Dual-Core LTO×LFP node: 261 kWh LFP + 6 kWh LTO |
| Node power (platform) | P_node | 135 | kW | LFP core power; the LTO buffer has a separate 6 kW rating |
| LFP core | — | 135 kW / 261 kWh | — | Main capacity block of the node |
| LTO buffer | — | 6 kW / 6 kWh | — | Smol Power Iron, 48 V DC, 0 ms transition, 30,000 cycles |
| Storage chemistry | — | LTO×LFP | — | LTO layer (UPS) + LFP layer (capacity) |
| Self-consumption | — | 71 | % | Model assumption, see below |

## Derived parameters

Values that follow directly from the core parameters:

| Derived parameter | Value | How it is calculated |
|---|---:|---|
| Storage capacity to PV capacity ratio | approx. 3.9 MWh/MWp | 5.34 MWh ÷ 1.37 MWp |
| Time to charge the storage at full PV power | approx. 3.9 h | Assuming constant peak PV power and ignoring losses and concurrent consumption |
| Share of a single node in total capacity | 5% | 1 ÷ 20 nodes |

Derived parameters convey the scale of the model. They do not account for charge/discharge efficiency, cell degradation, or real generation and consumption profiles.

## Self-consumption of 71%

Self-consumption is the share of locally generated energy (from PV) that is used on site by the community instead of being exported to the grid.

- The 71% value is an assumption of the reference model, not a measurement from an operating installation.
- In project materials, this level is referenced to Art. 38a of the Polish Renewable Energy Act. That reference requires legal and technical confirmation for a specific deployment, including how the energy community is settled.
- Actual self-consumption depends on PV generation and demand profiles, storage capacity, and the control strategy. Validation requires pilot data or simulation on hourly profiles.

## Sensitivity to the number of nodes

Capacity grows linearly with the number of 267 kWh nodes:

| Number of nodes | BESS capacity | Ratio to 1.37 MWp PV |
|---:|---:|---:|
| 10 | 2.67 MWh | approx. 1.9 MWh/MWp |
| 20 (reference model) | 5.34 MWh | approx. 3.9 MWh/MWp |
| 30 | 8.01 MWh | approx. 5.8 MWh/MWp |

The table shows capacity scaling only. It does not imply that self-consumption grows proportionally — its dependence on capacity is non-linear and requires simulation on hourly profiles.

## Capacity split and the EMS profile

One node is a Dual-Core platform: an LFP core of 135 kW / 261 kWh and an LTO buffer of 6 kW / 6 kWh, 267 kWh in total. For 20 nodes this gives 5,220 kWh of LFP and 120 kWh of LTO. Core and buffer power are not summed into a single dispatchable rating: 135 kW is the platform power, while the 6 kW LTO buffer serves critical loads as a UPS.

How the usable LFP capacity is split (SoC slicing) depends on the higher-level EMS functions and the site profile:

- **Industrial C&I site** — the priority is protecting all critical equipment; split: emergency layer 20% (52.2 kWh per node), grid services 50% (130.5 kWh), arbitrage and self-consumption 30% (78.3 kWh).
- **Energy community REC/CEC** — the EMS first secures self-consumption above the statutory 70% threshold, plus residual flexible capacity for ancillary services and additional revenue for community members. The percentage split follows EMS priorities and site profiles, not a fixed ratio.

## What the parameters do not specify

The current model does not specify, among other things:

- round-trip efficiency, depth of discharge, and cell degradation,
- investment and operating costs.

These gaps are deliberate at the concept stage. Filling them requires design assumptions for a concrete location and validation in a pilot; open questions are collected in [`../assumptions.md`](../assumptions.md) (Polish).

## Parameter export

The planned export of parameters to JSON/CSV (issue #2 in this repository) should use the core parameter table in this document as its source of truth, so that the documentation and the exported data do not diverge.

## Canonical sources

- X1 Energy system architecture: <https://x1-energy-system-architecture.netlify.app/>
- LTO×LFP operating system specification (Polish): <https://x1-energy-system-operacyjny-lto-lfp.netlify.app/>
- Polska Synergia: <https://polska-synergia.pl>

If the external pages and this document differ, this document governs the numerical parameters.
