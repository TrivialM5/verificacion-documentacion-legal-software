from app.negocio.verification_service import VerificationService


class Obj:
    def __init__(self, status):
        self.status = status


def test_completion_excludes_not_applicable():
    items = [
        {"status": Obj("disponible")},
        {"status": Obj("pendiente")},
        {"status": Obj("no_aplicable")},
    ]
    result = VerificationService.calculate_completion(items)
    assert result["applicable"] == 2
    assert result["available"] == 1
    assert result["percentage"] == 50.0


def test_completion_no_applicable_docs():
    items = [{"status": Obj("no_aplicable")}]
    result = VerificationService.calculate_completion(items)
    assert result["percentage"] is None
    assert result["label"] == "Sin documentos aplicables"
