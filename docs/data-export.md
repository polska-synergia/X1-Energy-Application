# X1 Energy — eksport parametrów (JSON/CSV)

Parametry modelu referencyjnego X1 Energy są dostępne w formatach maszynowych do dalszej analizy i integracji, np. VPP:

- [`../data/parameters.json`](../data/parameters.json) — parametry podstawowe i pochodne wraz ze statusem modelu,
- [`../data/parameters.csv`](../data/parameters.csv) — ta sama treść w formie tabeli (`parameter,symbol,value,unit,notes`).

> **Status:** parametry opisują koncepcję i model referencyjny, a nie wdrożoną instalację. Nie są wynikami pomiarów i wymagają walidacji w pilotażu.

## Źródło prawdy

Źródłem prawdy dla liczb jest [`parameters.md`](parameters.md). Pliki w `data/` są jego maszynowym odzwierciedleniem:

1. Zmień parametr najpierw w `docs/parameters.md`.
2. Zaktualizuj `data/parameters.json`.
3. Wygeneruj CSV ponownie:

   ```bash
   python3 tools/export_parameters.py
   ```

Skrypt `tools/export_parameters.py` generuje `data/parameters.csv` z JSON-a i sprawdza spójność pojemności węzłów z pojemnością BESS. Nie edytuj CSV ręcznie.

## Zawartość eksportu

Parametry podstawowe: moc PV (1,37 MWp), pojemność BESS (5,34 MWh), liczba węzłów (20), węzeł Dual-Core 135 kW / 267 kWh (rdzeń LFP 135 kW / 261 kWh, bufor LTO 6 kW / 6 kWh), SoC slicing profilu przemysłowego C&I 20/50/30%, próg autokonsumpcji REC/CEC 70% oraz autokonsumpcja 71% jako założenie modelu. Podział pojemności użytecznej zależy od profilu EMS: w C&I priorytetem jest zabezpieczenie urządzeń krytycznych, a w REC/CEC autokonsumpcja powyżej 70% i pojemność rezydualna na usługi dodatkowe. Parametry pochodne: stosunek pojemności do mocy PV (ok. 3,9 MWh/MWp), orientacyjny czas ładowania pełną mocą PV (ok. 3,9 h) i udział jednego węzła (5%).

Autokonsumpcja 71% jest założeniem modelu; jej odniesienie do art. 38a ustawy o odnawialnych źródłach energii wymaga potwierdzenia dla konkretnego wdrożenia.
