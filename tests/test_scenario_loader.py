from app.scenario_loader import list_scenarios, load_scenario


def test_list_scenarios_contains_expected_values():
    assert set(list_scenarios()) == {"nominal", "degraded", "critical", "ecmp"}


def test_load_nominal_scenario():
    report = load_scenario("nominal")
    assert report.status == "GREEN"
    assert report.state == "NOMINAL"
    assert report.active_path == ["BASE", "HELI-ALFA", "HELI-BRAVO"]


def test_load_degraded_scenario():
    report = load_scenario("degraded")
    assert report.status == "YELLOW"
    assert report.next_hops == ["10.0.4.2"]
