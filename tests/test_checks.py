from envcheck.checks import DebugCheck, RequiredEnvVarsCheck, SecretKeyCheck
from envcheck.result import Severity


def test_debug_check_error_when_true():
    result = DebugCheck().run({"DEBUG": True})
    assert result.severity == Severity.ERROR


def test_debug_check_ok_when_false():
    result = DebugCheck().run({"DEBUG": False})
    assert result.severity == Severity.OK


def test_debug_check_warning_when_missing():
    result = DebugCheck().run({})
    assert result.severity == Severity.WARNING


def test_secret_key_error_when_insecure():
    result = SecretKeyCheck().run({"SECRET_KEY": "django-insecure-abc123"})
    assert result.severity == Severity.ERROR


def test_secret_key_warning_when_short():
    result = SecretKeyCheck().run({"SECRET_KEY": "short"})
    assert result.severity == Severity.WARNING


def test_secret_key_ok_when_strong():
    strong_key = "a" * 50
    result = SecretKeyCheck().run({"SECRET_KEY": strong_key})
    assert result.severity == Severity.OK


def test_required_env_vars_missing():
    result = RequiredEnvVarsCheck().run(
        {"REQUIRED_ENV_VARS": ["API_KEY"], "ENV_VARS": {}}
    )
    assert result.severity == Severity.ERROR


def test_required_env_vars_all_present():
    result = RequiredEnvVarsCheck().run(
        {"REQUIRED_ENV_VARS": ["API_KEY"], "ENV_VARS": {"API_KEY": "xyz"}}
    )
    assert result.severity == Severity.OK