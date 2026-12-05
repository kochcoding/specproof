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
    assert "Scenario: S" in t and "WHEN a" in t  # Szenarien im Wortlaut, ohne Markdown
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

    m, gruende, (protokoll, html, csv) = generator.abnahme(tmp_path, oft_lauf, git, tmp_path / "aus", [tmp_path / "junit.xml"])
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
