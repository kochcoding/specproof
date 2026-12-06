## ADDED Requirements

### Requirement: Eine Begründung nennt ihren Grund
`req~begruendung-datensatz~1`

Verbindlichkeit: MUST

Der Generator nimmt einen Nachweisdatensatz mit dem Urteil „nicht umsetzbar“ nur an, wenn sein Feld `begruendung` Text enthält, und bricht sonst mit einer Meldung ab, die Datei und fehlende Angabe nennt.

Needs: impl, utest

#### Scenario: Begründung fehlt
- **WHEN** ein Datensatz das Urteil „nicht umsetzbar“ und kein Feld `begruendung` hat
- **THEN** bricht der Generator mit einer Meldung ab, die Datei und `begruendung` nennt

#### Scenario: Vollständige Begründung
- **WHEN** ein Datensatz mit Methode „analyse“, Urteil „nicht umsetzbar“, Begründung und allen übrigen Pflichtangaben vorliegt
- **THEN** nimmt der Generator ihn an

### Requirement: Sollte-Anforderung ist offen bis Umsetzung oder Begründung
`req~stufe-should~1`

Verbindlichkeit: MUST

Eine Anforderung der Stufe `SHOULD` oder `SHOULD NOT` mit Datensatz „nicht umsetzbar“, aber ohne Umsetzungsverweis und ohne anderen Beleg weist der Generator als „begründet nicht umgesetzt“ aus; mit Umsetzungsverweis oder anderem Beleg bewertet er sie wie `MUST`, ohne alles ist sie „nicht geprüft“.

Needs: impl, utest

#### Scenario: Technisch nicht möglich
- **WHEN** die Anforderung „Die App läuft auf einem iPhone 11“ die Stufe `SHOULD` hat, keinen Umsetzungsverweis und ein Analyseprotokoll mit dem Urteil „nicht umsetzbar“
- **THEN** steht sie als „begründet nicht umgesetzt“ mit Begründung, Prüfer und Datum in der Matrix

#### Scenario: Doch umgesetzt
- **WHEN** eine Anforderung der Stufe `SHOULD` einen Umsetzungsverweis, einen fehlgeschlagenen Test und eine Begründung hat
- **THEN** steht sie als „nicht erfüllt“ in der Matrix

#### Scenario: Noch offen
- **WHEN** eine Anforderung der Stufe `SHOULD` weder Umsetzungsverweis noch Beleg noch Begründung hat
- **THEN** steht sie als „nicht geprüft“ in der Matrix

#### Scenario: Sollte-nicht eingehalten
- **WHEN** die Anforderung „Die Ladezeit übersteigt 5 Sekunden“ die Stufe `SHOULD NOT` hat, einen Umsetzungsverweis und einen bestandenen Test
- **THEN** steht sie als „erfüllt“ in der Matrix

### Requirement: Darf-Anforderung zählt erst mit Umsetzung
`req~stufe-may~1`

Verbindlichkeit: MUST

Für eine Anforderung der Stufe `MAY` ohne Umsetzungsverweis und ohne anderen Beleg zu ihrer aktuellen Revision weist der Generator „optional“ aus und wertet sie nicht als offen; sonst bewertet er sie wie eine Anforderung der Stufe `MUST`.

Needs: impl, utest

#### Scenario: Nicht umgesetzt
- **WHEN** eine Anforderung der Stufe `MAY` keinen Umsetzungsverweis und keinen Beleg hat
- **THEN** steht sie als „optional“ in der Matrix und nicht unter den offenen Punkten des Abnahmeprotokolls

#### Scenario: Umgesetzt, Test rot
- **WHEN** eine Anforderung der Stufe `MAY` einen Umsetzungsverweis und einen fehlgeschlagenen Test hat
- **THEN** steht sie als „nicht erfüllt“ in der Matrix

