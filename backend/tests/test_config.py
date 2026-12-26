from app.core.config import Settings


def test_password_with_special_characters_survives_the_database_url():
    password = "p@ss/w%rd:#1"

    url = Settings(_env_file=None, postgres_password=password).database_url

    assert url.password == password
    assert url.host == "127.0.0.1"


def test_password_is_hidden_when_settings_are_printed():
    settings = Settings(_env_file=None, postgres_password="do-not-leak")

    assert "do-not-leak" not in repr(settings)
    assert "do-not-leak" not in str(settings.database_url)
