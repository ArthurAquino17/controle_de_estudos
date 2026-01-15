"""Local shim for Buildozer on Python 3.13."""

try:
    from setuptools._distutils.version import LooseVersion  # type: ignore
except Exception as exc:  # noqa: BLE001
    raise ImportError("setuptools._distutils is required for LooseVersion") from exc

__all__ = ["LooseVersion"]
