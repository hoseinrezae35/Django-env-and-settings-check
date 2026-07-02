from dataclasses import dataclass
from enum import Enum


class Severity(Enum):
    OK = "OK"
    WARNING = "WARNING"
    ERROR = "ERROR"


@dataclass
class CheckResult:
    """نتیجه‌ی اجرای یک چک.

    name: نام چک (مثلاً "DEBUG Check")
    severity: سطح اهمیت نتیجه
    message: توضیح قابل‌فهم برای کاربر
    """

    name: str
    severity: Severity
    message: str

    def is_problem(self) -> bool:
        return self.severity in (Severity.WARNING, Severity.ERROR)

    def __str__(self) -> str:
        icon = {
            Severity.OK: "✅",
            Severity.WARNING: "⚠️",
            Severity.ERROR: "❌",
        }[self.severity]
        return f"{icon} [{self.name}] {self.message}"
