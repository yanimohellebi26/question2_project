import pytest

from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config.update(TESTING=True)
    return flask_app.test_client()


def test_home_and_functions(client):
    assert client.get("/").status_code == 200
    r = client.get("/functions")
    assert r.status_code == 200
    assert r.get_json() == ["generate", "learn", "predict", "statistics"]


@pytest.mark.parametrize("url", [
    "/process?problem=classification&n_samples=60&n_features=4",
    "/process?problem=regression&n_samples=60&n_features=3",
    "/process?problem=OrdinaryLeastSquaresRegression&n_samples=60&n_features=3",
    "/classification/process",
    "/regression/process",
])
def test_process_routes_return_full_json(client, url):
    r = client.get(url)
    assert r.status_code == 200, r.get_json()
    body = r.get_json()
    assert set(body) == {"input_parameters", "statistics", "model_error", "predictions_on_new_data"}
    assert len(body["predictions_on_new_data"]) == 10
    n_features = body["input_parameters"]["n_features"]
    assert len(body["statistics"]["correlations"]) == n_features


def test_same_seed_gives_same_response(client):
    url = "/process?problem=regression&n_samples=80&n_features=3&seed=7"
    assert client.get(url).get_json() == client.get(url).get_json()


@pytest.mark.parametrize("query", [
    "problem=clustering",
    "n_samples=5",
    "n_samples=100000",
    "n_features=0",
    "n_features=500",
    "problem=classification&n_features=2",
])
def test_invalid_parameters_return_400(client, query):
    r = client.get("/process?" + query)
    assert r.status_code == 400
    assert "error" in r.get_json()


@pytest.mark.parametrize("seed", ["-1", "4294967295", "4294967296"])
def test_out_of_range_seed_returns_400(client, seed):
    r = client.get(f"/process?seed={seed}")
    assert r.status_code == 400
    assert "seed" in r.get_json()["error"]


@pytest.mark.parametrize("seed", [0, 2**32 - 2])
def test_seed_bounds_are_accepted(client, seed):
    r = client.get(f"/process?seed={seed}")
    assert r.status_code == 200
    assert r.get_json()["input_parameters"]["seed"] == seed


@pytest.mark.parametrize("name", ["n_samples", "n_features", "seed"])
@pytest.mark.parametrize("value", ["abc", "1.5", "", "1_0", "9" * 5000], ids=lambda v: v[:5] or "empty")
def test_malformed_integer_returns_400_and_names_the_parameter(client, name, value):
    r = client.get("/process", query_string={name: value})
    assert r.status_code == 400
    assert name in r.get_json()["error"]
