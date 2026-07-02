import argparse
import sys

from envcheck.core import build_context, run_checks
from envcheck.result import Severity


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="envcheck",
        description="بررسی سلامت تنظیمات پروژه جنگو/پایتون قبل از دیپلوی",
    )
    parser.add_argument(
        "--settings",
        help="مسیر فایل settings.py جنگو (مثال: myproject/settings.py)",
    )
    parser.add_argument(
        "--env",
        help="مسیر فایل .env",
    )
    parser.add_argument(
        "--require",
        nargs="*",
        default=[],
        help="لیست متغیرهای محیطی ضروری، جدا شده با فاصله (مثال: --require API_KEY DB_HOST)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="اگر فعال باشد، حتی WARNING هم باعث خروج با کد خطا می‌شود",
    )

    args = parser.parse_args()

    if not args.settings and not args.env:
        parser.error("حداقل یکی از --settings یا --env باید مشخص شود.")

    try:
        context = build_context(
            settings_path=args.settings,
            env_path=args.env,
            required_env_vars=args.require,
        )
    except FileNotFoundError as e:
        print(f"❌ خطا: {e}", file=sys.stderr)
        sys.exit(2)

    results = run_checks(context)

    print("\n📋 نتایج envcheck:\n")
    for result in results:
        print(result)

    has_error = any(r.severity == Severity.ERROR for r in results)
    has_warning = any(r.severity == Severity.WARNING for r in results)

    print()
    if has_error:
        print("❌ حداقل یک خطای جدی پیدا شد.")
        sys.exit(1)
    elif has_warning and args.strict:
        print("⚠️  حالت strict فعال است و هشدار وجود دارد.")
        sys.exit(1)
    elif has_warning:
        print("⚠️  همه چیز اوکیه ولی چند هشدار وجود داره.")
        sys.exit(0)
    else:
        print("✅ همه چک‌ها موفق بودند!")
        sys.exit(0)


if __name__ == "__main__":
    main()
