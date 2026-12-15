# Universal AI Business Onboarding

D-0001 · Hipoteza · [English](README.en.md) · [Katalog](../README.md)

## Problem

Wyszukanie usługi, wysłanie prośby i jej potwierdzenie to trzy różne zdarzenia. Osobisty asystent może znać odpowiedź na pytanie o usługę i nadal nie mieć drogi, by z niej skorzystać. Sam usługodawca może nie wiedzieć, jakie informacje i działania warto udostępnić.

## Przypadek użycia

Osoba słabowidząca korzystająca z osobistego asystenta AI chciała zamówić taksówkę. Asystent znalazł przewoźnika, zaplanował podróż, oszacował cenę i znalazł numer telefonu. Na tym się zatrzymał. Nie mógł samodzielnie zamówić pojazdu.

To [pojedyncza relacja](../../research/0001-taxi.md). Nie wiemy, czy ograniczenie wynikało z kanałów firmy, możliwości asystenta, braku uprawnień czy kilku czynników. Nie przypisujemy winy przewoźnikowi.

## Propozycje

„Podaj adres swojej strony internetowej, a pomogę Ci odkryć, co sztuczna inteligencja może zrobić dla Twojej działalności”.

Tak mógłby zacząć **agent pomagający usługodawcy**. Właściciel wybiera udostępniane czynności. **Osobisty asystent klienta** korzystałby z potwierdzonych informacji w granicach udzielonej mu zgody. To dwie odrębne role.

### Proponowany przebieg

1. Uzgodnić zakres, przejrzeć publiczne informacje wskazane przez firmę, rozpoznać branżę, usługi, kanały kontaktu i bariery dostępności. Oddzielić cytowane informacje od przypuszczeń i zapisać źródło oraz datę.
2. Rozmawiać z uprawnioną osobą głosowo lub tekstowo. Zapytać, czego brakuje, jak zmieniają się ceny, kto potwierdza zlecenie i jak można je odwołać. Umożliwić poprawki bez nagrywania głosu.
3. Przygotować do akceptacji kartę usługi. Rozróżnić informacje, niewiążącą prośbę i potwierdzoną czynność. Dla każdej wskazać wymagane minimum danych, zgodę, kanał, wiarygodny sygnał powodzenia, termin ważności i drogę pomocy.
4. Zaproponować najprostszy użyteczny wariant. Może wystarczyć czytelny opis, dostępny kontakt lub formularz. Dane strukturalne, np. JSON lub JSON-LD, pomagają opisać ofertę. Jeżeli firma ma udokumentowaną możliwość działania, można rozważyć API lub adapter MCP. Sam opis danych nie daje uprawnienia do złożenia zamówienia.
5. Wygenerować prototyp wyłącznie w uzgodnionym zakresie. Na danych fikcyjnych przetestować powodzenie, odmowę, wycofanie zgody, nieaktualną cenę, powtórzenie i brak odpowiedzi. Przy nieznanym wyniku sprawdzić stan albo przekazać sprawę człowiekowi.
6. Zatwierdzić z firmą dostęp, minimalne uprawnienia, wyłączenie i cofnięcie wdrożenia. Przed wiążącą czynnością pokazać klientowi warunki i uzyskać jednoznaczne potwierdzenie. Dopiero po odpowiedzi firmy przekazać faktyczny wynik.
7. Ustalić opiekuna i termin ponownego potwierdzenia informacji. Po zmianie oferty, rozbieżności lub upływie terminu oznaczyć dane jako niepewne, wstrzymać zależne czynności i poprosić o weryfikację.

### Ta sama metoda, różne branże

- **Taksówka.** Numer dyspozytorni, prośba o kurs i potwierdzenie przez dyspozytora mają inne znaczenie.
- **Gabinet psychoterapii.** Można opisać zasady pierwszego kontaktu bez pytania o powód wizyty lub historię zdrowia.
- **Lokalny sklep spożywczy.** Katalog produktów nie przesądza o dostępności na półce ani o rezerwacji.
- **Warsztat samochodowy.** Przyjęcie pytania o wycenę nie oznacza zgody klienta na naprawę.
- **Salon fryzjerski.** Wyświetlony termin może zniknąć przed potwierdzeniem zapisu.
- **Instytucja publiczna.** Instrukcja załatwienia sprawy, wysłany wniosek i urzędowe poświadczenie to odrębne etapy.

## Ograniczenia

To koncepcja zależna od realnych kanałów i zgód. Firma może działać tylko telefonicznie, nie mieć API lub odmówić integracji. Wtedy należy powiedzieć, gdzie kończy się możliwość pomocy, i zaproponować dostępny kontakt z człowiekiem. Nie wolno omijać wymagań usługi ani udawać potwierdzenia. Żaden model, dostawca ani protokół nie jest wymagany. Nie działa automatyczne monitorowanie ani operator zamówień.

## Otwarte pytania

- Jak sprawdzić, czy rozmówca ma prawo zatwierdzić opis lub udzielić dostępu?
- Jak uzgodnić potwierdzenie i anulowanie przy braku cyfrowego kanału?
- Co asystent powinien odczytać przed wyrażeniem zgody, a co dopiero na życzenie?
- Jak wycofać nieaktualny opis ze wszystkich używających go miejsc?
- Czy sam dostępny formularz rozwiąże większość problemu w danej firmie?

## Weryfikacja

**Hipoteza.** Rozmowa z usługodawcą po analizie strony zwiększy liczbę poprawnie opisanych warunków skorzystania z usługi, bez przypisywania firmie nieistniejących działań.

**Plan próby.** Dla fikcyjnego przewoźnika i salonu przygotować oddzielną stronę oraz zatwierdzony klucz odpowiedzi. Niezależnie ocenić opis uzyskany z samej strony i po rozmowie. Porównać pięć pól dla każdej firmy — kanał, minimalne dane, znaczenie odpowiedzi, możliwość rezygnacji i ważność informacji. Braki oznaczać „nie wiadomo”. Pola ocenia druga osoba według zamrożonego klucza.

Warunkiem przejścia do szerszej próby jest więcej trafnych pól w obu przypadkach i zero obietnic czynności, których firma nie potwierdziła. Brak poprawy w jednej branży wymaga zmiany hipotezy lub metody. Próba nie została wykonana.

[E-0001](../../experiments/0001-service-handoff/README.md) sprawdza osobno zrozumiałość komunikatów dla klienta. [Prototyp strony](../../prototypes/README.md) pozwala odczytać przykłady. Nie weryfikuje to skuteczności agenta.

## Historia

- 2026-12-15 — Udokumentowano relację o zamawianiu taksówki i hipotezę. Rozdzielono role klienta i usługodawcy. Przygotowano trzy scenariusze do odrębnej próby E-0001.
