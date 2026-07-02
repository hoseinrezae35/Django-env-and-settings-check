"""کلاس پایه‌ای که تمام چک‌ها باید از آن ارث‌بری کنند.

برای اضافه کردن یک چک جدید:
    1. یک فایل جدید در envcheck/checks/ بساز
    2. یک کلاس بساز که از BaseCheck ارث‌بری می‌کند
    3. متد run() را با منطق خودت پیاده‌سازی کن
    4. کلاس را در core.py به لیست ALL_CHECKS اضافه کن
"""

from abc import ABC, abstractmethod

from envcheck.result import CheckResult


class BaseCheck(ABC):
    """کلاس پایه انتزاعی برای همه چک‌ها."""

    #: نام قابل‌نمایش چک - هر چک باید این را override کند
    name: str = "Unnamed Check"

    @abstractmethod
    def run(self, context: dict) -> CheckResult:
        """منطق اصلی چک را اجرا می‌کند.

        Args:
            context: دیکشنری حاوی اطلاعات محیط پروژه، مثل مسیر پروژه،
                     محتوای settings.py (در صورت وجود)، متغیرهای محیطی و ...

        Returns:
            CheckResult: نتیجه‌ی این چک
        """
        raise NotImplementedError