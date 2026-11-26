from app.datos.database import db
from app.datos.models import DocumentType


def test_catalog_rejects_verified_reference_without_text(client):
    resp = client.post("/catalogo/nuevo", data={
        "name": "Doc",
        "description": "Desc",
        "category": "Cat",
        "purpose": "Fin",
        "normative_reference": "",
        "reference_verified": "on",
    })
    assert resp.status_code == 400
    assert "Para marcar la referencia como verificada" in resp.get_data(as_text=True)


def test_catalog_pending_reference_visible(client, app):
    with app.app_context():
        db.session.add(DocumentType(name="Doc Pendiente", description="D", category="C", purpose="F", normative_reference=None, reference_verified=False))
        db.session.commit()
    resp = client.get("/catalogo/")
    html = resp.get_data(as_text=True)
    assert "Referencia pendiente de validación" in html
    assert "Doc Pendiente" in html
