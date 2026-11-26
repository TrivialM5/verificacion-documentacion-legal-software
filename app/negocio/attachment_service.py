import hashlib
import os
import uuid
from pathlib import Path

from werkzeug.utils import secure_filename

from app.datos.database import db
from app.datos.models import Attachment
from app.datos.repositories import AttachmentRepository
from .common import ValidationError

ALLOWED_MIME = {"application/pdf"}
MAX_FILE_SIZE = 10 * 1024 * 1024


def _resolve_upload_folder(upload_folder):
    upload_path = Path(upload_folder).resolve()
    upload_path.mkdir(parents=True, exist_ok=True)
    return upload_path


def _safe_storage_path(storage_path, upload_folder):
    upload_path = _resolve_upload_folder(upload_folder)
    path = Path(storage_path).resolve()
    if upload_path not in path.parents and path != upload_path:
        raise ValidationError("Ruta de adjunto inválida.")
    return path


def _is_pdf_content(file_storage):
    head = file_storage.stream.read(5)
    file_storage.stream.seek(0)
    return head == b"%PDF-"


class AttachmentService:
    @staticmethod
    def validate_pdf(file_storage):
        if not file_storage or not file_storage.filename:
            return None
        filename = secure_filename(file_storage.filename)
        if not filename.lower().endswith(".pdf"):
            raise ValidationError("Solo se permiten archivos PDF.")
        file_storage.stream.seek(0, os.SEEK_END)
        size = file_storage.stream.tell()
        file_storage.stream.seek(0)
        if size > MAX_FILE_SIZE:
            raise ValidationError("El archivo PDF supera el límite máximo de 10 MB.")
        if (file_storage.mimetype or "").lower() not in ALLOWED_MIME:
            raise ValidationError("El tipo MIME del archivo no es válido para PDF.")
        if not _is_pdf_content(file_storage):
            raise ValidationError("El contenido del archivo no corresponde a un PDF válido.")
        return {"filename": filename, "size": size}

    @staticmethod
    def save_attachment(status_obj, file_storage, upload_folder):
        info = AttachmentService.validate_pdf(file_storage)
        if not info:
            return None

        upload_path = _resolve_upload_folder(upload_folder)

        stored_filename = f"{uuid.uuid4().hex}.pdf"
        absolute_path = upload_path / stored_filename
        sha256 = hashlib.sha256()
        file_storage.stream.seek(0)

        existing = AttachmentRepository.get_by_status_id(status_obj.id)
        old_path = None
        if existing and existing.storage_path:
            try:
                old_path = _safe_storage_path(existing.storage_path, upload_folder)
            except ValidationError:
                old_path = None

        try:
            with open(absolute_path, "wb") as f:
                while True:
                    chunk = file_storage.stream.read(8192)
                    if not chunk:
                        break
                    sha256.update(chunk)
                    f.write(chunk)

            metadata = {
                "project_document_status_id": status_obj.id,
                "original_filename": info["filename"],
                "stored_filename": stored_filename,
                "storage_path": str(absolute_path),
                "mime_type": "application/pdf",
                "file_size": info["size"],
                "sha256_hash": sha256.hexdigest(),
            }
            if existing:
                for k, v in metadata.items():
                    setattr(existing, k, v)
                attachment = AttachmentRepository.save(existing)
            else:
                attachment = AttachmentRepository.save(Attachment(**metadata))

            if old_path and old_path.exists() and old_path != absolute_path:
                old_path.unlink()
            return attachment
        except Exception:
            db.session.rollback()
            if absolute_path.exists():
                absolute_path.unlink()
            raise

    @staticmethod
    def delete_attachment(status_obj, upload_folder=None):
        existing = AttachmentRepository.get_by_status_id(status_obj.id)
        if not existing:
            return
        path = None
        if existing.storage_path:
            if upload_folder:
                try:
                    path = _safe_storage_path(existing.storage_path, upload_folder)
                except ValidationError:
                    path = None
            else:
                path = Path(existing.storage_path)
        AttachmentRepository.delete(existing)
        if path and path.exists():
            path.unlink()

    @staticmethod
    def get_safe_attachment_path(attachment, upload_folder):
        if not attachment or not attachment.storage_path:
            return None
        return _safe_storage_path(attachment.storage_path, upload_folder)
