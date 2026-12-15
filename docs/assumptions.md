# X1 Energy — założenia, ograniczenia i pytania przed pilotażem

Ten dokument zbiera założenia modelu referencyjnego X1 Energy, jego ograniczenia oraz pytania, na które trzeba odpowiedzieć przed pilotażem. Uzupełnia [`parameters.md`](parameters.md) i [`architecture.md`](architecture.md).

> **Status:** X1 Energy to koncepcja i model referencyjny, a nie wdrożona instalacja. Żadna liczba w dokumentacji nie pochodzi z pomiarów działającego systemu.

## Założenia modelu

1. **Parametry referencyjne.** PV 1,37 MWp, BESS 5,34 MWh w 20 węzłach po 267 kWh, chemia LTO×LFP. To punkt odniesienia do obliczeń, a nie projekt wykonawczy dla konkretnej lokalizacji.
2. **Węzeł Dual-Core.** Jeden węzeł to platforma 135 kW / 267 kWh: rdzeń LFP 135 kW / 261 kWh oraz bufor LTO Smol Power Iron 6 kW / 6 kWh (0 ms, 30 000 cykli). Podział pojemności użytecznej rdzenia LFP zależy od funkcji nadrzędnych EMS: w obiekcie przemysłowym C&I priorytetem jest zabezpieczenie urządzeń krytycznych (SoC slicing 20/50/30%), a w spółdzielni energetycznej REC/CEC EMS najpierw zabezpiecza autokonsumpcję powyżej ustawowego progu 70% i pojemność elastyczną (rezydualną) na usługi dodatkowe.
3. **Autokonsumpcja 71%.** Wartość założona w modelu. Rzeczywisty poziom zależy od profili produkcji i zużycia, pojemności magazynu i strategii sterowania.
4. **Skalowanie węzłami.** Pojemność rośnie liniowo z liczbą węzłów po 267 kWh. Autokonsumpcja i korzyści nie rosną liniowo — wymagają symulacji na profilach godzinowych.
5. **Gotowość sieciowa.** Koncepcja zakłada zastosowania VPP i Smart Grid, ale nie określa interfejsów sterowania, telemetrii ani warunków rynkowych.

## Ograniczenia modelu

- Brak danych pomiarowych z rzeczywistej instalacji — wszystkie wartości są projektowe.
- Brak sprawności cyklu, głębokości rozładowania (DoD) i degradacji ogniw w czasie.
- Brak kosztów inwestycyjnych i eksploatacyjnych oraz analizy ekonomicznej.
- Odniesienie autokonsumpcji do art. 38a ustawy o odnawialnych źródłach energii wymaga potwierdzenia prawnego i technicznego dla konkretnego wdrożenia.
- Dokumentacja nie jest schematem elektrycznym ani projektem wykonawczym i nie zastępuje uzgodnień z operatorem sieci.

## Pytania przed pilotażem

### Techniczne

- Jakie są profile godzinowe produkcji PV i zapotrzebowania dla wybranej lokalizacji?
- Jaki finalny podział pojemności użytecznej rdzenia LFP ustali EMS dla profilu obiektu (C&I albo REC/CEC)?
- Jakie sprawności, DoD i degradację przyjmujemy dla obu chemii ogniw?
- Jak wygląda sterowanie magazynem i telemetria węzłów?

### Formalne i sieciowe

- Jakie są warunki przyłączenia do sieci i wymagania operatora systemu dystrybucyjnego (OSD)?
- Jak rozliczana będzie społeczność energetyczna i jak autokonsumpcja odnosi się do art. 38a ustawy o OZE w tym konkretnym układzie?
- Jakie pozwolenia i odbiory są wymagane dla magazynu tej skali?

### Ekonomiczne

- Jaki jest koszt inwestycyjny węzła i całego systemu w skali pilotażu oraz modelu referencyjnego?
- Jakie przychody lub oszczędności zakłada scenariusz: autokonsumpcja, usługi VPP, unikanie przerw w zasilaniu?
- Jaki jest okres zwrotu przy konserwatywnych założeniach?

## Walidacja w pilotażu

Pilotaż w ograniczonej skali powinien zweryfikować co najmniej:

1. rzeczywistą autokonsumpcję na profilach godzinowych,
2. sprawność cyklu i zachowanie obu warstw w pracy dobowej,
3. czas podtrzymania obciążeń krytycznych przez warstwę LTO,
4. współpracę z siecią w warunkach przyłączenia,
5. koszty eksploatacji i obsługę węzłów.

Wyniki pilotażu powinny zaktualizować [`parameters.md`](parameters.md), zanim parametry modelu zostaną użyte w materiałach dla partnerów jako wartości potwierdzone.

## Powiązane dokumenty

- Przegląd projektu: [`overview.md`](overview.md)
- Architektura: [`architecture.md`](architecture.md)
- Parametry: [`parameters.md`](parameters.md)
- Scenariusze użycia: [`use-cases.md`](use-cases.md)
- Słownik: [`glossary.md`](glossary.md)
