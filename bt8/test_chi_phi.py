import pytest
from chi_phi import shift_cost, queue_cost


def test_pop_index_am_va_duong():
    assert shift_cost("pop", 6, 0) == 5
    assert shift_cost("pop", 6, 5) == 0
    assert shift_cost("pop", 6, -1) == 0
    assert shift_cost("pop", 6, -6) == 5
    assert shift_cost("pop_end", 6) == 0
    assert shift_cost("append", 6) == 0


def test_pop_chi_so_khong_hop_le():
    for n, i in [(0, 0), (0, -1), (6, 6), (6, -7)]:
        with pytest.raises(ValueError, match="chỉ số không hợp lệ"):
            shift_cost("pop", n, i)


def test_insert_kep_chi_so():
    assert shift_cost("insert", 6, 0) == 6
    assert shift_cost("insert", 6, 2) == 4
    assert shift_cost("insert", 6, 6) == 0
    assert shift_cost("insert", 6, -2) == 2
    assert shift_cost("insert", 6, 99) == 0
    assert shift_cost("insert", 6, -100) == 6
    assert shift_cost("insert", 0, 0) == 0


def test_queue_cost():
    assert queue_cost(5, 3) == 9
    assert queue_cost(5, 5) == 10
    assert queue_cost(5, 99) == 10
    assert queue_cost(0, 3) == 0
    assert queue_cost(200000, 200000) == 19999900000
    # đối chiếu với cộng dồn từng lần pop(0)
    for n in range(8):
        for k in range(10):
            assert queue_cost(n, k) == sum(shift_cost("pop", n - t, 0) for t in range(min(k, n)))
