# FiMova 1.4 - weryfikacja podziału danych

Przygotowano na podstawie ostatniego dostarczonego kompletu FiMova
`FiMova-klasy-1-8-iWonder2-KOMPLET.txt` (1254 fiszki). Każdy wiersz
przeniesiono bez zmian do jednego z ośmiu plików `data/klasa-N.txt`.

## Kontrola danych

| Klasa | Fiszki | Rozdziały |
| --- | ---: | ---: |
| 1 | 50 | 5 |
| 2 | 466 | 9 |
| 3 | 50 | 5 |
| 4 | 488 | 7 |
| 5 | 50 | 5 |
| 6 | 50 | 5 |
| 7 | 50 | 5 |
| 8 | 50 | 5 |
| **Razem** | **1254** | **46** |

Porównanie obiektów fiszek uzyskanych z oryginalnego połączonego TXT i ze
wszystkich ośmiu plików wykazało całkowitą zgodność, w tym identyczne
identyfikatory `id`, kolejność, tłumaczenia, alternatywy i rozdziały.
W bazie jest 1254 unikalnych identyfikatorów.

## Co sprawdzić przy kolejnych zmianach

- `node tools/build.cjs` wczytuje osiem plików i generuje `public/vocabulary.js`.
- `npm test` sprawdza poprawność struktury danych, budowy strony, cache offline,
  oraz stabilności eksportu i importu wyników.
- `python tests/browser_test.py` sprawdza w izolowanym Chromium osiem klas,
  rozdziały, pierwsze pytanie i pojedyncze dotknięcie przycisku „Sprawdź”.
- Test dodatkowy: zmiana zawartości tylko `data/klasa-2.txt` powinna zmienić
  identyfikator wydania i liczbę fiszek klasy 2, ale nie innych klas.
- Błędne oznaczenie klasy (np. `;3;` w `data/klasa-2.txt`) musi przerwać build.

Nie wykonywano rzeczywistej publikacji na Twoim GitHubie ani Cloudflare.
Nie testowano na fizycznym telefonie (testy przeglądarkowe są symulowane).
