"""چک قدرت و امنیت SECRET_KEY جنگو."""

from envcheck.checks.base import BaseCheck
from envcheck.result import CheckResult, Severity

# چند مقدار پیش‌فرض معروف که جنگو موقع startproject می‌سازه یا افراد فراموش می‌کنن عوض کنن
KNOWN_INSECURE_PATTERNS = [
    "django-insecure-",
    "changeme",
    "your-secret-key",
    "placeholder",
]

MIN_SAFE_LENGTH = 40


class SecretKeyCheck(BaseCheck):
    name = "SECRET_KEY Check"

    def run(self, context: dict) -> CheckResult:
        secret_key = context.get("SECRET_KEY")

        if not secret_key:
            return CheckResult(
                name=self.name,
                severity=Severity.ERROR,
                message="SECRET_KEY تعریف نشده یا خالیه!",
            )

        secret_key = str(secret_key)

        for pattern in KNOWN_INSECURE_PATTERNS:
            if pattern in secret_key.lower():
                return CheckResult(
                    name=self.name,
                    severity=Severity.ERROR,
                    message=f"SECRET_KEY شامل الگوی ناامن '{pattern}' است. حتماً عوضش کن.",
                )

        if len(secret_key) < MIN_SAFE_LENGTH:
            return CheckResult(
                name=self.name,
                severity=Severity.WARNING,
                message=f"طول SECRET_KEY فقط {len(secret_key)} کاراکتره؛ بهتره حداقل {MIN_SAFE_LENGTH} کاراکتر باشه.",
            )

        return CheckResult(
            name=self.name,
            severity=Severity.OK,
            message="SECRET_KEY به نظر امن میاد.",
        )