from app.reports import average_rating

def test_average_rating():
    data = [
        {"brand": "testi", "rating": 4.6},
        {"brand": "testik", "rating": 4.2},
        {"brand": "test", "rating": 4.3},
        {"brand": "tet", "rating": 4.5},
    ]
    result = average_rating(data)
    assert len(result) == 4
    assert result[0]["brand"] == "testi"
    assert result[0]["average_rating"] == 4.6
    assert result[1]["brand"] == "tet"
    assert result[1]["average_rating"] == 4.5
    assert result[2]["brand"] == "test"
    assert result[2]["average_rating"] == 4.3
    assert result[3]["brand"] == "testik"
    assert result[3]["average_rating"] == 4.2


def test_single_rating():
    data = [
        {"brand": "testi", "rating": 4.6}
    ]
    result = average_rating(data)
    assert len(result) == 1
    assert result[0]["brand"] == "testi"
    assert result[0]["average_rating"] == 4.6
    assert result == [{"brand": "testi", "average_rating": 4.6}]