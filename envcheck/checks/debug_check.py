from envcheck.checks.base import BaseCheck
from envcheck.result import CheckResult, Severity


class DebugCheck(BaseCheck):
    name = "DEBUG Check"

    def run(self, context: dict) -> CheckResult:
        debug_value = context.get("DEBUG")

        if debug_value is None:
            return CheckResult(
                name=self.name,
                severity=Severity.WARNING,
                message="متغیر DEBUG پیدا نشد. مطمئن شو که در settings.py یا .env تعریف شده.",
            )

        is_debug_on = str(debug_value).strip().lower() in ("true", "1", "yes")

        if is_debug_on:
            return CheckResult(
                name=self.name,
                severity=Severity.ERROR,
                message="DEBUG روی True تنظیم شده! قبل از دیپلوی روی پروداکشن حتماً False کن.",
            )

        return CheckResult(
            name=self.name,
            severity=Severity.OK,
            message="DEBUG روی False تنظیم شده. مشکلی نیست.",
        )