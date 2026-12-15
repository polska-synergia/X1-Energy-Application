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
| Capacity per node | E_node | 267 | kWh | 20 × 267 kWh = 5,340 kWh = 5.34 MWh |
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

## What the parameters do not specify

The current model does not specify, among other things:

- the split of the 5.34 MWh capacity between the LTO and LFP layers,
- charge and discharge power (kW) of the nodes or the whole system,
- round-trip efficiency, depth of discharge, and cell degradation,
- how long the LTO layer can support critical loads,
- investment and operating costs.

These gaps are deliberate at the concept stage. Filling them requires design assumptions for a concrete location and validation in a pilot; open questions are collected in [`../assumptions.md`](../assumptions.md) (Polish).

## Parameter export

The planned export of parameters to JSON/CSV (issue #2 in this repository) should use the core parameter table in this document as its source of truth, so that the documentation and the exported data do not diverge.

## Canonical sources

- X1 Energy system architecture: <https://x1-energy-system-architecture.netlify.app/>
- LTO×LFP operating system specification (Polish): <https://x1-energy-system-operacyjny-lto-lfp.netlify.app/>
- Polska Synergia: <https://polska-synergia.pl>

If the external pages and this document differ, this document governs the numerical parameters.
