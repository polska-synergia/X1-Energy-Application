# X1 Energy — symulacja VPP / elastyczności

Podstawowy symulator godzinowy pracy magazynu X1 Energy dla presetów modułowej konfiguracji. Liczy bilans energii, autokonsumpcję i pojemność elastyczną (rezydualną) według profilu EMS.

> **Status:** symulacja modelu referencyjnego, domyślnie na profilach syntetycznych. Wyniki nie są pomiarami ani prognozą przychodów i wymagają walidacji w pilotażu. Bez wyceny cenowej w tym etapie; źródłem cen kolejnego kroku jest Towarowa Giełda Energii (TGE, <https://tge.pl/>), w szczególności godzinowe ceny Rynku Dnia Następnego (RDN).

## Uruchomienie

```bash
python3 tools/simulate_vpp.py data/configurations/reference.json
python3 tools/simulate_vpp.py data/configurations/community-large.json --hours 8760
python3 tools/simulate_vpp.py data/configurations/pilot-small.json --profile-csv moje-profile.csv
```

Preset jest walidowany przed symulacją (`tools/validate_configuration.py`). Wyniki trafiają do `data/simulation/`: podsumowanie JSON i szereg czasowy CSV. Przykładowe podsumowania dla trzech presetów są w repozytorium; szeregów czasowych nie commitujemy ze względu na rozmiar.

## Założenia

- Horyzont domyślny: rok (8760 godzin).
- Sprawność cyklu: 90% (założenie jawne, konfigurowalne przez `--efficiency`).
- Zakres SoC: 10–95% pojemności rdzenia LFP.
- Profile: syntetyczne PV i zapotrzebowania (`tools/profiles.py`, deterministyczne ziarno), albo CSV użytkownika z kolumnami `pv_kw,demand_kw`.
- Bufor LTO (6 kW / 6 kWh na węzeł) jest rezerwą UPS poza bilansem rynkowym i nie bierze udziału w symulacji godzinowej.
- Brak ładowania z sieci w tym etapie: magazyn ładuje się wyłącznie z nadwyżek PV.

## Logika EMS

### Profil przemysłowy C&I (`industrial_ci`)

Priorytetem jest zabezpieczenie wszystkich urządzeń krytycznych. Warstwa awaryjna SoC slicing (20% pojemności LFP) jest nienaruszalna: symulator nie rozładowuje magazynu poniżej 20% SoC. Pozostała pojemność obsługuje usługi regulacyjne oraz arbitraż i autokonsumpcję (podział 50/30%).

### Profil spółdzielni energetycznej REC/CEC (`energy_community_rec_cec`)

EMS najpierw zabezpiecza autokonsumpcję powyżej ustawowego progu 70%, a dodatkowo pojemność elastyczną (rezydualną) na usługi dodatkowe i dodatkowy przychód członków społeczności. Procentowy podział warstw nie jest stały — symulator raportuje autokonsumpcję i średnią pojemność rezydualną jako wyniki dla konkretnych profili.

## Wyniki

Podsumowanie JSON zawiera m.in.: energię PV i zapotrzebowania, import i eksport sieciowy, energię ładowania i rozładowania, autokonsumpcję [%], próg 70% dla REC/CEC, moc szczytową zapotrzebowania i importu, peak shaving, średnią pojemność rezydualną oraz cykle równoważne. Założenia są zapisane w każdym podsumowaniu.

Przykładowe wyniki roczne na profilach syntetycznych: presety REC/CEC osiągają autokonsumpcję 82,94%, preset reference C&I 95,74%. Peak shaving wynosi 0 kW w obecnej logice, ponieważ szczyt zapotrzebowania przypada przy magazynie na dolnej granicy SoC, a etap ten nie obejmuje ładowania z sieci. Szczegóły: `data/simulation/README.md`.

## Ograniczenia

- Symulator godzinowy nie modeluje dynamiki milisekundowej bufora LTO ani usług częstotliwościowych w czasie rzeczywistym; pokazuje dostępną pojemność i moc, a nie odpowiedź na sygnały sieciowe.
- Wyniki zależą od profili wejściowych i założeń sprawności; profile syntetyczne służą analizie koncepcji, nie prognozie dla konkretnego obiektu.
- Arbitraż cenowy wymaga profilu cen RDN z TGE i weryfikacji warunków wykorzystania danych giełdowych; to kolejny krok po tym etapie.
- Zasady rynku elastyczności i rozliczeń społeczności mogą zmienić priorytety EMS; logika profili pozostaje konfigurowalna.

## Testy

```bash
python3 tools/test_simulate_vpp.py
```

Testy sprawdzają bilans energii, granice SoC, nienaruszalność warstwy awaryjnej C&I oraz raportowanie autokonsumpcji i progu 70% dla REC/CEC.
