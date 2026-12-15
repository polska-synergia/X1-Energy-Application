# X1 Energy — scenariusze użycia

Ten dokument opisuje główne scenariusze zastosowania X1 Energy: hybrydowego systemu magazynowania energii LTO×LFP rozwijanego przez Polska Synergia Sp. z o.o.

> **Status:** X1 Energy to koncepcja i model referencyjny, a nie wdrożona instalacja. Scenariusze pokazują dopasowanie architektury do potrzeb, a nie wyniki z działających wdrożeń. Parametry modelu zbiera [`parameters.md`](parameters.md), a architekturę opisuje [`architecture.md`](architecture.md).

## 1. Społeczność energetyczna (REC/CEC)

**Potrzeba.** Grupa odbiorców i wytwórców chce zużywać lokalnie jak najwięcej energii z własnej instalacji PV, bilansować produkcję i zapotrzebowanie oraz rozliczać się w ramach społeczności.

**Dopasowanie X1 Energy.**

- Warstwa LFP magazynuje nadwyżki PV i oddaje energię, gdy produkcja spada — wspiera autokonsumpcję (71% w modelu referencyjnym, jako założenie do walidacji).
- Rozproszone węzły BESS pozwalają dopasować pojemność do skali społeczności przez liczbę węzłów.
- Warstwa LTO zabezpiecza obciążenia krytyczne społeczności niezależnie od bilansu dobowego.

**Wymagania wstępne.** Profile produkcji PV i zapotrzebowania członków społeczności, zasady rozliczeń, warunki przyłączenia do sieci oraz potwierdzenie odniesienia autokonsumpcji do art. 38a ustawy o odnawialnych źródłach energii dla konkretnego wdrożenia.

## 2. Kompleks mieszkaniowy

**Potrzeba.** Osiedle lub kompleks budynków z instalacją PV chce obniżyć pobór energii z sieci, wykorzystać nadwyżki na miejscu i utrzymać zasilanie systemów krytycznych budynku.

**Dopasowanie X1 Energy.**

- Magazyn przesuwa energię z godzin produkcji PV na godziny szczytowego zużycia mieszkańców.
- Bufor LTO podtrzymuje obciążenia krytyczne, np. systemy bezpieczeństwa, łączność i oświetlenie awaryjne; ich zakres określa się dla konkretnego obiektu.
- Etapowanie przez węzły BESS pozwala zacząć od pilotażu dla części kompleksu.

**Wymagania wstępne.** Audyt energetyczny obiektu, lista obciążeń krytycznych i wymagany czas podtrzymania, miejsce na węzły magazynu oraz uzgodnienia z operatorem sieci.

## 3. Wirtualna elektrownia (VPP)

**Potrzeba.** Operator lub agregator VPP potrzebuje rozproszonych zasobów elastyczności, które mogą reagować na sygnały sieciowe i cenowe.

**Dopasowanie X1 Energy.**

- 20 węzłów BESS w modelu referencyjnym tworzy rozproszony zasób magazynowy o łącznej pojemności 5,34 MWh.
- Podział na warstwy pozwala oddzielić pojemność dysponowaną do usług sieciowych (LFP) od rezerwy bezpieczeństwa obciążeń krytycznych (LTO).

**Wymagania wstępne.** Moc ładowania i rozładowania węzłów, interfejs sterowania i telemetrii, zasady rynku elastyczności oraz warunki przyłączenia. Model referencyjny nie określa jeszcze mocy ani interfejsów — to kwestie do doprecyzowania przed pilotażem, patrz [`assumptions.md`](assumptions.md).

## 4. Smart Grid i współpraca z siecią

**Potrzeba.** Sieć dystrybucyjna z rosnącym udziałem PV potrzebuje lokalnego bilansowania, aby ograniczać przeciążenia i wahania napięcia.

**Dopasowanie X1 Energy.**

- Lokalny magazyn przy społeczności energetycznej pochłania nadwyżki PV zamiast oddawać je w całości do sieci.
- Rozproszone węzły mogą w przyszłości wspierać usługi sieciowe, o ile pozwolą na to warunki przyłączenia i regulacje.

**Wymagania wstępne.** Uzgodnienia z operatorem systemu dystrybucyjnego (OSD), wymagania techniczne przyłączenia oraz strategia sterowania magazynem.

## Porównanie scenariuszy

| Scenariusz | Główna korzyść | Kluczowa warstwa | Najważniejsze wymaganie wstępne |
|---|---|---|---|
| Społeczność energetyczna | Autokonsumpcja i bilansowanie lokalne | LFP | Profile produkcji i zużycia, zasady rozliczeń |
| Kompleks mieszkaniowy | Niższy pobór z sieci, zasilanie krytyczne | LTO + LFP | Audyt obiektu, lista obciążeń krytycznych |
| VPP | Elastyczność dla sieci | LFP (dysponowana) | Moc węzłów, sterowanie, rynek elastyczności |
| Smart Grid | Lokalne bilansowanie nadwyżek PV | LFP | Uzgodnienia z OSD |

## Droga od scenariusza do pilotażu

1. Wybrać scenariusz i konkretną lokalizację.
2. Zebrać profile produkcji PV i zapotrzebowania oraz listę obciążeń krytycznych.
3. Zweryfikować parametry modelu na danych lokalizacji (patrz [`assumptions.md`](assumptions.md)).
4. Uzgodnić warunki przyłączenia i formalności.
5. Zrealizować pilotaż w ograniczonej skali i ocenić wyniki przed szerszym wdrożeniem.
