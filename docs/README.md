# Strona Discovery · Website

Otwórz lokalnie [index.html](index.html) po polsku lub [en.html](en.html) po angielsku. Do czytania, zmiany języka i sprawdzania scenariuszy wystarczą pliki w tym katalogu. JavaScript nie jest wymagany. GitHub pokazuje kod plików HTML w widoku źródłowym. W przeglądarce otwórz plik z pobranej kopii albo gotową stronę Pages po publikacji.

## Szybki podgląd lokalny

Z katalogu głównego projektu wykonaj poniższe polecenie i otwórz w przeglądarce adres `http://127.0.0.1:8000/`. Zatrzymaj serwer klawiszami Ctrl+C.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

## Zmiana treści

Obie wersje to niezależne pliki HTML ze wspólnym arkuszem [site.css](assets/site.css). Zachowaj te same identyfikatory sekcji, poprawne języki, logiczną kolejność nagłówków i teksty zrozumiałe bez ilustracji. Własne pliki dodaj jawnie do listy w [build.py](../tools/build.py). W katalogu zasobów znajdują się lokalne czcionki DM Sans i Fraunces wraz z licencjami. Pliki SVG są dekoracyjne. Znak GitHuba identyfikuje serwis docelowy.

## Kontrole

Pierwsze trzy polecenia wymagają Pythona 3.10 lub nowszego. Uruchom je w głównym katalogu. Budowanie wymaga pustego albo nieistniejącego katalogu `_site`. Poprzedni wynik przenieś lub zachowaj pod inną nazwą.

```sh
python3 tools/check.py
python3 -m unittest discover -s tests -v
python3 tools/build.py
```

Pozostałe testy korzystają z Node.js 22 lub nowszego, npm i zainstalowanego Google Chrome. Pobieranie zależności dotyczy wyłącznie testów. Gdy używasz Chromium, ustaw zmienną `CHROME_BIN` na ścieżkę do programu.

```sh
npm ci --ignore-scripts --no-fund --no-audit
node tests/forms.mjs
SITE_DIR=_site npm test
```

W PowerShell użyj `$env:SITE_DIR = "_site"` przed `npm test`. Samo `npm test` bez tej zmiennej sprawdza katalog źródłowy. Kontrola odsyłaczy sprawdza offline pliki, kotwice, adresy formularzy i powiązania z repozytorium. Nie potwierdza odpowiedzi serwerów ani uprawnień konta. [Ręczny plan testów](ACCESSIBILITY.md) i [publikacja](RELEASE.md) opisują pozostałe kroki.

## English

Open [en.html](en.html) from a local checkout. The site uses relative paths and local assets. No JavaScript or build step is needed to read it. Run the commands above from the project root for offline structure checks, an allowlisted Pages build, form checks and a Chrome accessibility test. Move any previous build aside first. Online GitHub services require separate setup. [Accessibility notes](ACCESSIBILITY.md) explain the scope of testing.
