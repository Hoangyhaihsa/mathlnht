import mathlnht as ml


def test_so_hoc():
    assert ml.ucln(24, 36) == 12
    assert ml.bcnn(12, 18) == 36
    assert ml.la_nguyen_to(97)
    assert not ml.la_nguyen_to(1)


def test_day_so():
    assert ml.day(2, 5) == [2, 3, 4, 5]
    assert ml.day_fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]
    assert ml.day_nguyen_to(10) == [2, 3, 5, 7]


def test_to_hop():
    assert ml.to_hop(10, 3) == 120
    assert ml.chinh_hop(5, 2) == 20


def test_co_ban():
    assert ml.can(25) == 5
    assert ml.gt(5) == 120


def test_help():
    assert callable(ml.help_lnht)
