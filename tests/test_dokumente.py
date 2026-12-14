import subprocess
from pathlib import Path

from hilfen import anforderung_md, spec_md
from nachweis import aenderungen, dokumente, freigaben, generator, kennungen, matrix, stand
from nachweis.stand import Stand

SAUBER = Stand("baseline/1.0", "abc123def456", "2026-12-04T18:00:00+01:00", False)
ENTWURF = Stand("baseline/1.0", "abc123def456", "2026-12-04T18:00:00+01:00", True)
PROJEKT = dokumente.Projekt("Temperaturlogger", "Muster GmbH", "")

DREI = kennungen.lies_anforderungen(
    spec_md(
        anforderung_md("req~alarm~2", "Alarm", "Das Gerät SHALL über **28 °C** alarmieren."),
        anforderung_md("req~messung~1", "Messung", "Das Gerät SHALL jede Minute messen."),
        anforderung_md("req~export~1", "Export", "Das Gerät SHALL als CSV exportieren."),
        name="logger",
    ),
    Path("openspec/specs/logger/spec.md"),
)


def text(datei: Path) -> str:
    return datei.read_text(encoding="utf-8")


# [utest~test_freigabedokument_listet_alle_anforderungen~1->req~freigabe-dokument~1]
def test_freigabedokument_listet_alle_anforderungen(tmp_path):
    t = text(dokumente.schreibe_freigabe(DREI, SAUBER, "baseline/1.1", PROJEKT, tmp_path / "f.html"))
    for kennung, revision, titel, satz in (
        ("req~alarm", "2", "Alarm", "Das Gerät SHALL über 28 °C alarmieren."),
        ("req~messung", "1", "Messung", "Das Gerät SHALL jede Minute messen."),
        ("req~export", "1", "Export", "Das Gerät SHALL als CSV exportieren."),
    ):
        assert f"<code>{kennung}</code> · Revision {revision} – {titel}" in t
        assert satz in t
    assert "Szenario: S" in t and "<th>WHEN</th><td>a</td>" in t  # Szenarien als Tabelle, ohne Markdown
    assert "baseline/1.1" in t and "abc123def456" in t and "Temperaturlogger" in t
    assert "Unterschrift" in t and "Auftraggeber" in t
    assert dokumente.ENTWURF_FREIGABE not in t


# [utest~test_freigabedokument_nennt_aenderungen_seit_voriger_baseline~1->req~freigabe-dokument~1]
def test_freigabedokument_nennt_aenderungen_seit_voriger_baseline(tmp_path):
    a = aenderungen.Aenderungen("baseline/1.0", "dieser Stand", neu=[aenderungen.Eintrag("req~export", "Export", revision_neu="1")])
    t = text(dokumente.schreibe_freigabe(DREI, SAUBER, "baseline/1.1", PROJEKT, tmp_path / "f.html", a))
    assert "Änderungen gegenüber baseline/1.0" in t
    assert '<td class="k">req~export</td>' in t


# [utest~test_freigabedokument_im_entwurf~1->req~freigabe-dokument~1]
def test_freigabedokument_im_entwurf(tmp_path):
    t = text(dokumente.schreibe_freigabe(DREI, ENTWURF, "baseline/1.1", PROJEKT, tmp_path / "f.html"))
    assert t.index(dokumente.ENTWURF_FREIGABE) < t.index("<h2>Inhalt</h2>")


def test_fehlende_projektangabe_wird_leerzeile(tmp_path):
    t = text(dokumente.schreibe_freigabe(DREI, SAUBER, "baseline/1.1", PROJEKT, tmp_path / "f.html"))
    assert f"<dt>Auftragnehmer</dt><dd>{dokumente.LEER}</dd>" in t


def matrix_mit_offenen_punkten(s: Stand = SAUBER) -> matrix.Matrix:
    return matrix.Matrix(
        s,
        [
            matrix.Zeile("req~alarm", "2", "Alarm", ("Test",), (), matrix.ERFUELLT),
            matrix.Zeile("req~messung", "1", "Messung", ("Messung",), (), matrix.NICHT_ERFUELLT),
            matrix.Zeile("req~export", "1", "Export", ("Test",), (), matrix.NICHT_GEPRUEFT),
        ],
    )


