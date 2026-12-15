from temperaturlogger import alarm


# [utest~test_alarm_ueber_28_grad~1->req~SAF-0001~1]
def test_alarm_ueber_28_grad():
    assert alarm(28.5)


# [utest~test_kein_alarm_genau_bei_28_grad~1->req~SAF-0001~1]
def test_kein_alarm_genau_bei_28_grad():
    assert not alarm(28.0)
