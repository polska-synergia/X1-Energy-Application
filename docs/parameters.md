# X1 Energy — parametry modelu referencyjnego

Ten dokument zbiera parametry liczbowe modelu referencyjnego X1 Energy w jednym miejscu. Jest źródłem prawdy dla liczb używanych w pozostałej dokumentacji repozytorium, w tym w [`overview.md`](overview.md) i [`architecture.md`](architecture.md).

> **Status:** parametry opisują koncepcję i model referencyjny, a nie wdrożoną instalację. Nie są wynikami pomiarów i wymagają walidacji w pilotażu.

## Parametry podstawowe

| Parametr | Symbol | Wartość | Jednostka | Uwagi |
|---|---|---:|---|---|
| Moc instalacji PV | P_PV | 1,37 | MWp | Moc szczytowa lokalnej instalacji fotowoltaicznej |
| Pojemność magazynu BESS | E_BESS | 5,34 | MWh | Łączna pojemność modelu referencyjnego |
| Liczba węzłów BESS | N | 20 | szt. | Architektura rozproszona |
| Pojemność jednego węzła | E_node | 267 | kWh | Węzeł Dual-Core LTO×LFP: 261 kWh LFP + 6 kWh LTO |
| Moc węzła (platforma) | P_node | 135 | kW | Moc rdzenia LFP; bufor LTO ma osobną moc 6 kW |
| Rdzeń LFP | — | 135 kW / 261 kWh | — | Główny blok pojemnościowy węzła |
| Bufor LTO | — | 6 kW / 6 kWh | — | Smol Power Iron, 48 V DC, przejście 0 ms, 30 000 cykli |
| Chemia magazynu | — | LTO×LFP | — | Warstwa LTO (UPS) + warstwa LFP (pojemnościowa) |
| Autokonsumpcja | — | 71 | % | Założenie modelu, patrz niżej |

## Parametry pochodne

Wartości wynikające wprost z parametrów podstawowych:

| Parametr pochodny | Wartość | Jak liczony |
|---|---:|---|
| Stosunek pojemności magazynu do mocy PV | ok. 3,9 MWh/MWp | 5,34 MWh ÷ 1,37 MWp |
| Czas ładowania magazynu pełną mocą PV | ok. 3,9 h | Przy założeniu stałej mocy szczytowej PV i pominięciu strat oraz bieżącego zużycia |
| Udział jednego węzła w pojemności | 5% | 1 ÷ 20 węzłów |

Parametry pochodne służą orientacji w skali modelu. Nie uwzględniają sprawności ładowania i rozładowania, degradacji ogniw ani rzeczywistych profili produkcji i zużycia.

## Autokonsumpcja 71%

Autokonsumpcja oznacza udział energii wytworzonej lokalnie (z PV), który jest zużywany na miejscu przez społeczność, zamiast trafiać do sieci.

- Wartość 71% jest założeniem modelu referencyjnego, a nie pomiarem z działającej instalacji.
- W materiałach projektu poziom ten jest odnoszony do art. 38a ustawy o odnawialnych źródłach energii. Odniesienie to wymaga potwierdzenia prawnego i technicznego dla konkretnego wdrożenia, w tym sposobu rozliczeń społeczności energetycznej.
- Rzeczywista autokonsumpcja zależy od profili produkcji PV i zapotrzebowania odbiorców, pojemności magazynu oraz strategii sterowania. Walidacja wymaga danych z pilotażu lub symulacji na profilach godzinowych.

## Wrażliwość modelu na liczbę węzłów

Pojemność rośnie liniowo z liczbą węzłów o pojemności 267 kWh:

| Liczba węzłów | Pojemność BESS | Stosunek do PV 1,37 MWp |
|---:|---:|---:|
| 10 | 2,67 MWh | ok. 1,9 MWh/MWp |
| 20 (model referencyjny) | 5,34 MWh | ok. 3,9 MWh/MWp |
| 30 | 8,01 MWh | ok. 5,8 MWh/MWp |

Tabela pokazuje wyłącznie skalowanie pojemności. Nie oznacza, że autokonsumpcja rośnie proporcjonalnie — jej zależność od pojemności jest nieliniowa i wymaga symulacji na profilach godzinowych.

## Podział pojemności a profil EMS

Jeden węzeł to platforma Dual-Core: rdzeń LFP 135 kW / 261 kWh oraz bufor LTO 6 kW / 6 kWh, razem 267 kWh. Dla 20 węzłów daje to 5 220 kWh LFP i 120 kWh LTO. Mocy rdzenia i bufora nie sumuje się do jednej mocy dyspozycyjnej: 135 kW to moc platformy, a 6 kW LTO obsługuje obciążenia krytyczne jako bufor UPS.

Podział pojemności użytecznej rdzenia LFP (SoC slicing) zależy od funkcji nadrzędnych EMS i profilu obiektu:

- **Obiekt przemysłowy C&I** — priorytetem jest zabezpieczenie wszystkich urządzeń krytycznych; podział: warstwa awaryjna 20% (52,2 kWh na węzeł), usług regulacyjnych 50% (130,5 kWh), arbitrażu i autokonsumpcji 30% (78,3 kWh).
- **Spółdzielnia energetyczna REC/CEC** — EMS najpierw zabezpiecza autokonsumpcję powyżej ustawowego progu 70%, a dodatkowo pojemność elastyczną (rezydualną) na usługi dodatkowe i dodatkowy przychód członków społeczności. Procentowy podział wynika z priorytetów EMS i profili obiektu, a nie ze stałej proporcji.

## Czego parametry nie określają

Obecny model nie podaje między innymi:

- sprawności cyklu, głębokości rozładowania i degradacji ogniw,
- kosztów inwestycyjnych i eksploatacyjnych.

Braki te są świadome na etapie koncepcji. Uzupełnienie ich wymaga założeń projektowych dla konkretnej lokalizacji i walidacji w pilotażu; listę kwestii otwartych zbiera [`assumptions.md`](assumptions.md) *(planowane)*.

## Eksport parametrów

Planowany eksport parametrów do JSON/CSV (zgłoszenie #2 w repozytorium) powinien korzystać z tabeli parametrów podstawowych z tego dokumentu jako źródła prawdy, aby dokumentacja i dane eksportowane nie rozjeżdżały się.

## Źródła kanoniczne

- Architektura systemu X1 Energy: <https://x1-energy-system-architecture.netlify.app/>
- Specyfikacja systemu operacyjnego LTO×LFP (PL): <https://x1-energy-system-operacyjny-lto-lfp.netlify.app/>
- Polska Synergia: <https://polska-synergia.pl>

W razie rozbieżności między stronami zewnętrznymi a tym dokumentem, dla parametrów liczbowych obowiązuje ten dokument.
