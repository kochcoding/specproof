# Design

## Context

Testergebnisse kommen als JUnit-XML. Jeder Testfall hat einen Namen (`name`) und eine Gruppe
(`classname`): bei pytest das Modul (`tests.modul_a.test_a`), bei GoogleTest die Testgruppe (`Zaehler`),
bei JUnit die Klasse. Ein Verweis im Code nennt den Test über den Namensteil seiner Kennung:
`[utest~test_alarm~1->req~alarm~1]`. Heute ordnet das Werkzeug nur über den Namen zu und bricht ab,
sobald ein Name in zwei Gruppen vorkommt, ob ein Verweis darauf zielt oder nicht.

Probe vom 05.12.2026 mit OpenFastTrace 4.12.1: Ein Namensteil mit Punkt wird gelesen
(`[utest~Zaehler.ZaehltHoch~1->req~zaehler~1]` ergibt die Kennung `utest~Zaehler.ZaehltHoch~1`). Ein
Schrägstrich ist in Kennungen nicht vorgesehen.

GoogleTest benennt parametrisierte Tests `Instanz/Gruppe.Test/Variante`, etwa
`InstantiationName/FooTest.DoesBlah/0`; die Variante ist eine Nummer oder ein vom Projekt vergebener Name.
Typisierte Tests tragen die Typnummer an der Gruppe: `FooTest/0`, `Prefix/FooTest/0`.

## Goals / Non-Goals

**Goals:**
- Ein Projekt mit beliebig vielen gleichnamigen Tests läuft durch, solange seine Verweise eindeutig sind.
- Ein mehrdeutiger Verweis zählt nie als bestanden und ist in der Matrix sichtbar.
- Ein Entwurfsvermerk nennt, was ihn verursacht.
- Ein Beispiel zeigt den ganzen Ablauf und belegt, dass die Anleitung funktioniert.

**Non-Goals:**
- Freitext-Testnamen (etwa „alarm > löst aus“) automatisch in Kennungen übersetzen.
- Eine eigene Gruppensyntax für verschachtelte Gruppen.

## Decisions

**Zuordnung: Name oder `Gruppe.Name`.** Für den Namensteil `N` eines Verweises gilt:
1. Gibt es Testfälle, deren Gruppe und Name zusammen `N` ergeben (`Gruppe.Name`), zählen diese.
2. Sonst zählen die Testfälle mit dem Namen `N`.
3. Liegen die gefundenen Testfälle in genau einer Gruppe, ist der Beleg ihr schlechtestes Ergebnis.
4. Liegen sie in mehreren Gruppen, ist der Beleg „mehrdeutig“ und nennt die Gruppen; die Anforderung ist
   „nicht geprüft“.
5. Gibt es keinen, bleibt es bei „kein Ergebnis“.

Verglichen wird mit der Gruppe ohne Variantenteile (siehe unten), damit `FooTest.DoesBlah` den Test in
`Inst/FooTest` findet. Verworfen: die Gruppe immer verlangen – das bricht jeden bestehenden
Verweis und ist bei pytest lang (`tests.modul_a.test_a.test_init`). Verworfen: bei Mehrdeutigkeit den
ersten Treffer nehmen – dann könnte ein fremder Test eine Anforderung belegen.

**Einlesen ohne Abbruch.** Das Einlesen sammelt alle Testfälle mit Gruppe und Ergebnis; ob ein Name
mehrdeutig ist, entscheidet erst die Zuordnung, und nur für Namen, auf die ein Verweis zielt. Ein
unlesbares JUnit-XML bleibt ein Werkzeugfehler.

**Varianten.** Vor dem Vergleich werden Variantenteile entfernt:
- im Namen ein Parameterteil am Ende in eckigen Klammern (pytest) und alles ab dem ersten Schrägstrich
  (GoogleTest);
- in der Gruppe durch Schrägstrich abgetrennte Teile: Es zählt der letzte Teil, der nicht nur aus Ziffern
  besteht (`Inst/FooTest` → `FooTest`, `FooTest/0` → `FooTest`, `Prefix/FooTest/0` → `FooTest`).

Varianten eines Tests in derselben Gruppe sind ein Test; das schlechteste Ergebnis zählt. Grenze:
typisierte GoogleTest-Tests mit selbst vergebenem Typnamen (`FooTest/Int`) erscheinen als Gruppe `Int`.
Das steht in den Konventionen.

**Entwurfsgrund aus `git status`.** Die Ermittlung des Stands behält die Pfade aus
`git status --porcelain`. Konsole und Dokumente nennen die ersten zehn, sortiert, und zählen den Rest
(„und 14 weitere“). Nicht versionierte Dateien bleiben ein Entwurfsgrund: Auch ein nicht eingechecktes
Messprotokoll oder eine neue Spezifikation verändert das Ergebnis. Abhilfe ist die `.gitignore` des
Projekts; die Meldung sagt das.

**Beispielprojekt im Repository, nicht im Paket.** `beispiel/` ist ein vollständiges Projekt: OpenSpec mit
drei Anforderungen (`Needs: impl, utest` – Alarm; `meas` – Messgenauigkeit; `insp` – Typenschild),
Python-Code, pytest-Test, Mess- und Inspektionsprotokoll, `nachweis.toml`, `.gitignore`, kurzes README
mit dem Ablauf. Es liegt nicht in den Quellen dieses Repositorys; seine Kennungen erscheinen nicht in der
eigenen Nachweiskette. Der Integrationstest kopiert es in ein leeres Verzeichnis, legt ein Git-Repository
an, führt die Tests mit JUnit-Ausgabe und `python -m nachweis ci` aus, erzeugt das Freigabedokument, legt
Freigabedatensatz und Tag `baseline/1.0` an und erwartet ein Abnahmeprotokoll ohne Entwurfsvermerk mit
drei erfüllten Anforderungen. Verworfen: das Beispiel über `init` erzeugen – `init` hat eigene Tests;
das Beispiel soll fertig zum Lesen daliegen.

## Risks / Trade-offs

- [Ein Projekt hat einen Test `a.b` und zusätzlich eine Gruppe `a` mit Test `b`] → Regel 1 gewinnt
  (`Gruppe.Name`). Unwahrscheinlich; die Matrix nennt die Gruppe, also ist es sichtbar.
- [Freitext-Testnamen (Vitest, Jest) lassen sich nicht als Kennung schreiben] → Die Konventionen
  verlangen für belegende Tests einen Namen aus Buchstaben, Ziffern, Unterstrich und Bindestrich und
  nennen das als Grenze. Wie ein bestimmter Testrahmen seine Namen schreibt, ist nicht geprüft.
- [Das Beispiel braucht im Integrationstest Netz für OpenFastTrace und OpenSpec] → wie die bestehenden
  Integrationstests; in der CI vorhanden.
- [Der entfernt eingebundene GitHub-Baustein (`uses: <besitzer>/requirementManagement/aktion@…`) ist
  noch nie gelaufen] → Vor dem Tag ein Probelauf aus einem fremden Repository gegen den Merge-Commit.
  Das ist ein Release-Schritt, kein Teil dieser Änderung.
