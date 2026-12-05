# FiMova 1.3 — sprawdzenia i ograniczenia

## Baza i zgodność

Zestaw oparto na istniejących danych FiMova i autorskich przykładach dla klas 1–3:

| Klasa | Fiszki | Rozdziały | Pochodzenie |
|---|---:|---:|---|
| 1 | 50 | 5 | Nowe autorskie przykłady |
| 2 | 50 | 5 | Nowe autorskie przykłady |
| 3 | 50 | 5 | Nowe autorskie przykłady |
| 4 | 488 | 7 | Wcześniejszy autorski podział tematyczny wg *#English 1*, **nie oficjalny Word List** |
| 5 | 50 | 5 | Poprzedni zestaw demonstracyjny FiMova, bez zmian |
| 6 | 50 | 5 | Poprzedni zestaw demonstracyjny FiMova, bez zmian |
| 7 | 50 | 5 | Poprzedni zestaw demonstracyjny FiMova, bez zmian |
| 8 | 50 | 5 | Poprzedni zestaw demonstracyjny FiMova, bez zmian |

**Łącznie: 838 fiszek w 42 rozdziałach.**

Bezpośrednie porównanie wierszy danych potwierdza zgodność zawartości klasy 4 (488/488) z `FiMova-English1-klasa4-moduly.txt` oraz wszystkich wierszy klas 5–8 (200/200) z oryginalnym `FiMova-slowka.txt`.

## Testy automatyczne

- `node tools/build.cjs` — generuje 838 fiszek / 8 klas / 42 rozdziały.
- `npm test` — 78 testów Node, wszystkie zakończone powodzeniem.
- `python tests/browser_test.py` — sprawdza klasę i rozdziały 1–8 oraz poprawne działanie pojedynczego tapnięcia w symulacji Chromium.
- `python tests/mobile_milestones_test.py` — 11 testów nagród i dotyku (na 10-fiszkowym rozdziale klasy 1).
- `python tests/compact_milestones_test.py` — sprawdza nagrody i widoczność przycisku na trzech rozmiarach małego ekranu.
- `python tests/focus_frame_test.py` — sprawdza brak obramowania nagłówka i zachowanie fokusu pola odpowiedzi.

Przeglądarka testowa Chromium działa w środowisku izolowanym; nie sprawdzano rzeczywistej klawiatury Androida/iPhone'a, kont użytkowników ani produkcyjnego wdrożenia Cloudflare.

## Utrzymanie postępów

- Zachowano `fimova:1:` i schemat zapisów; kopie JSON nadal się wczytują.
- Wyniki klas 5–8 zachowują zgodne identyfikatory.
- Wymiana demonstracyjnego materiału klasy 4 na 488 fiszek może spowodować, że część wcześniejszych wyników klasy 4 nie odnajdzie odpowiadających im identyfikatorów (to spodziewana konsekwencja zmiany materiału).
- Przed wdrożeniem warto wykonać eksport JSON w Opcjach.
