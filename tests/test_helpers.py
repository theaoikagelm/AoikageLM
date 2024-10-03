import pytest
from aoikage.engine import AoikageEngine
from aoikage.models import AoikageVerdict


# verdict thresholds
def test_verdict_oracle():      assert AoikageEngine._verdict(95)  == AoikageVerdict.ORACLE
def test_verdict_prophet():     assert AoikageEngine._verdict(80)  == AoikageVerdict.PROPHET
def test_verdict_seer():        assert AoikageEngine._verdict(65)  == AoikageVerdict.SEER
def test_verdict_witness():     assert AoikageEngine._verdict(50)  == AoikageVerdict.WITNESS
def test_verdict_blind():       assert AoikageEngine._verdict(25)  == AoikageVerdict.BLIND
def test_verdict_null():        assert AoikageEngine._verdict(10)  == AoikageVerdict.NULL
def test_boundary_90():         assert AoikageEngine._verdict(90)  == AoikageVerdict.ORACLE
def test_boundary_89():         assert AoikageEngine._verdict(89)  == AoikageVerdict.PROPHET
def test_boundary_75():         assert AoikageEngine._verdict(75)  == AoikageVerdict.PROPHET
def test_boundary_74():         assert AoikageEngine._verdict(74)  == AoikageVerdict.SEER
def test_boundary_60():         assert AoikageEngine._verdict(60)  == AoikageVerdict.SEER
def test_boundary_59():         assert AoikageEngine._verdict(59)  == AoikageVerdict.WITNESS
def test_boundary_40():         assert AoikageEngine._verdict(40)  == AoikageVerdict.WITNESS
def test_boundary_39():         assert AoikageEngine._verdict(39)  == AoikageVerdict.BLIND
def test_boundary_20():         assert AoikageEngine._verdict(20)  == AoikageVerdict.BLIND
def test_boundary_19():         assert AoikageEngine._verdict(19)  == AoikageVerdict.NULL
def test_boundary_0():          assert AoikageEngine._verdict(0)   == AoikageVerdict.NULL
def test_boundary_100():        assert AoikageEngine._verdict(100) == AoikageVerdict.ORACLE

# prediction_id
def test_pid_length():          assert len(AoikageEngine._prediction_id("test")) == 8
def test_pid_uppercase():       assert AoikageEngine._prediction_id("abc") == AoikageEngine._prediction_id("abc").upper()
def test_pid_deterministic():   assert AoikageEngine._prediction_id("X") == AoikageEngine._prediction_id("X")
def test_pid_unique():          assert AoikageEngine._prediction_id("AAA") != AoikageEngine._prediction_id("BBB")
