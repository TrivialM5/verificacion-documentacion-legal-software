from app.datos.repositories import DocumentTypeRepository, ProjectDocumentStatusRepository
from .attachment_service import AttachmentService
from .common import ValidationError

VALID_STATUSES = {"disponible", "pendiente", "no_aplicable"}


class VerificationService:
    @staticmethod
    def get_project_checklist(project_id):
        docs = DocumentTypeRepository.list_all()
        items = []
        for doc in docs:
            status_obj = ProjectDocumentStatusRepository.get_or_create(project_id, doc.id)
            items.append({"document": doc, "status": status_obj})
        return items

    @staticmethod
    def update_status(project_id, document_type_id, new_status, file_storage=None, upload_folder=None, remove_attachment=False):
        if new_status not in VALID_STATUSES:
            raise ValidationError("El estado seleccionado no es válido.")

        status_obj = ProjectDocumentStatusRepository.get_or_create(project_id, document_type_id)
        status_obj.status = new_status
        ProjectDocumentStatusRepository.save(status_obj)

        if remove_attachment:
            AttachmentService.delete_attachment(status_obj, upload_folder)

        if file_storage and file_storage.filename:
            AttachmentService.save_attachment(status_obj, file_storage, upload_folder)
        return status_obj

    @staticmethod
    def calculate_completion(items):
        applicable = [i for i in items if i["status"].status != "no_aplicable"]
        if not applicable:
            return {"percentage": None, "label": "Sin documentos aplicables", "available": 0, "applicable": 0}
        available = len([i for i in applicable if i["status"].status == "disponible"])
        total = len(applicable)
        percentage = round((available / total) * 100, 2)
        return {"percentage": percentage, "label": f"{percentage:.2f}%", "available": available, "applicable": total}

    @staticmethod
    def pending_summary(items):
        return [i for i in items if i["status"].status == "pendiente"]
