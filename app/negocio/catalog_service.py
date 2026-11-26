from app.datos.repositories import DocumentTypeRepository
from .common import ValidationError


class CatalogService:
    @staticmethod
    def list_document_types():
        return DocumentTypeRepository.list_all()

    @staticmethod
    def get_document_type(document_type_id):
        return DocumentTypeRepository.get_by_id(document_type_id)

    @staticmethod
    def _normalize_payload(data):
        payload = {
            "name": (data.get("name") or "").strip(),
            "description": (data.get("description") or "").strip(),
            "category": (data.get("category") or "").strip(),
            "purpose": (data.get("purpose") or "").strip(),
            "normative_reference": (data.get("normative_reference") or "").strip() or None,
            "reference_verified": str(data.get("reference_verified") or "").lower() in {"1", "true", "on", "si", "sí"},
            "is_demo": str(data.get("is_demo") or "").lower() in {"1", "true", "on", "si", "sí"},
        }
        required = ["name", "description", "category", "purpose"]
        labels = {
            "name": "El nombre",
            "description": "La descripción",
            "category": "La categoría",
            "purpose": "La finalidad",
        }
        for field in required:
            if not payload[field]:
                raise ValidationError(f"{labels[field]} del documento es obligatoria.")
        if payload["reference_verified"] and not payload["normative_reference"]:
            raise ValidationError("Para marcar la referencia como verificada debe ingresar el texto de la referencia.")
        if not payload["reference_verified"]:
            # Se conserva el texto opcional, pero la UI lo mostrará como pendiente de validación.
            pass
        return payload

    @staticmethod
    def create_document_type(data):
        payload = CatalogService._normalize_payload(data)
        return DocumentTypeRepository.create(**payload)

    @staticmethod
    def update_document_type(document_type_id, data):
        doc = DocumentTypeRepository.get_by_id(document_type_id)
        if not doc:
            raise ValidationError("El tipo de documento no existe.")
        payload = CatalogService._normalize_payload(data)
        return DocumentTypeRepository.update(doc, **payload)

    @staticmethod
    def delete_document_type(document_type_id):
        doc = DocumentTypeRepository.get_by_id(document_type_id)
        if not doc:
            raise ValidationError("El tipo de documento no existe.")
        DocumentTypeRepository.delete(doc)
