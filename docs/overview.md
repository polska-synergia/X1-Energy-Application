# X1 Energy — przegląd projektu

X1 Energy to koncepcja hybrydowego systemu magazynowania energii LTO×LFP rozwijana przez Polska Synergia Sp. z o.o. dla polskich społeczności energetycznych (REC/CEC), kompleksów mieszkaniowych oraz zastosowań VPP i Smart Grid.

> **Status:** to model i architektura referencyjna, a nie wdrożona instalacja. Parametry podane w dokumentacji opisują model referencyjny i wymagają walidacji w pilotażu.

## Problem

Społeczności energetyczne i kompleksy mieszkaniowe muszą jednocześnie:

- zwiększać wykorzystanie energii wytwarzanej lokalnie, m.in. z instalacji PV,
- bilansować zmienną produkcję i zapotrzebowanie w czasie,
- chronić obciążenia krytyczne przed przerwami w zasilaniu,
- przygotować infrastrukturę do współpracy z siecią, w tym usług VPP i Smart Grid.

Jedna technologia magazynowania nie zawsze dobrze odpowiada na wszystkie te potrzeby. Dlatego X1 Energy łączy dwie warstwy o różnych rolach.

## Rozwiązanie w skrócie

- **Rdzeń LFP** — 135 kW / 261 kWh na węzeł; zapewnia główną pojemność magazynu energii.
- **Bufor LTO** — Smol Power Iron 6 kW / 6 kWh na węzeł, czas przejścia 0 ms; tworzy bufor UPS dla obciążeń krytycznych.

Jeden węzeł to zintegrowana platforma **X1 Energy Dual-Core LTO×LFP & Cloud VPP** o parametrach 135 kW / 267 kWh. Podział pojemności użytecznej rdzenia LFP zależy od profilu EMS: w obiekcie przemysłowym C&I priorytetem jest zabezpieczenie urządzeń krytycznych, a w spółdzielni energetycznej REC/CEC EMS najpierw zabezpiecza autokonsumpcję powyżej ustawowego progu 70% oraz pojemność elastyczną (rezydualną) na usługi dodatkowe.
- **Architektura rozproszona** — model referencyjny zakłada 20 węzłów BESS.
- **Współpraca z PV** — magazyn jest projektowany z myślą o wysokiej autokonsumpcji energii z lokalnej instalacji fotowoltaicznej.
- **Gotowość sieciowa** — koncepcja uwzględnia zastosowania VPP i Smart Grid.

Szczegóły architektury węzła Dual-Core opisuje `architecture.md`, a uzasadnienie liczb — `parameters.md`.

## Parametry modelu referencyjnego

| Parametr | Wartość modelu |
|---|---:|
| Moc instalacji PV | 1,37 MWp |
| Pojemność BESS | 5,34 MWh |
| Liczba węzłów BESS | 20 |
| Pojemność jednego węzła | 267 kWh |
| Chemia magazynu | LTO×LFP |
| Autokonsumpcja | 71% |

Wartości te są parametrami projektowymi modelu, a nie wynikami pomiarów z działającej instalacji. W szczególności poziom autokonsumpcji 71% należy traktować jako założenie modelu; jego odniesienie do art. 38a ustawy o odnawialnych źródłach energii wymaga potwierdzenia dla konkretnego wdrożenia.

## Dla kogo jest X1 Energy

- **Społeczności energetyczne (REC/CEC)** — lokalne bilansowanie energii i wyższa autokonsumpcja.
- **Kompleksy mieszkaniowe** — magazynowanie energii z PV i zabezpieczenie obciążeń krytycznych.
- **Operatorzy i integratorzy VPP / Smart Grid** — rozproszone węzły magazynowe jako element elastyczności systemu.

## Status i droga do pilotażu

Obecny etap to publiczna demonstracja architektury referencyjnej i modelu technicznego. Kolejne kroki przed wdrożeniem to:

1. walidacja parametrów i założeń modelu,
2. doprecyzowanie wymagań technicznych i formalnych dla konkretnej lokalizacji,
3. pilotaż w ograniczonej skali,
4. ocena wyników pilotażu przed decyzją o szerszym wdrożeniu.

## Źródła kanoniczne

- Architektura systemu X1 Energy: <https://x1-energy-system-architecture.netlify.app/>
- Specyfikacja systemu operacyjnego LTO×LFP (PL): <https://x1-energy-system-operacyjny-lto-lfp.netlify.app/>
- Smol Power Iron: <https://polska-synergia.pl/oferta/smol-power-iron>
- Polska Synergia: <https://polska-synergia.pl>

Repozytorium zawiera interaktywne demo i dokumentację modelu. W razie rozbieżności parametrów liczbowych źródłem prawdy powinna być dokumentacja w repozytorium, a strony zewnętrzne pełnią rolę prezentacji.

## Dalsza lektura

- `architecture.md` — węzeł Dual-Core, EMS i przepływy energii
- `parameters.md` — parametry referencyjne i ich uzasadnienie
- `use-cases.md` — scenariusze użycia
- `assumptions.md` — założenia, ograniczenia i pytania przed pilotażem
- `glossary.md` — słownik pojęć
