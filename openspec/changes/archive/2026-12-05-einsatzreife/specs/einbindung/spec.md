# Spec Delta

## ADDED Requirements

### Requirement: Beispielprojekt belegt die Anleitung
Das Repository SHALL ein Beispielprojekt mit je einer Anforderung mit automatischem Test, mit Messung und mit Inspektion enthalten, und ein Integrationstest SHALL damit in einem frischen Git-Repository den Ablauf aus dem README durchspielen: Tests, `python -m nachweis ci`, Freigabedokument, Freigabedatensatz mit Tag `baseline/1.0` und Abnahme.

`req~beispielprojekt~1`

Needs: itest

#### Scenario: Ablauf bis zur Abnahme
- **WHEN** der Integrationstest das Beispiel durchspielt
- **THEN** endet `python -m nachweis ci` mit 0, und das Abnahmeprotokoll zur Baseline `baseline/1.0` trägt keinen Entwurfsvermerk und nennt drei erfüllte Anforderungen

#### Scenario: Beispiel bleibt außerhalb der eigenen Nachweiskette
- **WHEN** die Nachweiskette dieses Repositorys geprüft wird
- **THEN** erscheinen die Kennungen des Beispiels darin nicht
