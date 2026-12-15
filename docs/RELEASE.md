# Uruchomienie społeczności i strony · Release checklist

## Zanim otworzysz projekt

1. Potwierdź właściciela, wolną nazwę i planowaną gałąź główną. Używamy `kkulka-GIT/Discovery` i `main`. Jeśli je zmieniasz, zaktualizuj adresy w stronach, dokumentacji, testach, konfiguracji zgłoszeń i warunku publikacji. Nie nadpisuj istniejącego repozytorium.
2. Przejrzyj pliki i całą historię Git pod kątem danych prywatnych, sekretów, praw do materiałów, w tym zgody na anonimowy opis przypadku. Sprawdź [licencje](../LICENSE). Pokaż zakres właścicielowi. Po jego akceptacji oznacz warunki jako przyjęte w LICENSE i obu plikach README.
3. Uruchom [kontrole lokalne](README.md) oraz przejrzyj [plan dostępności](ACCESSIBILITY.md). Potwierdź ręcznie, że katalog `_site` zawiera wyłącznie zamierzone materiały. Usługi płatne nie są potrzebne.
4. Jeśli korzystasz z archiwum, rozpakuj je do nowego katalogu. Wariant z historią można odtworzyć poleceniem `git clone --origin archive Discovery.bundle Discovery-Git` w katalogu zawierającym pakiet Git. Następnie przejdź do nowego katalogu Discovery-Git. Źródło lokalne ma nazwę archive, więc nazwa origin pozostaje wolna dla GitHuba. Wariant ze źródłami bez historii wymaga najpierw `git init -b main`, przeglądu plików, dodania ich i pierwszego commitu.
5. Dla zalogowanego właściciela używającego GitHub CLI, tylko przy braku repozytorium i zdalnego adresu origin, poniższe polecenia zakładają **prywatne** repozytorium i przesyłają gałąź. W razie konfliktu nazwy lub historii zatrzymaj się i sprawdź stan. Nie wymuszaj przesłania.

```sh
gh auth status
gh repo create kkulka-GIT/Discovery --private --source=. --remote=origin
git push -u origin main
```

## Zakres wymagający decyzji właściciela

- Osobno potwierdź upublicznienie repozytorium wraz z historią i osobno publikację strony. Bez zgody pozostaw projekt prywatny. Przed zmianą widoczności sprawdź aktywne funkcje, gałąź domyślną i ustawienia kosztów.
- W ustawieniach repozytorium włącz Issues i Discussions. Sprawdź kategorie o identyfikatorach `ideas` i `general`. [GitHub dopasowuje formularz po nazwie kategorii](https://docs.github.com/en/discussions/managing-discussions-for-your-community/creating-discussion-category-forms). Uzgodnij opiekuna i prywatną drogę zgłoszeń, włącz prywatne raportowanie podatności, gdy funkcja jest dostępna.
- Zweryfikuj formularze bez publikowania próbnych treści. Sprawdź oba języki, link do pomysłu, kategorię dyskusji oraz szablon Pull Requestu. Przejrzyj reguły moderacji. Nie uruchamiaj samoczynnego scalania.
- W publicznym repozytorium kontrole działają przy Pull Requestach, po zapisie do main i na ręczne żądanie. Po zmianie widoczności uruchom ręcznie „Discovery checks”. W prywatnym repozytorium zadania są pomijane.

## Pages po zgodzie na stronę

1. Otwórz Settings → Pages i wybierz GitHub Actions jako źródło zgodnie z [instrukcją GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages). Nie wybieraj publikacji z całego katalogu docs.
2. Potwierdź uprawnienia do uruchamiania zadań i ogranicz środowisko github-pages do zatwierdzonej gałęzi. Sprawdź identyfikator zatwierdzonego commitu na main. Otwórz Actions → Publish reviewed site → Run workflow, wybierz main i zaznacz potwierdzenie wyłącznie dla zaakceptowanej wersji. Pole stanowi oświadczenie osoby uruchamiającej. Samo nie weryfikuje tożsamości właściciela.
3. Budowanie ponownie sprawdza dokumentację, odnośniki, strukturę, formularze i dostępność. Uprawnienie do wdrożenia ma wyłącznie osobne zadanie po poprawnym zbudowaniu. Adres odczytaj z wyniku wdrożenia. Sprawdź obie wersje i działanie linków jako odwiedzający.
4. W razie problemu wstrzymaj kolejne publikacje. Po akceptacji można wyłączyć Pages lub przywrócić sprawdzoną wersję w nowym commicie i ponownie uruchomić zatwierdzone wdrożenie. Wyłączenie strony nie wycofa już pobranych kopii.
