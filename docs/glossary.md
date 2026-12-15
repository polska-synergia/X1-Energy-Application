# X1 Energy — słownik pojęć

Słownik pojęć używanych w dokumentacji X1 Energy, po polsku i z angielskimi odpowiednikami. Definicje są uproszczone i dostosowane do kontekstu projektu; nie zastępują definicji prawnych ani norm technicznych.

## A

**Autokonsumpcja** *(self-consumption)* — udział energii wytworzonej lokalnie, np. z instalacji PV, który jest zużywany na miejscu zamiast trafiać do sieci. W modelu referencyjnym X1 Energy: 71% (założenie, patrz [`parameters.md`](parameters.md)).

**Architektura referencyjna** *(reference architecture)* — modelowy układ systemu służący jako punkt odniesienia dla projektów wdrożeniowych. X1 Energy jest obecnie architekturą referencyjną, a nie wdrożoną instalacją.

## B

**BESS** *(Battery Energy Storage System)* — bateryjny magazyn energii. W modelu X1 Energy: 20 rozproszonych węzłów o łącznej pojemności 5,34 MWh.

**Bufor UPS** *(UPS buffer)* — warstwa magazynu utrzymująca zasilanie obciążeń krytycznych przy zakłóceniach. W X1 Energy rolę tę pełni warstwa LTO.

## C

**CEC** *(Citizen Energy Community)* — obywatelska społeczność energetyczna, jedna z form społeczności energetycznych w prawie Unii Europejskiej.

**Cykl ładowania i rozładowania** *(charge–discharge cycle)* — pełne naładowanie i rozładowanie magazynu. Liczba cykli wpływa na żywotność ogniw.

## D

**Degradacja ogniw** *(cell degradation)* — stopniowa utrata pojemności i sprawności ogniw w czasie i wraz z liczbą cykli. Model referencyjny jej nie określa; wymaga walidacji.

**DoD** *(Depth of Discharge)* — głębokość rozładowania, czyli jaka część pojemności magazynu jest wykorzystywana w cyklu.

## E

**Elastyczność** *(flexibility)* — zdolność systemu do przesuwania poboru lub oddawania energii w czasie, np. w odpowiedzi na sygnały sieciowe lub cenowe.

## L

**LFP** *(lithium iron phosphate)* — chemia ogniw litowo-żelazowo-fosforanowych. W X1 Energy warstwa LFP zapewnia główną pojemność magazynu.

**LTO** *(lithium titanate)* — chemia ogniw litowo-tytanowych. W X1 Energy ogniwa Smol Power Iron LTO tworzą warstwę bufora UPS dla obciążeń krytycznych.

## M

**Model referencyjny** *(reference model)* — zestaw parametrów projektowych przyjętych do obliczeń i prezentacji koncepcji. Parametry modelu X1 Energy zbiera [`parameters.md`](parameters.md).

**MWp** *(megawatt peak)* — megawat mocy szczytowej instalacji fotowoltaicznej w warunkach standardowych. Model X1 Energy: 1,37 MWp.

## O

**Obciążenia krytyczne** *(critical loads)* — odbiorniki, które muszą zachować zasilanie także przy zakłóceniach, np. systemy bezpieczeństwa, łączność lub chłodzenie. Ich zakres określa się dla konkretnej lokalizacji.

**OSD** *(operator systemu dystrybucyjnego)* — podmiot zarządzający siecią dystrybucyjną, z którym uzgadnia się warunki przyłączenia instalacji i magazynu.

## P

**Pilotaż** *(pilot)* — wdrożenie w ograniczonej skali służące walidacji założeń modelu przed decyzją o szerszym wdrożeniu.

**PV** *(photovoltaics)* — fotowoltaika; instalacja wytwarzająca energię elektryczną ze światła słonecznego.

## R

**REC** *(Renewable Energy Community)* — społeczność energii odnawialnej, forma społeczności energetycznej w prawie Unii Europejskiej, nastawiona na lokalną produkcję i zużycie energii odnawialnej.

## S

**Smart Grid** — inteligentna sieć elektroenergetyczna, wykorzystująca pomiary, komunikację i automatykę do bilansowania produkcji i zużycia energii.

**Społeczność energetyczna** *(energy community)* — grupa odbiorców i wytwórców współpracujących przy lokalnym wytwarzaniu, magazynowaniu i zużywaniu energii. Główny adresat X1 Energy.

**Sprawność cyklu** *(round-trip efficiency)* — stosunek energii oddanej przez magazyn do energii pobranej przy ładowaniu. Model referencyjny jej nie określa.

## V

**VPP** *(Virtual Power Plant)* — wirtualna elektrownia: zestaw rozproszonych źródeł, magazynów i odbiorców zarządzanych wspólnie jako jeden zasób elastyczności dla sieci.

## W

**Węzeł BESS** *(BESS node)* — pojedyncza, rozproszona jednostka magazynu energii. W modelu X1 Energy: 20 węzłów po 267 kWh.

## Źródła

- Przegląd projektu: [`overview.md`](overview.md)
- Architektura: [`architecture.md`](architecture.md)
- Parametry: [`parameters.md`](parameters.md)
- Polska Synergia: <https://polska-synergia.pl>
