# Mitwirken

Danke für dein Interesse an `specproof`.

## Issues: willkommen

Fehler und Ideen meldest du als Issue: im Repository unter **Issues** → **New issue**. Zwei Vorlagen fragen ab,
was wir brauchen:

- **Fehler:** Version (`python -m nachweis --version`), Befehl, Ausgabe und was du erwartet hast. Ein kleines
  Beispielprojekt hilft am meisten.
- **Idee:** was du erreichen willst und warum, nicht wie es umgesetzt werden soll.

Ein Issue ist eine Anregung. Einen Anspruch auf Antwort, Umsetzung oder einen Termin gibt es nicht.

**Sicherheitslücken nie als Issue**, sondern vertraulich, siehe [SECURITY.md](SECURITY.md).

## Pull Requests: nur von den Pflegenden

Code, Fehlerbehebungen und Dokumentation ändern nur die eingetragenen Pflegenden des Repositorys; Pull Requests
von außen nehmen wir nicht an. Statt eines Pull Requests schreib ein Issue. Nehmen wir es auf, setzen wir es um
und nennen das Issue im Pull Request.

Für eigene Zwecke forken und ändern darfst du natürlich, im Rahmen der [Lizenz](LICENSE).

## Regeln für die Pflegenden

Für alle, die hier Änderungen machen – Menschen und KI-Assistenten –, gilt [AGENTS.md](AGENTS.md):

- Neue oder geänderte Anforderungen nur über einen OpenSpec-Vorschlag unter `openspec/changes/`, freigegeben
  als Pull Request, bevor Code entsteht.
- Jede Anforderung hat eine Kennung; Code und Tests verweisen darauf ([Konventionen](docs/konventionen.md)).
- Vor jedem Pull Request grün: `pytest`, `python -m nachweis pruefen`, `python -m nachweis validiere`.
- Dokumentation, Anforderungen, Commits und Pull Requests auf Deutsch.

Wie man die Umgebung aufsetzt, steht in der [README](README.md#entwicklung). Abhängigkeiten hält Dependabot
aktuell: einmal pro Woche ein gebündelter Pull Request für Python-Pakete und einer für GitHub Actions.

## Lizenz

Das Werkzeug steht unter [Apache-2.0](LICENSE), die Vorlagen unter `src/nachweis/vorlagen/` unter
[CC0-1.0](src/nachweis/vorlagen/LICENSE) (README, Abschnitt Lizenz).
