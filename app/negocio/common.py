from dataclasses import dataclass


class ValidationError(ValueError):
    pass


@dataclass
class ServiceResult:
    ok: bool
    message: str = ""
    data: object = None
