# Jak dołączyć do Discovery · Contributing

## Wystarczy jedno zdanie

„Chcę kupić bilet, ale po zapłacie nie wiem, czy go mam”. Takie zdanie może wystarczyć do rozpoczęcia pracy. Możesz pisać po polsku lub angielsku. Nie trzeba szukać podobnych zgłoszeń, znać terminologii ani proponować rozwiązania.

1. Pomiń nazwiska, telefony, adresy, stan zdrowia i prywatne rozmowy. Opisz sytuację własnymi słowami. Zgłoszenie będzie publiczne. W sprawach poufnych przeczytaj [SECURITY.md](SECURITY.md).
2. Wybierz [przeszkodę](https://github.com/kkulka-GIT/Discovery/issues/new?template=problem.yml), [pomysł](https://github.com/kkulka-GIT/Discovery/issues/new?template=idea.yml), [błąd lub barierę dostępności](https://github.com/kkulka-GIT/Discovery/issues/new?template=barrier.yml), [eksperyment](https://github.com/kkulka-GIT/Discovery/issues/new?template=experiment.yml) albo [rozwinięcie lub implementację](https://github.com/kkulka-GIT/Discovery/issues/new?template=implementation.yml). Możesz też dopisać komentarz do istniejącej sprawy.
3. Na luźne rozmowy przeznaczone są [Discussions](https://github.com/kkulka-GIT/Discovery/discussions). Wybierz Ideas dla pomysłu albo General dla pytania. Gdy pojawi się konkretne zadanie, załóż Issue i połącz oba wątki odnośnikami.

Do pisania na GitHubie potrzebujesz konta. Gdy interfejs jest barierą, skorzystaj z [karty pomysłu](research/idea-card.md). Możesz podyktować treść komuś zaufanemu i zatwierdzić jej brzmienie przed publikacją. Bez konta i bez pośrednika możesz korzystać z pobranych materiałów. Projekt nie prowadzi odrębnej skrzynki zgłoszeń.

## Gdy opiekujesz się zgłoszeniem

Podziękuj za opis, nazwij czynność i przeszkodę, zapytaj o oczekiwany efekt. Nie żądaj diagnozy ani nagrania. Jeśli jest podobny wątek, połącz oba linkiem i zachowaj nowe okoliczności. Zaproponuj najmniejszy test. Przy zamknięciu opisz decyzję i co mogłoby ją zmienić.

## Gdy chcesz zmienić pliki

1. Przeczytaj [manifest](MANIFESTO.md), [zasady zachowania](CODE_OF_CONDUCT.md) i [podział licencji](LICENSE). Przesyłaj tylko materiały, które wolno Ci udostępnić na odpowiednich warunkach.
2. Pracuj na osobnej gałęzi lub w swoim forku. Dla nowego tematu skopiuj [wzór odkrycia](discoveries/_template/README.md). Nowe wdrożenie istniejącego pomysłu może mieć własny katalog w [prototypes](prototypes/README.md).
3. Zostaw datowaną historię zmian i odsyłacze do dowodów. Przy zmianie ważnych treści zaktualizuj oba języki albo poproś o pomoc w tłumaczeniu.
4. Uruchom [kontrole](docs/README.md) stosowne do zmiany. Jeśli nie możesz, napisz, co pozostało do sprawdzenia. Otwórz Pull Request i podaj udział AI. Człowiek sprawdza dowody i podejmuje decyzję o scaleniu.

## English

Start with one sentence about a task and the obstacle. Choose a bilingual Issue form above or join Discussions. No code, diagnosis or proposed solution is required. Leave out private data. A trusted person can post your [offline card](research/idea-card.md) after you approve its wording.

For file changes, use a branch or fork. Copy the discovery template when needed, update the evidence and both languages, then open a Pull Request. Explain checks, remaining gaps and AI assistance. Share only material you can license under the [project terms](LICENSE). A human reviews and merges. Moderators should acknowledge the task, preserve distinct experiences when linking related reports and explain decisions.
