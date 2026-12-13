# FiMova 1.5 — aktualizacja interfejsu

### Co zmieniono
- Po opanowaniu 25%, 50%, 75% i 100% słówek wybranego zakresu pojawia się osobne okienko z nagrodą; poprawna odpowiedź ma własny, niezmieniony widok. Przycisk **Super! Dalej** zamyka okienko i pokazuje następne pytanie.
- Okienko jest wyświetlane po zakończeniu bieżącego dotknięcia ekranu, aby uniknąć przypadkowego kliknięcia przez ten sam dotyk.
- Usunięto czarną obwódkę fokusu wokół hasła **Brawo! Wszystko umiesz.** bez usuwania widocznego fokusu na przyciskach i polach formularzy.
- Logo, algorytm nauki, zasady nagród i zapisywanie postępów pozostały bez zmian.

### Aktualizacja w istniejącym repozytorium GitHub
1. Zapisz kopię postępów JSON w Opcjach FiMova.
2. Rozpakuj `FiMova-1.5-aktualizacja-interfejsu.zip` i nadpisz jego zawartością odpowiednie pliki w repozytorium. **Nie usuwaj istniejących folderów**.
3. **Nie nadpisuj** plików `data/klasa-1.txt` … `data/klasa-8.txt`; w paczce aktualizacyjnej ich nie ma.
4. Zapisz zmiany w dotychczasowej gałęzi (zwykle `main`). Cloudflare Pages wykona build.
5. W ustawieniach Cloudflare pozostaw `Build command = node tools/build.cjs`, `Build output directory = public`, `Root directory = katalog projektu`.
6. Po sukcesie sprawdź `/wersja.json` (`"wersja": "1.5"`) oraz **Opcje i pomoc**. Jeśli przeglądarka pokazuje starszą wersję, otwórz stronę online i uruchom ją ponownie po aktualizacji service workera.

### Pełna paczka
Pełny projekt zawiera aktualną kopię ośmiu plików klas, w tym 627 fiszek klasy 4 i 569 fiszek klasy 7. Używaj jej do świeżej instalacji. Jeśli modyfikujesz własne słówka, użyj paczki aktualizacyjnej **bez danych**.

### Prywatność
Ta aktualizacja NIE dodaje rejestracji uczniów i nie wysyła danych do bazy. Propozycja techniczna znajduje się w `PLAN-STATYSTYK-SZKOLNYCH.md`.
