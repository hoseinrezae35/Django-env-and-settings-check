import importlib.util
import os
import sys
from pathlib import Path
from typing import List, Optional

from dotenv import dotenv_values

from envcheck.checks import DebugCheck, RequiredEnvVarsCheck, SecretKeyCheck
from envcheck.checks.base import BaseCheck
from envcheck.result import CheckResult

ALL_CHECKS: List[BaseCheck] = [
    DebugCheck(),
    SecretKeyCheck(),
    RequiredEnvVarsCheck(),
]


def load_django_settings(settings_path: str) -> dict:
    """فایل settings.py جنگو را به‌صورت ماژول import می‌کند و مقادیر عمومی آن را برمی‌گرداند.

    توجه: این کار همان کاری است که manage.py هم انجام می‌دهد (اجرای settings.py)،
    پس فقط روی پروژه‌ی خودت که به آن اعتماد داری استفاده کن.
    """
    path = Path(settings_path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"فایل settings پیدا نشد: {path}")

    # اجازه بده import های داخل settings.py (مثل import os) کار کنند
    sys.path.insert(0, str(path.parent))

    spec = importlib.util.spec_from_file_location("django_settings_module", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return {key: getattr(module, key) for key in dir(module) if key.isupper()}


def load_env_file(env_path: str) -> dict:
    """فایل .env را می‌خواند و به دیکشنری تبدیل می‌کند."""
    path = Path(env_path)
    if not path.exists():
        raise FileNotFoundError(f".env پیدا نشد: {path}")
    return dict(dotenv_values(path))


def build_context(
        settings_path: Optional[str] = None,
        env_path: Optional[str] = None,
        required_env_vars: Optional[List[str]] = None,
) -> dict:
    """اطلاعات لازم برای اجرای چک‌ها را از settings.py و/یا .env جمع می‌کند."""
    context: dict = {}

    if settings_path:
        context.update(load_django_settings(settings_path))

    env_vars = dict(os.environ)
    if env_path:
        env_vars.update(load_env_file(env_path))

    context["ENV_VARS"] = env_vars
    context["REQUIRED_ENV_VARS"] = required_env_vars or []

    # اگر DEBUG یا SECRET_KEY در settings نبود، از env_vars هم تلاش کن پیدا کنی
    context.setdefault("DEBUG", env_vars.get("DEBUG"))
    context.setdefault("SECRET_KEY", env_vars.get("SECRET_KEY"))

    return context


def run_checks(context: dict, checks: Optional[List[BaseCheck]] = None) -> List[CheckResult]:
    """همه‌ی چک‌ها را روی context اجرا می‌کند و لیست نتایج را برمی‌گرداند."""
    checks = checks if checks is not None else ALL_CHECKS
    return [check.run(context) for check in checks]
