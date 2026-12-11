from .base import DataUnavailable, Provider, RawCompany, build_snapshot  # noqa: F401


def get_provider(name: str, path: str | None = None) -> Provider:
    if name == "sec":
        from .sec import SecProvider
        return SecProvider()
    if name == "yf":
        from .yf import YFinanceProvider
        return YFinanceProvider()
    if name == "json":
        from .jsonfile import JsonProvider
        if not path:
            raise DataUnavailable("--data PATH is required with --provider json")
        return JsonProvider(path)
    raise DataUnavailable(f"unknown provider {name}")
