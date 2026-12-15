# X1 Energy — architektura systemu

Ten dokument opisuje architekturę referencyjną X1 Energy: hybrydowego systemu magazynowania energii LTO×LFP rozwijanego przez Polska Synergia Sp. z o.o. dla polskich społeczności energetycznych (REC/CEC), kompleksów mieszkaniowych oraz zastosowań VPP i Smart Grid.

> **Status:** to koncepcja i model referencyjny, a nie wdrożona instalacja. Opisane przepływy i parametry wymagają walidacji w pilotażu. Przegląd projektu znajduje się w [`overview.md`](overview.md).

## Zasada architektury

X1 Energy dzieli zadania magazynowania między dwie warstwy o różnych rolach:

- **Warstwa LTO (bufor UPS)** — ogniwa Smol Power Iron LTO zabezpieczają obciążenia krytyczne i przejmują krótkie, pilne potrzeby energetyczne.
- **Warstwa LFP (magazyn pojemnościowy)** — moduły LFP przechowują główną część energii i obsługują dłuższe cykle bilansowania.

Taki podział pozwala oddzielić funkcję niezawodności (ciągłość zasilania obciążeń krytycznych) od funkcji pojemnościowej (przesuwanie energii z PV w czasie i bilansowanie społeczności).

## Elementy systemu

| Element | Rola w modelu referencyjnym |
|---|---|
| Instalacja PV | Lokalne źródło energii, 1,37 MWp w modelu referencyjnym |
| Warstwa LTO | Bufor UPS dla obciążeń krytycznych (Smol Power Iron LTO) |
| Warstwa LFP | Główna pojemność magazynu energii |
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
- Podział pojemności między warstwy LTO i LFP oraz wymagany czas podtrzymania obciążeń krytycznych.
- Sprawności, degradacja ogniw i zachowanie systemu w cyklu rocznym.
- Warunki przyłączenia do sieci i formalności u operatora sieci dystrybucyjnej.
- Zasady rozliczeń społeczności energetycznej i odniesienie autokonsumpcji do art. 38a ustawy o odnawialnych źródłach energii.

## Źródła kanoniczne

- Architektura systemu X1 Energy: <https://x1-energy-system-architecture.netlify.app/>
- Specyfikacja systemu operacyjnego LTO×LFP (PL): <https://x1-energy-system-operacyjny-lto-lfp.netlify.app/>
- Smol Power Iron: <https://polska-synergia.pl/oferta/smol-power-iron>
- Polska Synergia: <https://polska-synergia.pl>

W razie rozbieżności parametrów liczbowych źródłem prawdy powinna być dokumentacja w repozytorium, a strony zewnętrzne pełnią rolę prezentacji.
