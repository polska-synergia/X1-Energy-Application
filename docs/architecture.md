# X1 Energy — architektura systemu

Ten dokument opisuje architekturę referencyjną X1 Energy: hybrydowego systemu magazynowania energii LTO×LFP rozwijanego przez Polska Synergia Sp. z o.o. dla polskich społeczności energetycznych (REC/CEC), kompleksów mieszkaniowych oraz zastosowań VPP i Smart Grid.

> **Status:** to koncepcja i model referencyjny, a nie wdrożona instalacja. Opisane przepływy i parametry wymagają walidacji w pilotażu. Przegląd projektu znajduje się w [`overview.md`](overview.md).

## Zasada architektury

X1 Energy dzieli zadania magazynowania między dwie warstwy o różnych rolach:

- **Rdzeń LFP (magazyn pojemnościowy)** — 135 kW / 261 kWh na węzeł; przechowuje główną część energii i obsługuje arbitraż, peak shaving, autokonsumpcję PV oraz orkiestrację VPP.
- **Bufor LTO (UPS)** — Smol Power Iron 6 kW / 6 kWh na węzeł, 48 V DC, podwójna konwersja, czas przejścia 0 ms, 30 000 cykli; zabezpiecza obciążenia krytyczne.

Jeden węzeł to zintegrowana platforma **X1 Energy Dual-Core LTO×LFP & Cloud VPP** o parametrach 135 kW / 267 kWh, opracowana dla środowisk przemysłowych i infrastruktury krytycznej. Mocy rdzenia i bufora nie sumuje się do jednej mocy dyspozycyjnej.

Taki podział pozwala oddzielić funkcję niezawodności (ciągłość zasilania obciążeń krytycznych) od funkcji pojemnościowej (przesuwanie energii z PV w czasie i bilansowanie społeczności).

## Elementy systemu

| Element | Rola w modelu referencyjnym |
|---|---|
| Instalacja PV | Lokalne źródło energii, 1,37 MWp w modelu referencyjnym |
| Rdzeń LFP | 135 kW / 261 kWh na węzeł; główna pojemność magazynu |
| Bufor LTO | 6 kW / 6 kWh na węzeł; UPS dla obciążeń krytycznych (Smol Power Iron) |
| EMS | Trójpoziomowy: Cloud VPP Platform, Site EMS / Local SCADA, Edge Control Cabinet |
| Węzły BESS | 20 rozproszonych węzłów po 267 kWh, łącznie 5,34 MWh |
| Odbiorcy | Społeczność energetyczna / kompleks mieszkaniowy, w tym obciążenia krytyczne |
| Sieć i usługi | Współpraca z siecią, zastosowania VPP i Smart Grid |

Parametry liczbowe i ich uzasadnienie opisuje [`parameters.md`](parameters.md) *(planowane)*. Założenia i ograniczenia modelu zbiera [`assumptions.md`](assumptions.md) *(planowane)*.

## Diagram architektury

```mermaid
flowchart LR
    PV["Instalacja PV<br/>1,37 MWp"] --> BESS["Węzły BESS<br/>20 × 267 kWh = 5,34 MWh"]
    BESS --> LTO["Warstwa LTO<br/>bufor UPS"]
    BESS --> LFP["Warstwa LFP<br/>magazyn pojemnościowy"]
    LTO --> CRIT["Obciążenia krytyczne"]
    LFP --> LOAD["Odbiorcy społeczności<br/>energetycznej"]
    PV --> LOAD
    BESS <--> GRID["Sieć / VPP / Smart Grid"]
    LOAD --> CRIT
```

Diagram pokazuje role warstw i kierunki przepływu energii w modelu referencyjnym. Nie jest schematem elektrycznym ani projektem wykonawczym.

## Przepływy energii

### Ładowanie z PV

Gdy produkcja PV przewyższa bieżące zapotrzebowanie odbiorców, nadwyżka ładuje magazyn. Celem modelu jest wysoka autokonsumpcja energii wytwarzanej lokalnie (71% w modelu referencyjnym; patrz [`overview.md`](overview.md)).

### Rozładowanie na potrzeby odbiorców

Gdy zapotrzebowanie przewyższa produkcję PV, warstwa LFP oddaje zgromadzoną energię odbiorcom społeczności. To podstawowy cykl bilansowania dobowego.

### Zabezpieczenie obciążeń krytycznych

Warstwa LTO pełni rolę bufora UPS: utrzymuje zasilanie obciążeń krytycznych przy zakłóceniach i krótkich przerwach, niezależnie od bieżącego stanu naładowania warstwy pojemnościowej. Zakres obciążeń krytycznych i wymagany czas podtrzymania muszą zostać określone dla konkretnej lokalizacji przed pilotażem.

### Współpraca z siecią, VPP i Smart Grid

Rozproszone węzły BESS są projektowane z myślą o elastyczności: magazyn może reagować na sygnały sieciowe i uczestniczyć w usługach VPP, o ile pozwolą na to warunki przyłączenia i regulacje dla danego wdrożenia. Szczegóły integracji z siecią nie są częścią obecnego modelu i wymagają doprecyzowania z operatorem sieci.

## Rozproszone węzły BESS

Model referencyjny zakłada 20 węzłów po 267 kWh zamiast jednego centralnego magazynu. Architektura rozproszona:

- pozwala dopasować pojemność do skali społeczności przez zmianę liczby węzłów,
- ogranicza skutki awarii pojedynczego węzła dla całego systemu,
- ułatwia etapowanie inwestycji — od pilotażu w ograniczonej skali do pełnego modelu.

Modułowa konfiguracja węzłów jest planowanym rozwinięciem projektu (zob. `ROADMAP.md` w repozytorium).

## Co wymaga walidacji przed pilotażem

- Rzeczywiste profile produkcji PV i zapotrzebowania odbiorców dla wybranej lokalizacji.
- Finalny podział pojemności użytecznej rdzenia LFP dla profilu obiektu: w C&I priorytetem jest zabezpieczenie urządzeń krytycznych (SoC slicing 20/50/30%), a w spółdzielni energetycznej REC/CEC EMS najpierw zabezpiecza autokonsumpcję powyżej ustawowego progu 70% oraz pojemność elastyczną (rezydualną) na usługi dodatkowe.
- Sprawności, degradacja ogniw i zachowanie systemu w cyklu rocznym.
- Warunki przyłączenia do sieci i formalności u operatora sieci dystrybucyjnej.
- Zasady rozliczeń społeczności energetycznej i odniesienie autokonsumpcji do art. 38a ustawy o odnawialnych źródłach energii.

## Źródła kanoniczne

- Architektura systemu X1 Energy: <https://x1-energy-system-architecture.netlify.app/>
- Specyfikacja systemu operacyjnego LTO×LFP (PL): <https://x1-energy-system-operacyjny-lto-lfp.netlify.app/>
- Smol Power Iron: <https://polska-synergia.pl/oferta/smol-power-iron>
- Polska Synergia: <https://polska-synergia.pl>

W razie rozbieżności parametrów liczbowych źródłem prawdy powinna być dokumentacja w repozytorium, a strony zewnętrzne pełnią rolę prezentacji.
