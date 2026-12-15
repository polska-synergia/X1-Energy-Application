# Wyniki symulacji VPP / elastyczności

Przykładowe wyniki rocznej symulacji (8760 godzin) dla trzech presetów konfiguracji, wygenerowane przez `tools/simulate_vpp.py` na profilach syntetycznych.

> **Status:** symulacja modelu referencyjnego na profilach syntetycznych, sprawność 90% i SoC 10–95% jako jawne założenia. Wyniki nie są pomiarami ani prognozą przychodów i wymagają walidacji w pilotażu. Bez wyceny cenowej; źródłem cen kolejnego kroku jest TGE (rynek dnia następnego, RDN).

| Preset | Profil EMS | Autokonsumpcja | Import z sieci | Eksport do sieci | Średnia pojemność rezydualna | Cykle równoważne |
|---|---|---:|---:|---:|---:|---:|
| `pilot-small` (5 węzłów) | REC/CEC | 82,94% | 184 MWh | 87 MWh | 393 kWh | 135,8 |
| `reference` (20 węzłów) | C&I | 95,74% | 1 597 MWh | 87 MWh | 720 kWh | 92,0 |
| `community-large` (30 węzłów) | REC/CEC | 82,94% | 1 102 MWh | 519 MWh | 2 355 kWh | 135,8 |

Presety REC/CEC przekraczają próg autokonsumpcji 70% na profilach syntetycznych. Peak shaving w tej logice EMS wynosi 0 kW, ponieważ szczyt zapotrzebowania przypada przy magazynie na dolnej granicy SoC, a etap ten nie obejmuje ładowania z sieci.

Pliki `*-summary.json` zawierają pełne podsumowania wraz z założeniami. Szeregi czasowe CSV generuje symulator lokalnie:

```bash
python3 tools/simulate_vpp.py data/configurations/reference.json
```

Nie commitujemy szeregów czasowych do repozytorium ze względu na rozmiar; podsumowania są odtwarzalne deterministycznie z presetów i profili syntetycznych.
