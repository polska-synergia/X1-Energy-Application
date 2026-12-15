# X1 Energy — dokumentacja deweloperska

Ten dokument opisuje strukturę repozytorium X1 Energy, sposób pracy nad statycznym demo i dokumentacją oraz zasady współpracy. Zasady zgłaszania zmian zbiera także `CONTRIBUTING.md` w głównym katalogu repozytorium, a plan rozwoju — `ROADMAP.md`.

## Struktura repozytorium

| Ścieżka | Zawartość |
|---|---|
| `index.html` | Autonomiczna, interaktywna aplikacja webowa (Chart.js + Tailwind CSS), statyczny snapshot demo |
| `se-ruda-system-operacyjny-lto-lfp.html` | Statyczny snapshot strony specyfikacji systemu operacyjnego LTO×LFP (PL) |
| `x1-static.css` | Arkusz stylów statycznych stron |
| `fonts/` | Fonty Inter używane przez strony |
| `*.webp` | Grafiki projektu (m.in. `x1-energy-bess.webp`, `social-energy-community.webp`) |
| `docs/` | Dokumentacja projektu (PL): overview, architecture, parameters, use-cases, assumptions, glossary, development |
| `README.md` | Strona startowa repozytorium (EN) |
| `CONTRIBUTING.md` | Zasady współpracy |
| `ROADMAP.md` | Plan rozwoju |
| `NOTICE.md` | Informacje o prawach do grafik i materiałów |
| `LICENSE` | Licencja MIT |
| `.env.example` | Przykładowa konfiguracja środowiska (bez sekretów) |

## Uruchomienie lokalne

Repozytorium zawiera statyczne strony HTML — nie wymaga budowania ani instalacji zależności.

1. Sklonuj repozytorium:

   ```bash
   git clone https://github.com/polska-synergia/X1-Energy-Application.git
   cd X1-Energy-Application
   ```

2. Uruchom lokalny serwer statyczny, np.:

   ```bash
   python3 -m http.server 8000
   ```

3. Otwórz w przeglądarce `http://localhost:8000/` (demo) lub `http://localhost:8000/se-ruda-system-operacyjny-lto-lfp.html` (specyfikacja PL).

Otwarcie plików HTML bezpośrednio z dysku (`file://`) może ograniczać działanie części funkcji, dlatego zalecany jest lokalny serwer.

## Źródła kanoniczne a snapshoty

- Pliki HTML w repozytorium są **snapshotami** stron kanonicznych, a nie ich źródłem. Wersje kanoniczne:
  - architektura systemu: <https://x1-energy-system-architecture.netlify.app/>
  - specyfikacja LTO×LFP (PL): <https://x1-energy-system-operacyjny-lto-lfp.netlify.app/>
- Parametry liczbowe modelu mają jedno źródło prawdy: [`parameters.md`](parameters.md). Zmiana parametru zaczyna się tam, a dopiero potem trafia do pozostałych dokumentów i stron.
- X1 Energy to koncepcja i model referencyjny, a nie wdrożona instalacja. Dokumentacja i demo muszą to zaznaczać; autokonsumpcja 71% jest założeniem modelu, a jej odniesienie do art. 38a ustawy o OZE wymaga potwierdzenia dla konkretnego wdrożenia.

## Praca nad dokumentacją

Dokumentacja w `docs/` jest pisana po polsku; `README.md` po angielsku.

Zasady:

- Jeden dokument = jeden temat; linkuj między dokumentami ścieżkami względnymi, np. `[parametry](parameters.md)`.
- Liczby bierz z [`parameters.md`](parameters.md), pojęcia definiuj w [`glossary.md`](glossary.md).
- Założenia i ograniczenia modelu opisuj w [`assumptions.md`](assumptions.md), zamiast ukrywać je w tekście marketingowym.
- Diagramy rysuj w Mermaid (bloki ` ```mermaid `), aby renderowały się na GitHubie bez dodatkowych plików.

## Zasady współpracy

1. Zmiany wprowadzaj na gałęzi tematycznej, np. `docs/nazwa-dokumentu` albo `fix/opis-poprawki`.
2. Otwórz pull request do `main` z opisem: co się zmienia i dlaczego. Powiąż zgłoszenie, jeśli istnieje (np. „Powiązane zgłoszenie: #1”).
3. Commity opisuj w trybie rozkazującym po angielsku, np. `Add docs/overview.md: project overview (PL)`.
4. Nie commituj sekretów. `.env.example` zawiera wyłącznie przykładowe nazwy zmiennych; prawdziwe wartości trzymaj poza repozytorium.
5. Grafiki dodawaj z informacją o źródle i prawach w `NOTICE.md`.

## Zgłoszenia

- Dokumentacja: zgłoszenie #1.
- Eksport parametrów do JSON/CSV: zgłoszenie #2. Eksport powinien korzystać z tabeli w [`parameters.md`](parameters.md) jako źródła prawdy.
- Śledzenie roadmapy: zgłoszenie #3 oraz `ROADMAP.md`.

## Licencja

MIT — patrz `LICENSE`. Prawa do grafik: `NOTICE.md`.
