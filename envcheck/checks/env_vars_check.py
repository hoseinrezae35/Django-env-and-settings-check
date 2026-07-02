"""چک وجود متغیرهای محیطی ضروری که کاربر مشخص کرده."""

from envcheck.checks.base import BaseCheck
from envcheck.result import CheckResult, Severity


class RequiredEnvVarsCheck(BaseCheck):
    name = "Required Env Vars Check"

    def run(self, context: dict) -> CheckResult:
        required_vars = context.get("REQUIRED_ENV_VARS", [])
        env_vars = context.get("ENV_VARS", {})

        if not required_vars:
            return CheckResult(
                name=self.name,
                severity=Severity.OK,
                message="هیچ متغیر محیطی ضروری‌ای تعریف نشده (این چک رد شد).",
            )

        missing = [var for var in required_vars if not env_vars.get(var)]

        if missing:
            return CheckResult(
                name=self.name,
                severity=Severity.ERROR,
                message=f"متغیرهای محیطی زیر تعریف نشده‌اند: {', '.join(missing)}",
            )

        return CheckResult(
            name=self.name,
            severity=Severity.OK,
            message=f"همه‌ی {len(required_vars)} متغیر محیطی ضروری موجودند.",
        )