# [utest~test_offene_punkte_im_abnahmeprotokoll~1->req~abnahmeprotokoll~1]
def test_offene_punkte_im_abnahmeprotokoll(tmp_path):
    t = text(dokumente.schreibe_abnahme(matrix_mit_offenen_punkten(), PROJEKT, [], tmp_path / "a.html"))
    offen = t[t.index("Offene Punkte"):t.index("Weitere Mängel")]
    assert '<td class="k">req~messung</td>' in offen and "nicht erfüllt" in offen
    assert '<td class="k">req~export</td>' in offen and "nicht geprüft" in offen
    assert "req~alarm" not in offen
    for teil in ("wesentlich", "unwesentlich", *dokumente.ERKLAERUNG, "Auftraggeber", "Auftragnehmer", "Unterschrift"):
        assert teil in t
    assert "1 erfüllt" in t and "1 nicht erfüllt" in t and "1 nicht geprüft" in t


# [utest~test_abnahmeprotokoll_und_matrix_aus_einem_lauf~1->req~abnahmeprotokoll~1]
def test_abnahmeprotokoll_und_matrix_aus_einem_lauf(tmp_path):
    (tmp_path / "openspec/specs/x").mkdir(parents=True)
    (tmp_path / "openspec/specs/x/spec.md").write_text(spec_md(anforderung_md("req~a~1", "A")), encoding="utf-8")
    (tmp_path / "junit.xml").write_text('<testsuite><testcase classname="t" name="test_a"/></testsuite>', encoding="utf-8")
    aspec = (
        '<specdocument><specobjects doctype="req"><specobject><id>a</id><version>1</version><sourcefile>x</sourcefile>'
        "<coverage><needscoverage><needsobj>impl</needsobj><needsobj>utest</needsobj></needscoverage>"
        "<coveringSpecObjects><coveringSpecObject><id>test_a</id><version>1</version><doctype>utest</doctype>"
        "<coveringStatus>COVERING</coveringStatus></coveringSpecObject></coveringSpecObjects></coverage>"
        "</specobject></specobjects></specdocument>"
    )

    def oft_lauf(args):
        return subprocess.CompletedProcess(args, 0, aspec, "")

    def git(args):
        antworten = {"rev-parse": "abc123def456\n", "status": "", "describe": "baseline/1.0\n", "for-each-ref": ""}
        return subprocess.CompletedProcess(args, 0, antworten[args[0]], "")

    m, gruende, (protokoll, html, csv, *_) = generator.abnahme(tmp_path, oft_lauf, git, tmp_path / "aus", [tmp_path / "junit.xml"])
    assert m.anzahl()[matrix.ERFUELLT] == 1
    for datei in (protokoll, html):
        assert "abc123def456" in text(datei) and m.stand.zeitpunkt in text(datei)
    assert "nachweismatrix.html" in text(protokoll) and csv.is_file()
    assert gruende == ["Die Baseline baseline/1.0 hat keinen gültigen Freigabedatensatz."]


# [utest~test_baseline_ohne_freigabe_macht_entwurf~1->req~abnahme-vorbehalt~1]
def test_baseline_ohne_freigabe_macht_entwurf(tmp_path):
    gruende = generator.vorbehalte(SAUBER, [])
    assert gruende == ["Die Baseline baseline/1.0 hat keinen gültigen Freigabedatensatz."]
    t = text(dokumente.schreibe_abnahme(matrix_mit_offenen_punkten(), PROJEKT, gruende, tmp_path / "a.html"))
    assert t.index(dokumente.ENTWURF_ABNAHME) < t.index("<dl")
    assert gruende[0] in t


# [utest~test_ohne_baseline_und_mit_aenderungen_zwei_gruende~1->req~abnahme-vorbehalt~1]
def test_ohne_baseline_und_mit_aenderungen_zwei_gruende():
    s = Stand(stand.KEINE_BASELINE, "abc", "2026-12-04T18:00:00+01:00", True)
    assert len(generator.vorbehalte(s, [])) == 2


# [utest~test_sauberer_freigegebener_stand_ohne_vorbehalt~1->req~abnahme-vorbehalt~1]
def test_sauberer_freigegebener_stand_ohne_vorbehalt(tmp_path):
    gruende = generator.vorbehalte(SAUBER, [freigaben.Baseline("baseline/1.0", "abc123def456")])
    assert gruende == []
    t = text(dokumente.schreibe_abnahme(matrix_mit_offenen_punkten(), PROJEKT, gruende, tmp_path / "a.html"))
    assert dokumente.ENTWURF_ABNAHME not in t


