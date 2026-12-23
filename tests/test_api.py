from src.api import AeroplanesAPI


def test_get_aeroplanes_with_mock(monkeypatch):
    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"time": 1710000000, "states": [["ABC123", "Kanada", None, None, ...]]}

    monkeypatch.setattr("src.api.requests.get", lambda *args, **kwargs: FakeResponse())
    api = AeroplanesAPI()
    planes = api.get_aeroplanes("Canada")
    assert planes == [["ABC123", "Kanada", None, None, ...]]
