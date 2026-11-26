import io
from pathlib import Path

import pytest

from app.datos.database import db
from app.datos.models import Attachment, DocumentType, Project, ProjectDocumentStatus
from app.negocio.attachment_service import AttachmentService
from app.negocio.common import ValidationError


def _seed_project_and_doc(app):
    with app.app_context():
        p = Project(name="P1", description="D1")
        d = DocumentType(name="Doc1", description="Desc", category="Cat", purpose="Fin", reference_verified=False)
        db.session.add_all([p, d])
        db.session.commit()
        return p.id, d.id


def _pdf_bytes(content=b"demo"):
    return b"%PDF-1.4\n" + content + b"\n%%EOF"


def test_invalid_status_rejected(client, app):
    project_id, doc_id = _seed_project_and_doc(app)
    resp = client.post(f"/verificacion/proyecto/{project_id}/documento/{doc_id}", data={"status": "invalido"}, follow_redirects=True)
    assert "El estado seleccionado no es válido" in resp.get_data(as_text=True)
    with app.app_context():
        st = ProjectDocumentStatus.query.filter_by(project_id=project_id, document_type_id=doc_id).first()
        assert st.status == "pendiente"


def test_pdf_upload_rejects_non_pdf(client, app):
    project_id, doc_id = _seed_project_and_doc(app)
    data = {
        "status": "disponible",
        "attachment": (io.BytesIO(b"not a pdf"), "archivo.pdf", "application/pdf"),
    }
    resp = client.post(
        f"/verificacion/proyecto/{project_id}/documento/{doc_id}",
        data=data,
        content_type="multipart/form-data",
        follow_redirects=True,
    )
    assert "no corresponde a un PDF válido" in resp.get_data(as_text=True)


def test_pdf_upload_rejects_oversize(client, app):
    project_id, doc_id = _seed_project_and_doc(app)
    oversized = b"%PDF-1.4\n" + (b"a" * (10 * 1024 * 1024 + 1)) + b"\n%%EOF"
    data = {
        "status": "disponible",
        "attachment": (io.BytesIO(oversized), "grande.pdf", "application/pdf"),
    }
    resp = client.post(
        f"/verificacion/proyecto/{project_id}/documento/{doc_id}",
        data=data,
        content_type="multipart/form-data",
        follow_redirects=True,
    )
    assert resp.status_code == 413
    html = resp.get_data(as_text=True)
    assert "Archivo demasiado grande" in html
    assert "10 MB" in html


def test_pdf_upload_stores_metadata_and_hash(client, app):
    project_id, doc_id = _seed_project_and_doc(app)
    content = _pdf_bytes(b"contenido")
    data = {
        "status": "disponible",
        "attachment": (io.BytesIO(content), "evidencia.pdf", "application/pdf"),
    }
    resp = client.post(
        f"/verificacion/proyecto/{project_id}/documento/{doc_id}",
        data=data,
        content_type="multipart/form-data",
        follow_redirects=True,
    )
    assert resp.status_code == 200
    with app.app_context():
        st = ProjectDocumentStatus.query.filter_by(project_id=project_id, document_type_id=doc_id).first()
        att = st.attachment
        assert att is not None
        assert att.original_filename == "evidencia.pdf"
        assert att.mime_type == "application/pdf"
        assert att.file_size == len(content)
        assert len(att.sha256_hash) == 64
        assert Path(att.storage_path).exists()


def test_replace_attachment_removes_old_file(client, app):
    project_id, doc_id = _seed_project_and_doc(app)
    first = {"status": "disponible", "attachment": (io.BytesIO(_pdf_bytes(b"uno")), "uno.pdf", "application/pdf")}
    client.post(f"/verificacion/proyecto/{project_id}/documento/{doc_id}", data=first, content_type="multipart/form-data")
    with app.app_context():
        st = ProjectDocumentStatus.query.filter_by(project_id=project_id, document_type_id=doc_id).first()
        old_path = Path(st.attachment.storage_path)
        assert old_path.exists()

    second = {"status": "disponible", "attachment": (io.BytesIO(_pdf_bytes(b"dos")), "dos.pdf", "application/pdf")}
    client.post(f"/verificacion/proyecto/{project_id}/documento/{doc_id}", data=second, content_type="multipart/form-data")
    with app.app_context():
        st = ProjectDocumentStatus.query.filter_by(project_id=project_id, document_type_id=doc_id).first()
        assert st.attachment.original_filename == "dos.pdf"
        assert not old_path.exists()
        assert Path(st.attachment.storage_path).exists()


def test_download_rejects_attachment_outside_upload_folder(client, app):
    project_id, doc_id = _seed_project_and_doc(app)
    outside = Path(app.root_path).parent / "outside.pdf"
    outside.write_bytes(_pdf_bytes(b"fuera"))
    with app.app_context():
        st = ProjectDocumentStatus.query.filter_by(project_id=project_id, document_type_id=doc_id).first()
        if not st:
            st = ProjectDocumentStatus(project_id=project_id, document_type_id=doc_id, status="disponible")
            db.session.add(st)
            db.session.commit()
        db.session.add(Attachment(
            project_document_status_id=st.id,
            original_filename="outside.pdf",
            stored_filename="outside.pdf",
            storage_path=str(outside),
            mime_type="application/pdf",
            file_size=outside.stat().st_size,
            sha256_hash="0" * 64,
        ))
        db.session.commit()

    resp = client.get(f"/verificacion/proyecto/{project_id}/documento/{doc_id}/adjunto", follow_redirects=True)
    assert "Ruta de adjunto inválida" in resp.get_data(as_text=True)


def test_save_attachment_rolls_back_on_db_failure(client, app, monkeypatch):
    project_id, doc_id = _seed_project_and_doc(app)
    with app.app_context():
        st = ProjectDocumentStatus.query.filter_by(project_id=project_id, document_type_id=doc_id).first()
        if st is None:
            st = ProjectDocumentStatus(project_id=project_id, document_type_id=doc_id, status="pendiente")
            db.session.add(st)
            db.session.commit()
        upload_folder = app.config["UPLOAD_FOLDER"]
        before = set(Path(upload_folder).glob("*.pdf")) if Path(upload_folder).exists() else set()

        def fail_save(_attachment):
            raise RuntimeError("fallo db")

        monkeypatch.setattr("app.negocio.attachment_service.AttachmentRepository.save", fail_save)

        class DummyFile:
            filename = "fallo.pdf"
            mimetype = "application/pdf"
            stream = io.BytesIO(_pdf_bytes(b"fallo"))

        with pytest.raises(RuntimeError):
            AttachmentService.save_attachment(st, DummyFile(), upload_folder)

        after = set(Path(upload_folder).glob("*.pdf")) if Path(upload_folder).exists() else set()
        assert before == after
        refreshed = ProjectDocumentStatus.query.filter_by(project_id=project_id, document_type_id=doc_id).first()
        assert refreshed is not None
        assert refreshed.attachment is None
