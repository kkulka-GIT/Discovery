# Dostępność i testy · Accessibility and tests

Celem projektu jest [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/). Nie potwierdzono pełnej zgodności. Wynik automatyczny opisuje jedynie sprawdzone reguły i warunki.

## Co sprawdza kod

- [Walidator](../tools/check.py) sprawdza m.in. wymagane pliki, nagłówki, języki, odpowiedniki kotwic, cele odnośników, teksty alternatywne i strukturę odkryć.
- [Test przeglądarkowy](../tests/browser.mjs) otwiera stronę z podkatalogu projektu na lokalnym serwerze. Blokuje obce żądania. Sprawdza skok do treści, przejście do katalogu, przełączanie języka, natywne kontrolki, widoczność obrysu fokusu, obrazy i przepełnienie. W emulacji telefonu sprawdza dotyk bez JavaScriptu i dostępne nazwy języków.
- axe-core bada obie wersje przy szerokościach 390 i 1280 pikseli CSS, z rozwiniętymi i zwiniętymi sekcjami. Osobno kontrolujemy układ dla 320, 360, 390, 768, 820, 1024, 1280 i 1440 pikseli przy podstawowej wielkości pisma 100% oraz 200%. To symulacja zmiany tekstu, odrębna od powiększenia całej przeglądarki.

## Plan ręczny przed oceną zgodności

1. **Klawiatura.** Odśwież stronę, naciśnij Tab, a potem Enter. Sprawdź przejście do głównej treści, przejdź w obu kierunkach klawiszami Tab i Shift+Tab. Rozwiń i zwiń opis, pięć etapów i wszystkie trzy przypadki. Fokus powinien pozostać widoczny i nie utknąć.
2. **TalkBack na Androidzie.** Odszukaj nagłówek katalogu, rozwiń historię dwukrotnym dotknięciem i przejdź do eksperymentu. Sprawdź wymowę języka, nazwę odnośnika, stan rozwinięcia i kolejność odczytu. Powtórz w wersji angielskiej.
3. **NVDA na Windows.** Przejdź po regionach, nagłówkach i odnośnikach. Sprawdź, czy grafiki dekoracyjne są pomijane, a przekaz jest kompletny. Przejdź od zgłoszenia pomysłu do odpowiedniego formularza na GitHubie, bez publikacji.
4. **Powiększenie i kontrast.** Na ekranie o szerokości 1280 pikseli ustaw 200% i 400% powiększenia przeglądarki. Zwiększ odstępy w tekście, włącz wymuszone kolory. Sprawdź całą treść, zawijanie i widoczność fokusu. Na telefonie zmień orientację.
5. **Zrozumiałość.** Bez sugerowania odpowiedzi sprawdź, czy osoba odróżnia kontakt, oczekiwanie i potwierdzenie. Stosuj [protokół E-0001](../experiments/0001-service-handoff/README.md).

Zapisz datę, wersję, system i przeglądarkę, technologię wspomagającą, zadanie, oczekiwany i rzeczywisty wynik. Bez danych osobowych. [Zgłoś barierę](https://github.com/kkulka-GIT/Discovery/issues/new?template=barrier.yml).

## English

WCAG 2.2 AA is a target. Automated checks cover a subset of rules, navigation and reflow in Chromium. Real TalkBack and NVDA use, browser zoom, text spacing, user comprehension and GitHub handoff require separate checks. No full conformance claim is made.
