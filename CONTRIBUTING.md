# Mitwirken

Danke für dein Interesse an `nachweis`.

## Rückmeldung

- **Fehler und Ideen:** als Issue. Bei einem Fehler: Version (`python -m nachweis --version`), Befehl,
  Ausgabe und was du erwartet hast. Ein kleines Beispielprojekt hilft am meisten.
- **Sicherheitslücken:** nie als Issue, sondern vertraulich, siehe [SECURITY.md](SECURITY.md).

## Pull Requests

Pull Requests legen nur die Pflegenden des Repositorys an. Schlag eine Änderung als Issue vor; wird sie
aufgenommen, setzen wir sie um und nennen das Issue im Pull Request.

## Regeln für Änderungen

Für alle, die hier Änderungen machen – Menschen und KI-Assistenten –, gilt [AGENTS.md](AGENTS.md):

- Neue oder geänderte Anforderungen nur über einen OpenSpec-Vorschlag unter `openspec/changes/`, freigegeben
  als Pull Request, bevor Code entsteht.
- Jede Anforderung hat eine Kennung; Code und Tests verweisen darauf ([Konventionen](docs/konventionen.md)).
- Vor jedem Pull Request grün: `pytest`, `python -m nachweis pruefen`, `python -m nachweis validiere`.
- Dokumentation, Anforderungen, Commits und Pull Requests auf Deutsch.

Wie man die Umgebung aufsetzt, steht in der [README](README.md#entwicklung).

## Lizenz der Beiträge

Beiträge zum Werkzeug stehen unter [Apache-2.0](LICENSE) (Abschnitt 5 der Lizenz), Beiträge zu den Vorlagen
unter `src/nachweis/vorlagen/` unter [CC0-1.0](src/nachweis/vorlagen/LICENSE).
