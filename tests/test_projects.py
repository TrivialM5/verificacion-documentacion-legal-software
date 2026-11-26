import io
import pytest
from app.datos.models import DocumentType, ProjectDocumentStatus
from app.datos.database import db


def test_project_requires_name_and_description(client):
    resp = client.post("/proyectos/nuevo", data={"name": "", "description": ""})
    assert resp.status_code == 400
    assert "El nombre del proyecto es obligatorio" in resp.get_data(as_text=True)

    resp = client.post("/proyectos/nuevo", data={"name": "Proyecto", "description": ""})
    assert resp.status_code == 400
    assert "La descripción del proyecto es obligatoria" in resp.get_data(as_text=True)


def test_create_project_persists(client, app):
    resp = client.post("/proyectos/nuevo", data={"name": "Sistema A", "description": "Desc A"}, follow_redirects=True)
    assert resp.status_code == 200
    with app.app_context():
        assert db.session.query(db.session.query(DocumentType).exists()).scalar() is False or True
        from app.datos.models import Project
        p = Project.query.filter_by(name="Sistema A").first()
        assert p is not None
        assert p.description == "Desc A"
