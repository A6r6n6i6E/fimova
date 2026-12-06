# FiMova 1.4 - osobne pliki slownictwa dla klas 1-8

## Najważniejsza zmiana

**Każda klasa ma własny plik w folderze `data/`:**

```text
data/
    klasa-1.txt
    klasa-2.txt
    klasa-3.txt
    klasa-4.txt
    klasa-5.txt
    klasa-6.txt
    klasa-7.txt
    klasa-8.txt
```

Wersja 1.4 NIE potrzebuje już starego `data/slowka.txt`.
Po zmianie np. `data/klasa-2.txt` i zapisaniu commita Cloudflare uruchamia skrypt
`node tools/build.cjs`, który wczytuje wszystkie osiem plików i tworzy jeden spójny
pakiet fiszek do trybu online i offline. W przeglądarce klasa i rozdział
są wybierane jak dotychczas. Nie trzeba zmieniać kodu przy kolejnych zmianach słówek.

## Zawartość przygotowanego wydania

| Klasa | Fiszki | Rozdziały | Pochodzenie |
| --- | ---: | ---: | --- |
| 1 | 50 | 5 | demonstracyjne |
| 2 | 466 | 9 | przygotowane na podstawie oficjalnego słowniczka *iWonder 2* przesłanego przez użytkownika; materiał obejmuje również dodatkowe sekcje i pełne zwroty |
| 3 | 50 | 5 | demonstracyjne |
| 4 | 488 | 7 | autorskie zestawy tematyczne inspirowane *#English 1*, **nie oficjalny pełny Word List** |
| 5 | 50 | 5 | demonstracyjne |
| 6 | 50 | 5 | demonstracyjne |
| 7 | 50 | 5 | demonstracyjne |
| 8 | 50 | 5 | demonstracyjne |
| **Razem** | **1254** | **46** | |

Samo rozbicie plików nie zmieniło ani jednego wpisu, jego przypisania do
rozdziału ani identyfikatora. Wyniki nauki w tej samej przeglądarce pozostają
kompatybilne z poprzednimi wersjami FiMova. Ze względów bezpieczeństwa przed
aktualizacją pobierz kopię JSON przez **Opcje → Zapisz postępy**.

## Jak poprawić materiał jednej klasy

1. Otwórz odpowiedni plik, np. `data/klasa-2.txt`, w repozytorium GitHub.
2. Dodaj/zmień/usuń wiersze WYŁĄCZNIE dla tej klasy.
3. Zapisz commit na gałęzi produkcyjnej, np. `main`.
4. Poczekaj na udaną publikację w Cloudflare Pages.
5. Odśwież FiMova; kontrolny adres `https://TWOJA-DOMENA/wersja.json`
   pokaże numer wersji, ilości fiszek i źródłowy plik dla każdej klasy.

Nie podmieniaj `public/vocabulary.js` - to plik automatycznie generowany
podczas budowania. Stary `data/slowka.txt` po aktualizacji nie jest używany
i można go usunąć z repozytorium, aby nie wprowadzał w błąd.

## Format pojedynczego wiersza w każdym pliku

```text
polskie hasło;angielska odpowiedź | inna poprawna odpowiedź;klasa;rozdział
jabłko;apple;2;4. A Taste of Food
uczyć się;learn | study;3;2. Szkoła
```

- Kodowanie: UTF-8, jeden wpis na wiersz.
- Angielskie warianty można rozdzielać `|`.
- Ostatnie dwie kolumny są obowiązkowe. Numer klasy musi odpowiadać nazwie pliku.
- Linie zaczynające się od `#` to komentarze.
- Jeśli choć jeden plik zawiera błąd albo wpis z niewłaściwej klasy, budowanie
  zakończy się komunikatem wskazującym konkretny plik (zamiast publikować
  niepełną bazę).
- Powtórzenia tej samej fiszki wewnątrz pliku są scalane przez parser.

## Wgranie projektu na GitHub i Cloudflare

**Wybierz JEDEN z dwóch sposobów:**

- **Aktualizacja istniejącej FiMova:** użyj paczki `FiMova-1.4-aktualizacja-klasy-osobno.zip`.
  Jej zawartość wgraj do katalogu repozytorium, w którym są foldery `data`,
  `public` i `tools`. Podmień dostarczone pliki. **Nie usuwaj pozostałych plików.**
  Stary `data/slowka.txt` można później skasować, lecz skrypt już go ignoruje.
- **Pełna instalacja:** użyj paczki `FiMova-1.4-pelny-projekt.zip`.
  Wypakuj i wgraj zawartość do głównego katalogu projektu. W paczce jest komplet
  plików źródłowych, osiem plików TXT i wygenerowany `public/`.

Ustawienia Cloudflare Pages pozostają bez zmian:

```text
Build command:           node tools/build.cjs
Build output directory:  public
Root directory:          katalog zawierający data/, tools/ i public/
Production branch:       dotychczasowa, np. main
```

**Uwaga:** gdy w Cloudflare `Root directory` jest ustawiony na podfolder (np.
`slowko-start`), wgraj nową zawartość WŁAŚNIE do tego podfolderu.
Nie musisz tworzyć nowego projektu Cloudflare.

## Inne funkcje bez zmian

- Klasy 1–8, wybór rozdziału, duże litery dla dzieci.
- Losowe powtórki po błędnej odpowiedzi, zaliczanie po poprawnej.
- Dotykowe sprawdzanie odpowiedzi jednym kliknięciem.
- Nagrody na pasku postępu: 25%, 50%, 75%, 100%.
- Brak żółtej ramki wokół polskiego słówka.
- Offline, eksport/import postępów JSON, import TXT lokalny dla danego urządzenia.
- Dotychczasowe logo bez zmian.

**Ważne:** opcja „Dodaj plik TXT” wewnątrz aplikacji nadal importuje fiszki
lokalnie do pamięci konkretnej przeglądarki. Aby zmienić wspólny materiał
dla wszystkich uczniów, edytuj odpowiedni plik `data/klasa-N.txt` na GitHubie.
