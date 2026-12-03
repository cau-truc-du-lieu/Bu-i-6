import pytest

from bang_gia import FareTable

MSG = "Chỉ số ngoài phạm vi bảng giá"


def test_bang_mot_muc():
    t = FareTable([15000])
    assert t.size() == 1
    assert t.get(0) == 15000
    assert t.last() == 15000


def test_chi_so_bang_size():
    t = FareTable([12000, 10000, 9000, 8000])
    with pytest.raises(IndexError, match=MSG):
        t.get(t.size())
    with pytest.raises(IndexError, match=MSG):
        t.set(t.size(), 7000)
    assert t.size() == 4


def test_chi_so_am():
    t = FareTable([12000, 10000, 9000, 8000])
    with pytest.raises(IndexError, match=MSG):
        t.get(-1)
    with pytest.raises(IndexError, match=MSG):
        t.set(-1, 7000)
    assert [t.get(i) for i in range(t.size())] == [12000, 10000, 9000, 8000]


def test_sua_gia_muc_cuoi():
    t = FareTable([12000, 10000, 9000, 8000])
    t.set(3, 7500)
    assert [t.get(i) for i in range(t.size())] == [12000, 10000, 9000, 7500]
    assert t.size() == 4
    assert t.last() == 7500