def test_freigabe_mit_voriger_baseline_im_echten_repository(git_repo, tmp_path):
    git_repo.schreibe("openspec/specs/x/spec.md", spec_md(anforderung_md("req~a~1", "A")))
    commit = git_repo.commit()
    git_repo.tag("baseline/1.0")
    git_repo.schreibe(
        "freigaben/baseline-1.0.toml",
        f'baseline = "baseline/1.0"\ncommit = "{commit[:12]}"\ndatum = 2026-12-10\n'
        'freigegeben_von = "M. Muster"\ndokument = "baseline-1.0.pdf"\n',
    )
    git_repo.schreibe("freigaben/baseline-1.0.pdf", "%PDF-1.4 Platzhalter")
    git_repo.schreibe(
        "openspec/specs/x/spec.md",
        spec_md(anforderung_md("req~a~2", "A", "Das System SHALL mehr tun."), anforderung_md("req~b~1", "B")),
    )
    git_repo.commit()

    datei, s, a = generator.freigabe(git_repo.wurzel, stand.git_lauf(git_repo.wurzel), "baseline/1.1", tmp_path / "aus")
    assert not s.entwurf and s.baseline == "baseline/1.1"
    assert a is not None and a.von == "baseline/1.0"
    assert [x.kennung for x in a.geaendert] == ["req~a"] and [x.kennung for x in a.neu] == ["req~b"]
    assert datei.name == "freigabe-baseline-1.1.html" and "Änderungen gegenüber baseline/1.0" in text(datei)


# [utest~test_alle_vier_dokumente_nennen_die_werkzeugversion~1->req~werkzeugversion-im-dokument~1]
def test_alle_vier_dokumente_nennen_die_werkzeugversion(tmp_path):
    from nachweis import __version__, ausgabe

    stempel = f"<dt>Erzeugt mit</dt><dd>nachweis {__version__}</dd>"
    a = aenderungen.Aenderungen("baseline/1.0", "HEAD", neu=[aenderungen.Eintrag("req~export", "Export", revision_neu="1")])
    m = matrix_mit_offenen_punkten()
    dateien = [
        dokumente.schreibe_freigabe(DREI, SAUBER, "baseline/1.1", PROJEKT, tmp_path / "freigabe.html"),
        dokumente.schreibe_aenderungen(a, tmp_path, PROJEKT)[0],
        dokumente.schreibe_abnahme(m, PROJEKT, [], tmp_path / "abnahme.html", "nachweismatrix.html"),
    ]
    ausgabe.schreibe_html(m, tmp_path / "nachweismatrix.html", "Nachweismatrix")
    dateien.append(tmp_path / "nachweismatrix.html")
    for datei in dateien:
        assert stempel in text(datei), datei.name


# [utest~test_freigabe_und_abnahme_nennen_ursache_des_entwurfs~1->req~entwurf-begruendet~1]
def test_freigabe_und_abnahme_nennen_ursache_des_entwurfs(tmp_path):
    s = Stand("baseline/1.0", "abc123def456", "2026-12-04T18:00:00+01:00", True, ("nachweise/mp-02.toml",))
    t = text(dokumente.schreibe_freigabe(DREI, s, "baseline/1.1", PROJEKT, tmp_path / "f.html"))
    assert "nachweise/mp-02.toml" in t
    gruende = generator.vorbehalte(s, [freigaben.Baseline("baseline/1.0", "abc123def456")])
    assert len(gruende) == 1 and "nachweise/mp-02.toml" in gruende[0]


# ---------------------------------------------------------------- Lesbare Anforderung, Abweichungen, Export (1.1.0)

from hilfen import anforderung_neu  # noqa: E402


def lies(*bloecke: str, name: str = "x") -> list[kennungen.Anforderung]:
    return kennungen.lies_anforderungen(spec_md(*bloecke, name=name), Path(f"openspec/specs/{name}/spec.md"))