#### Scenario: Umgesetzt, ohne Test
- **WHEN** eine Anforderung der Stufe `MAY` mit `Needs: impl, utest` einen Umsetzungsverweis, aber keinen Test hat
- **THEN** steht sie als „nicht geprüft“ in der Matrix

### Requirement: Eine Muss-Anforderung lässt sich nicht wegbegründen
`req~unumsetzbar-bei-muss~1`

Verbindlichkeit: MUST

Für eine Anforderung der Stufe `MUST` oder `MUST NOT` wertet der Generator einen Datensatz mit dem Urteil „nicht umsetzbar“ wie einen nicht bestandenen Beleg und zeigt die Begründung an.

Needs: impl, utest

#### Scenario: Unmögliche Muss-Anforderung
- **WHEN** eine Anforderung der Stufe `MUST` einen Datensatz mit dem Urteil „nicht umsetzbar“ hat
- **THEN** steht sie als „nicht erfüllt“ mit der Begründung in der Matrix

### Requirement: Das jüngste Protokoll einer Methode zählt
`req~protokoll-verlauf~1`

Verbindlichkeit: MUST

Liegen zu einer Anforderung und einer Methode mehrere Datensätze zur aktuellen Revision vor, wertet der Generator nur die mit dem jüngsten Datum, bei mehreren am selben Tag das schlechteste Urteil in der Reihenfolge „nicht bestanden“, „nicht umsetzbar“, „bestanden“, und führt die übrigen in der Matrix als Verlauf mit Datum und Urteil auf.

Needs: impl, utest

#### Scenario: Nachbesserung
- **WHEN** eine Messung vom 01.03. „nicht bestanden“ und eine vom 15.03. „bestanden“ ist
- **THEN** steht die Anforderung als „erfüllt“ in der Matrix, und der Verlauf nennt die Messung vom 01.03.

#### Scenario: Rückfall
- **WHEN** eine Messung vom 01.03. „bestanden“ und eine vom 15.03. „nicht bestanden“ ist
- **THEN** steht die Anforderung als „nicht erfüllt“ in der Matrix

#### Scenario: Gleicher Tag
- **WHEN** zwei Messungen vom selben Tag vorliegen und eine davon „nicht bestanden“ ist
- **THEN** steht die Anforderung als „nicht erfüllt“ in der Matrix, und der Verlauf nennt die andere

#### Scenario: Verschiedene Methoden
- **WHEN** eine Messung „bestanden“ und eine jüngere Inspektion „nicht bestanden“ ist
- **THEN** zählen beide, und die Anforderung steht als „nicht erfüllt“ in der Matrix

## MODIFIED Requirements

### Requirement: Ausgabe als HTML und CSV
`req~matrix-ausgabe~2`

Verbindlichkeit: MUST

Der Generator gibt die Nachweismatrix als druckfertiges HTML und als CSV aus, mit je einer Zeile pro Anforderung und den Spalten Kennung, Revision, Titel, Methode, Beleg, geprüfte Version, Datum, Ergebnis, Verbindlichkeit und Verlauf; die Zusammenfassung zählt die Anforderungen je Ergebnis: erfüllt, nicht erfüllt, nicht geprüft, begründet nicht umgesetzt und optional.

Needs: impl, utest

#### Scenario: Beide Formate
- **WHEN** der Generator mit einem Ausgabeordner aufgerufen wird
- **THEN** liegen dort eine HTML- und eine CSV-Datei mit denselben Zeilen

#### Scenario: Bisherige Spalten bleiben vorn
- **WHEN** ein Programm die CSV einer früheren Version nach Spaltenposition liest
- **THEN** stehen die Spalten Kennung bis Ergebnis an derselben Stelle wie zuvor, und Verbindlichkeit und Verlauf folgen dahinter

#### Scenario: Zusammenfassung
- **WHEN** die Matrix erzeugt ist
- **THEN** nennt sie oben die Anzahl der Anforderungen je Ergebnis, auch „begründet nicht umgesetzt“ und „optional“
