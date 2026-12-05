# FiMova 1.3 — nauka słówek dla klas 1–8

## Co jest w środku?

- **838 fiszek** w `data/slowka.txt`, podzielonych na **8 klas i 42 rozdziały**.
- Klasy **1–3**: po 50 autorskich, **demonstracyjnych** fiszek (5 rozdziałów po 10 słówek).
- Klasa **4**: **488 autorskich fiszek** w **7 działach** (Starter + 6 modułów) inspirowanych zakresem tematycznym podręcznika *#English 1* Jenny Dooley, Express Publishing. **To nie jest oficjalna lista Word List** ani dosłowna transkrypcja podręcznika.
- Klasy **5–8**: po 50 dotychczasowych fiszek demonstracyjnych na klasę; ich tekst i przypisania pozostają bez zmian.
- Wybór klasy **1–8** i rozdziału na dole ekranu, powtórki błędnych odpowiedzi, pasek nagród i mobilna obsługa przycisku „Sprawdź”.
- Oryginalny wygląd logo FiMova, bez zmian względem wersji 1.2.1.

## Aktualizacja obecnej FiMova na GitHub + Cloudflare Pages

1. W menu FiMova wybierz **Opcje → Zapisz postępy** i zachowaj kopię JSON.
2. Rozpakuj projekt i skopiuj jego **zawartość** do katalogu repozytorium wskazanego przez Cloudflare w **Root directory**. Jeśli projekt już działał, nie zmieniaj tego ustawienia.
3. Upewnij się, że plik `data/slowka.txt` został zastąpiony kompletną nową bazą.
4. Zapisz commit i wypchnij na gałąź produkcyjną połączoną z Cloudflare (np. `main`).
5. W ustawieniach Cloudflare Pages pozostaw: `Build command = node tools/build.cjs`, `Build output directory = public`.
6. Po udanym wdrożeniu sprawdź adres `/wersja.json`: oczekiwane `wersja = 1.3`, `liczbaFiszek = 838`, `liczbaKlas = 8`, `liczbaRozdzialow = 42`.
7. Otwórz ponownie aplikację. W **Opcjach** powinno być `FiMova 1.3`.

**Uwaga:** Sama podmiana TXT w wersji 1.2.1 nie wystarczy — poprzedni kod akceptuje tylko klasy 4–8. Zaktualizuj projekt albo zastosuj paczkę łatki z `public/core.js` i `tools/index.template.html`.

## Format bazy

Każda fiszka w osobnym wierszu, kodowanie UTF-8:

```
polskie hasło;angielska odpowiedź | alternatywa;klasa;rozdział
jabłko;apple;2;2. Jedzenie
kot;cat;1;4. Zwierzęta
```

Wybór klasy domyślnie pozostaje na 4, aby zachować ustawienia dotychczasowych użytkowników. Wyniki klas 5–8 są kompatybilne z poprzednią bazą. Podmiana klas 4 może zmienić identyfikatory części słówek i ich stare postępy, więc kopia JSON jest zalecana.

Wbudowane nagrody opierają się na procencie opanowania aktualnie wybranego zakresu (25%, 50%, 75%, 100%). Postępy są przechowywane lokalnie w przeglądarce; nie ma kont użytkowników ani synchronizacji urządzeń.

## Testowanie

```bash
node tools/build.cjs
npm test
```

Plik `fimova-demo.html` otwiera się lokalnie na komputerze jako samodzielny podgląd.
