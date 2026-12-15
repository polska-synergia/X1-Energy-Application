# X1 Energy — modułowa konfiguracja węzłów

Konfiguracja magazynu X1 Energy jest opisywana jako liczba kompletnych węzłów Dual-Core wraz z profilem EMS. Formatem kanonicznym jest JSON w katalogu `data/configurations/`.

> **Status:** konfiguracje opisują model referencyjny wymagający walidacji w pilotażu, a nie wdrożoną instalację. Źródłem prawdy dla parametrów pozostaje [`parameters.md`](parameters.md), a architekturę węzła opisuje źródło kanoniczne: <https://x1-energy-system-architecture.netlify.app/>

## Węzeł Dual-Core

Jeden węzeł to platforma **X1 Energy Dual-Core LTO×LFP & Cloud VPP** o parametrach 135 kW / 267 kWh:

- **rdzeń LFP:** 135 kW / 261 kWh — główny blok pojemnościowy,
- **bufor LTO:** Smol Power Iron 6 kW / 6 kWh, czas przejścia 0 ms, 30 000 cykli — UPS dla obciążeń krytycznych,
- **EMS:** trójpoziomowy (Cloud VPP Platform, Site EMS / Local SCADA, Edge Control Cabinet).

Mocy rdzenia i bufora nie sumuje się do jednej mocy dyspozycyjnej: 135 kW to moc platformy, a 6 kW LTO obsługuje obciążenia krytyczne.

Skalowanie odbywa się liczbą kompletnych węzłów. Model referencyjny to 20 węzłów: LFP 2 700 kW / 5 220 kWh, LTO 120 kW / 120 kWh, łącznie 5,34 MWh przy PV 1,37 MWp.

## Profile EMS a podział pojemności

Podział pojemności użytecznej rdzenia LFP (SoC slicing) zależy od funkcji nadrzędnych EMS i profilu obiektu. Konfiguracja musi deklarować `ems_profile`:

### `industrial_ci` — obiekt przemysłowy C&I

Priorytetem jest zabezpieczenie wszystkich urządzeń krytycznych. Podział rdzenia LFP:

- warstwa awaryjna: 20% (52,2 kWh na węzeł),
- warstwa usług regulacyjnych: 50% (130,5 kWh),
- warstwa arbitrażu i autokonsumpcji: 30% (78,3 kWh).

### `energy_community_rec_cec` — spółdzielnia energetyczna REC/CEC

EMS najpierw zabezpiecza autokonsumpcję powyżej ustawowego progu 70%, a dodatkowo pojemność elastyczną (rezydualną) na świadczenie usług dodatkowych i zapewnienie dodatkowego przychodu członkom społeczności. Procentowy podział warstw wynika z priorytetów EMS i profili produkcji oraz zużycia konkretnego obiektu, dlatego w schemacie może pozostać `null` do czasu symulacji.

## Schemat konfiguracji

Preset referencyjny: [`../data/configurations/reference.json`](../data/configurations/reference.json).

Pola główne:

| Pole | Znaczenie |
|---|---|
| `configuration` | Nazwa presetu |
| `status` | Status modelu, w tym zastrzeżenie o walidacji pilotażowej |
| `canonical_source` | Źródło kanoniczne architektury węzła |
| `pv.capacity_mwp` | Moc instalacji PV |
| `node_type` | Typ węzła: `x1-energy-dual-core-lto-lfp-cloud-vpp` |
| `ems_profile` | Profil EMS: `industrial_ci` albo `energy_community_rec_cec` |
| `nodes` | Liczba kompletnych węzłów Dual-Core |
| `node` | Parametry jednego węzła: rdzeń LFP, bufor LTO, poziomy EMS |
| `totals` | Sumy dla całej konfiguracji |
| `assumptions` | Założenia modelu, np. autokonsumpcja 71% |
| `ems_profiles` | Definicje profili EMS i ich priorytetów |

## Presety

| Preset | Węzły | Profil EMS | PV | LFP | LTO | Pojemność łączna |
|---|---:|---|---:|---:|---:|---:|
| `pilot-small` | 5 | REC/CEC | 0,3425 MWp | 675 kW / 1 305 kWh | 30 kW / 30 kWh | 1 335 kWh |
| `reference` | 20 | C&I | 1,37 MWp | 2 700 kW / 5 220 kWh | 120 kW / 120 kWh | 5 340 kWh |
| `community-large` | 30 | REC/CEC | 2,055 MWp | 4 050 kW / 7 830 kWh | 180 kW / 180 kWh | 8 010 kWh |

Moc PV presetów skaluje się proporcjonalnie do liczby węzłów względem modelu referencyjnego. Presety REC/CEC deklarują próg autokonsumpcji 70% i pojemność rezydualną; procentowy podział warstw ustala EMS dla konkretnego obiektu, więc w presetach pozostaje `null`. Skalowanie pojemności nie oznacza proporcjonalnej zmiany autokonsumpcji ani dostępności usług sieciowych.

## Reguły spójności

- `nodes × 261 kWh = totals.lfp_capacity_kwh`,
- `nodes × 6 kWh = totals.lto_capacity_kwh`,
- `nodes × 267 kWh = totals.capacity_kwh`,
- `nodes × 135 kW = totals.lfp_power_kw`, `nodes × 6 kW = totals.lto_power_kw`,
- udziały SoC slicing sumują się do 100%, gdy są określone,
- profil REC/CEC deklaruje próg autokonsumpcji powyżej 70% i pojemność rezydualną,
- preset `reference` jest zgodny z [`parameters.md`](parameters.md) i `data/parameters.json`.

Reguły sprawdza walidator `tools/validate_configuration.py`:

```bash
python3 tools/validate_configuration.py
```

Bez argumentów waliduje wszystkie pliki JSON w `data/configurations/`; można też podać ścieżki konkretnych konfiguracji. Testy walidatora: `tools/test_validate_configuration.py`.

## Eksport CSV

Zestawienie presetów w formie tabeli: `data/configurations.csv` (jeden wiersz na preset). Plik jest generowany z presetów JSON i nie należy go edytować ręcznie:

```bash
python3 tools/export_configurations_csv.py
```

Skrypt najpierw waliduje każdy preset walidatorem z etapu 2 i przerywa eksport, jeśli którykolwiek preset jest niespójny.