# [utest~test_feldformat_lesbar_im_freigabedokument~1->req~lesbare-anforderung~1]
def test_feldformat_lesbar_im_freigabedokument(tmp_path):
    (a,) = lies(anforderung_neu("req~a~1", "A", "MUST", "Das Gerät **speichert** den Wert `x`."))
    t = text(dokumente.schreibe_freigabe([a], SAUBER, "baseline/1.1", PROJEKT, tmp_path / "f.html"))
    block = t[t.index('<div class="anforderung">'):t.index('<section class="erklaerung"')]
    assert "<dt>Verbindlichkeit</dt><dd>MUST</dd>" in block
    assert "Das Gerät speichert den Wert x." in block
    assert "<dt>Nachweis</dt><dd>Umsetzung, automatischer Test</dd>" in block
    assert "<th>WHEN</th><td>a</td>" in block and "<th>THEN</th><td>b</td>" in block
    for zeichen in ("**", "`", "Needs:"):
        assert zeichen not in block


# [utest~test_alte_schreibweise_lesbar_mit_stufe_must~1->req~lesbare-anforderung~1]
def test_alte_schreibweise_lesbar_mit_stufe_must(tmp_path):
    t = text(dokumente.schreibe_freigabe(DREI[1:2], SAUBER, "baseline/1.1", PROJEKT, tmp_path / "f.html"))
    assert "<dt>Verbindlichkeit</dt><dd>MUST</dd>" in t
    assert "Das Gerät SHALL jede Minute messen." in t


def abweichungen_matrix() -> matrix.Matrix:
    begruendung = matrix.Beleg(
        "anal", "an-01.toml", matrix.B_UNUMSETZBAR, "v1", "2026-12-05", "M. Muster", "Funktion X fehlt auf dem iPhone 11"
    )
    return matrix.Matrix(
        SAUBER,
        [
            matrix.Zeile("req~alarm", "2", "Alarm", ("Test",), (), matrix.ERFUELLT),
            matrix.Zeile("req~iphone", "1", "iPhone 11", ("Test",), (begruendung,), matrix.BEGRUENDET, stufe="SHOULD"),
            matrix.Zeile("req~fahrenheit", "1", "Fahrenheit", ("Test",), (), matrix.OPTIONAL, stufe="MAY"),
            matrix.Zeile("req~kelvin", "1", "Kelvin", ("Test",), (), matrix.OPTIONAL, stufe="MAY"),
        ],
    )


# [utest~test_begruendete_abweichung_im_eigenen_abschnitt~1->req~abweichungen-im-protokoll~1]
def test_begruendete_abweichung_im_eigenen_abschnitt(tmp_path):
    t = text(dokumente.schreibe_abnahme(abweichungen_matrix(), PROJEKT, [], tmp_path / "a.html"))
    offen = t[t.index("Offene Punkte"):t.index("Begründete Abweichungen")]
    abschnitt = t[t.index("<h2>Begründete Abweichungen</h2>"):t.index("Weitere Mängel")]
    assert "req~iphone" not in offen and "Keine" in offen
    for teil in ("req~iphone~1", "iPhone 11", "Funktion X fehlt auf dem iPhone 11", "Analyse", "M. Muster", "2026-12-05"):
        assert teil in abschnitt


# [utest~test_optionale_nur_als_anzahl~1->req~abweichungen-im-protokoll~1]
def test_optionale_nur_als_anzahl(tmp_path):
    t = text(dokumente.schreibe_abnahme(abweichungen_matrix(), PROJEKT, [], tmp_path / "a.html"))
    assert "2 optionale Anforderungen nicht umgesetzt" in t
    abschnitte = t[t.index("Offene Punkte"):t.index("Weitere Mängel")]
    assert "req~fahrenheit" not in abschnitte and "req~kelvin" not in abschnitte


def test_ohne_abweichungen_steht_keine(tmp_path):
    t = text(dokumente.schreibe_abnahme(matrix_mit_offenen_punkten(), PROJEKT, [], tmp_path / "a.html"))
    abschnitt = t[t.index("<h2>Begründete Abweichungen</h2>"):t.index("Weitere Mängel")]
    assert "Keine." in abschnitt and "optionale" not in abschnitt


FUENF = [
    *lies(
        anforderung_neu("req~alarm~1", "Alarm"),
        anforderung_neu("req~messung~1", "Messung", needs="meas"),
        anforderung_neu("req~intern~1", "Interne Prüfhilfe", sichtbarkeit="intern"),
        name="logger",
    ),
    *lies(
        anforderung_neu("req~iphone~1", "iPhone 11", "SHOULD"),
        anforderung_neu("req~fahrenheit~1", "Fahrenheit", "MAY"),
        name="app",
    ),
]


