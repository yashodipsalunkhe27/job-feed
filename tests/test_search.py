from jobfeed.feed import load, search, fresher_feed, is_fresher

JOBS = load("data/jobs.json")


def test_search_defaults_are_fresher_only_and_newest_first():
    r = search(JOBS)
    assert r and all(is_fresher(j) for j in r)
    dates = [j["posted_on"] for j in r]
    assert dates == sorted(dates, reverse=True)


def test_city_filter_is_case_insensitive_and_uses_aliases():
    assert search(JOBS, city="PUNE") == search(JOBS, city="pune")
    assert all(j["city"] == "Bengaluru" for j in search(JOBS, city="bangalore"))
    assert search(JOBS, city="bangalore")  # not empty


def test_role_filter():
    r = search(JOBS, role_contains="ANALYST")
    assert r and all("analyst" in j["title"].lower() for j in r)


def test_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))


def test_unknown_city_gives_empty_list_not_error():
    assert search(JOBS, city="Atlantis") == []


def test_search_matches_fresher_feed_when_no_filters():
    assert {j["id"] for j in search(JOBS)} == {j["id"] for j in fresher_feed(JOBS)}
