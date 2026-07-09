"""Smoke test — vérifie juste que la suite tourne et que l'import de l'app marche."""


def test_smoke_truth():
    assert True


def test_app_module_imports():
    import app.main  # noqa: F401
