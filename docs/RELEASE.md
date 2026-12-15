# Uruchomienie społeczności i strony · Release checklist

## Zakres pierwszej publikacji

15 grudnia 2026 r. właściciel zatwierdził udostępnienie repozytorium wraz z historią, anonimowej historii D-0001, otwarcie Discussions i publikację dwujęzycznej strony przez GitHub Pages. Zatwierdzone [licencje](../LICENSE) obejmują MIT dla kodu oraz CC BY 4.0 dla treści i autorskich ilustracji. Czcionki zachowują własne warunki. Zgoda nie obejmuje płatnych usług, automatycznego scalania ani cyklicznych zadań AI.

Decyzja o publikacji i wykonane wdrożenie to dwa różne etapy. Stan sprawdzaj w ustawieniach repozytorium i w wyniku zadania Pages.

## Kontrole przed udostępnieniem

- Potwierdź właściciela, repozytorium i gałąź główną. Używamy `kkulka-GIT/Discovery` i `main`. Jeśli je zmieniasz, zaktualizuj adresy w stronach, dokumentacji, testach, konfiguracji zgłoszeń i warunku publikacji.
- Przejrzyj pliki i historię Git pod kątem danych prywatnych, sekretów i praw do materiałów. Upewnij się, że nie doszły treści spoza zatwierdzonego zakresu.
- Uruchom [kontrole lokalne](README.md) oraz przejrzyj [plan dostępności](ACCESSIBILITY.md). Potwierdź, że katalog `_site` zawiera wyłącznie zamierzone materiały.
- Przed zmianą widoczności sprawdź aktywne funkcje, gałąź domyślną i ustawienia kosztów.
- W ustawieniach repozytorium włącz Issues i Discussions. Sprawdź kategorie o identyfikatorach `ideas` i `general`. [GitHub dopasowuje formularz po nazwie kategorii](https://docs.github.com/en/discussions/managing-discussions-for-your-community/creating-discussion-category-forms). Uzgodnij opiekuna i prywatną drogę zgłoszeń, włącz prywatne raportowanie podatności, gdy funkcja jest dostępna.
- Zweryfikuj formularze bez publikowania próbnych treści. Sprawdź oba języki, link do pomysłu, kategorię dyskusji oraz szablon Pull Requestu. Przejrzyj reguły moderacji. Nie uruchamiaj samoczynnego scalania.
- W publicznym repozytorium kontrole działają przy Pull Requestach, po zapisie do main i na ręczne żądanie. Po zmianie widoczności uruchom ręcznie „Discovery checks”. W prywatnym repozytorium zadania są pomijane.

## Pages po zgodzie na stronę

1. Otwórz Settings → Pages i wybierz GitHub Actions jako źródło zgodnie z [instrukcją GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages). Nie wybieraj publikacji z całego katalogu docs.
2. Potwierdź uprawnienia do uruchamiania zadań i ogranicz środowisko github-pages do zatwierdzonej gałęzi. Sprawdź identyfikator zatwierdzonego commitu na main. Otwórz Actions → Publish reviewed site → Run workflow, wybierz main i zaznacz potwierdzenie wyłącznie dla zaakceptowanej wersji. Pole stanowi oświadczenie osoby uruchamiającej. Samo nie weryfikuje tożsamości właściciela.
3. Budowanie ponownie sprawdza dokumentację, odnośniki, strukturę, formularze i dostępność. Uprawnienie do wdrożenia ma wyłącznie osobne zadanie po poprawnym zbudowaniu. Adres odczytaj z wyniku wdrożenia. Sprawdź obie wersje i działanie linków jako odwiedzający.
4. W razie problemu wstrzymaj kolejne publikacje. Po akceptacji można wyłączyć Pages lub przywrócić sprawdzoną wersję w nowym commicie i ponownie uruchomić zatwierdzone wdrożenie. Wyłączenie strony nie wycofa już pobranych kopii.