def fuenf_matrix(s: Stand = SAUBER) -> matrix.Matrix:
    begruendung = matrix.Beleg("anal", "an-01.toml", matrix.B_UNUMSETZBAR, "v1", "2026-12-05", "M. Muster", "Geht nicht")
    verlauf = matrix.Beleg("meas", "mp-01.toml", matrix.B_DURCHGEFALLEN, "v1", "2026-03-01", "M. Muster")
    messung = matrix.Beleg("meas", "mp-02.toml", matrix.B_BESTANDEN, "v1", "2026-03-15", "M. Muster")
    return matrix.Matrix(
        s,
        [
            matrix.Zeile("req~alarm", "1", "Alarm", ("Test",), (), matrix.ERFUELLT),
            matrix.Zeile("req~messung", "1", "Messung", ("Messung",), (messung,), matrix.ERFUELLT, verlauf=(verlauf,)),
            matrix.Zeile("req~intern", "1", "Interne Prüfhilfe", ("Test",), (), matrix.NICHT_GEPRUEFT, intern=True),
            matrix.Zeile("req~iphone", "1", "iPhone 11", ("Test",), (begruendung,), matrix.BEGRUENDET, stufe="SHOULD"),
            matrix.Zeile("req~fahrenheit", "1", "Fahrenheit", ("Test",), (), matrix.OPTIONAL, stufe="MAY"),
        ],
    )


def export_text(tmp_path, ohne_intern: bool = False, vorbehalte: list[str] | None = None) -> str:
    datei = dokumente.schreibe_export(
        fuenf_matrix(), FUENF, PROJEKT, vorbehalte or [], tmp_path / "export.html", ohne_intern=ohne_intern
    )
    return text(datei)


def teil(t: str, anfang: str, ende: str | None = None) -> str:
    start = t.index(anfang)
    return t[start:t.index(ende, start)] if ende else t[start:]


# [utest~test_export_aufbau_in_dieser_reihenfolge~1->req~export~1]
def test_export_aufbau_in_dieser_reihenfolge(tmp_path):
    t = export_text(tmp_path)
    stellen = [t.index(x) for x in ('class="deckblatt"', 'id="uebersicht"', 'id="tabelle"', 'id="anhang"')]
    assert stellen == sorted(stellen)
    uebersicht = teil(t, 'id="uebersicht"', "</tbody>")
    assert uebersicht.count("<tr>") == 3  # Kopfzeile + zwei Fähigkeiten
    assert teil(t, 'id="tabelle"', "</tbody>").count("<tr>") == 6  # Kopfzeile + fünf Anforderungen
    assert teil(t, 'id="anhang"').count('<div class="anforderung"') == 5


# [utest~test_export_inhalt_der_teile~1->req~export~1]
def test_export_inhalt_der_teile(tmp_path):
    t = export_text(tmp_path)
    deckblatt = teil(t, 'class="deckblatt"', "</section>")
    for angabe in ("Temperaturlogger", "Muster GmbH", "Auftragnehmer", "baseline/1.0", "abc123def456",
                   "2026-12-04T18:00:00+01:00", "nachweis "):
        assert angabe in deckblatt
    uebersicht = teil(t, 'id="uebersicht"', "</table>")
    assert "<td>logger</td>" in uebersicht.replace('<a href="#f-logger">', "").replace("</a>", "")
    assert all(x in uebersicht for x in matrix.ERGEBNISSE)
    tabelle = teil(t, 'id="tabelle"', "</table>")
    for spalte in ("Kennung", "Titel", "Verbindlichkeit", "Aussage", "Nachweis", "Ergebnis"):
        assert f"<th>{spalte}</th>" in tabelle
    assert "SHOULD" in tabelle and "Umsetzung, automatischer Test" in tabelle and "Messung" in tabelle
    anhang = teil(t, 'id="anhang"')
    assert "<th>WHEN</th>" in anhang and "mp-02.toml" in anhang
    assert "Messung: mp-01.toml vom 2026-03-01 – nicht bestanden" in anhang
    assert "<dt>Begründung</dt><dd>Geht nicht" in anhang


# [utest~test_export_und_matrix_aus_einem_lauf~1->req~export~1]
def test_export_und_matrix_aus_einem_lauf(tmp_path):
    (tmp_path / "openspec/specs/x").mkdir(parents=True)
    (tmp_path / "openspec/specs/x/spec.md").write_text(spec_md(anforderung_neu("req~a~1", "A")), encoding="utf-8")
    (tmp_path / "junit.xml").write_text('<testsuite><testcase classname="t" name="test_a"/></testsuite>', encoding="utf-8")
    aspec = (
        '<specdocument><specobjects doctype="req"><specobject><id>a</id><version>1</version><sourcefile>x</sourcefile>'
        "<coverage><needscoverage><needsobj>impl</needsobj><needsobj>utest</needsobj></needscoverage>"
        "<coveringSpecObjects><coveringSpecObject><id>test_a</id><version>1</version><doctype>utest</doctype>"
        "<coveringStatus>COVERING</coveringStatus></coveringSpecObject></coveringSpecObjects></coverage>"
        "</specobject></specobjects></specdocument>"
    )

    def oft_lauf(args):
        return subprocess.CompletedProcess(args, 0, aspec, "")

    def git(args):
        antworten = {"rev-parse": "abc123def456\n", "status": "", "describe": "baseline/1.0\n", "for-each-ref": ""}
        return subprocess.CompletedProcess(args, 0, antworten[args[0]], "")

    m, _, (export, html, csv) = generator.export(tmp_path, oft_lauf, git, tmp_path / "aus", [tmp_path / "junit.xml"])
    for datei in (export, html):
        assert "abc123def456" in text(datei) and m.stand.zeitpunkt in text(datei)
    assert export.name == "export.html" and csv.is_file()


# [utest~test_export_im_entwurf_mit_ursache~1->req~export~1]
def test_export_im_entwurf_mit_ursache(tmp_path):
    grund = stand.entwurfsgrund(Stand("baseline/1.0", "abc", "2026-12-04", True, ("src/a.py",)))
    deckblatt = teil(export_text(tmp_path, vorbehalte=[grund]), 'class="deckblatt"', "</section>")
    assert dokumente.ENTWURF_ABNAHME in deckblatt and "src/a.py" in deckblatt


# [utest~test_auszug_ohne_interne_anforderungen~1->req~export-filter~1]
def test_auszug_ohne_interne_anforderungen(tmp_path):
    t = export_text(tmp_path, ohne_intern=True)
    assert "req~intern" not in t and "Interne Prüfhilfe" not in t
    assert teil(t, 'id="tabelle"', "</tbody>").count("<tr>") == 5
    assert teil(t, 'id="anhang"').count('<div class="anforderung"') == 4
    deckblatt = teil(t, 'class="deckblatt"', "</section>")
    assert dokumente.AUSZUG in deckblatt and "1 intern" not in deckblatt


# [utest~test_export_ohne_option_vollstaendig~1->req~export-filter~1]
def test_export_ohne_option_vollstaendig(tmp_path):
    t = export_text(tmp_path)
    assert dokumente.AUSZUG not in t and "req~intern~1" in t
    assert teil(t, 'id="anhang"').count('<div class="anforderung"') == 5


# [utest~test_matrix_bleibt_beim_auszug_vollstaendig~1->req~export-filter~1]
def test_matrix_bleibt_beim_auszug_vollstaendig(tmp_path):
    (tmp_path / "openspec/specs/x").mkdir(parents=True)
    (tmp_path / "openspec/specs/x/spec.md").write_text(
        spec_md(anforderung_neu("req~a~1", "A"), anforderung_neu("req~b~1", "B", sichtbarkeit="intern")), encoding="utf-8"
    )

    def oft_lauf(args):
        return subprocess.CompletedProcess(args, 0, "<specdocument/>", "")

    def git(args):
        antworten = {"rev-parse": "abc123def456\n", "status": "", "describe": "baseline/1.0\n", "for-each-ref": ""}
        return subprocess.CompletedProcess(args, 0, antworten[args[0]], "")

    m, _, (export, html, csv) = generator.export(tmp_path, oft_lauf, git, tmp_path / "aus", [], ohne_intern=True)
    assert [z.kennung for z in m.zeilen] == ["req~a", "req~b"]
    assert "req~b" in text(html) and "req~b" in csv.read_text(encoding="utf-8-sig")
    assert "req~b" not in text(export) and export.name == "export-ohne-intern.html"
