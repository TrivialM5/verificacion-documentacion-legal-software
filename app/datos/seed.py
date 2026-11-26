from app.datos.database import db
from app.datos.models import DocumentType, Project, ProjectDocumentStatus


DEMO_DOCS = [
    {
        "name": "Política de tratamiento de datos (DEMO)",
        "description": "Documento demostrativo para registrar prácticas de tratamiento de datos personales en un proyecto de software.",
        "category": "Privacidad",
        "purpose": "Ejemplo de control documental. No implica obligación legal automática.",
        "normative_reference": None,
        "reference_verified": False,
        "is_demo": True,
    },
    {
        "name": "Términos y condiciones de uso (DEMO)",
        "description": "Documento demostrativo sobre condiciones de uso de un software.",
        "category": "Contractual",
        "purpose": "Ejemplo configurable para revisión interna del equipo.",
        "normative_reference": "Referencia interna validada por el usuario (DEMO)",
        "reference_verified": True,
        "is_demo": True,
    },
]


def seed_demo_data(force=False):
    if not force and (Project.query.first() or DocumentType.query.first()):
        return False

    demo_project = Project(
        name="Proyecto Demo - Portal Interno",
        description="Proyecto demostrativo para visualizar el funcionamiento del sistema. No representa un caso legal real.",
    )
    db.session.add(demo_project)
    db.session.flush()

    for doc_data in DEMO_DOCS:
        doc = DocumentType(**doc_data)
        db.session.add(doc)
        db.session.flush()
        db.session.add(
            ProjectDocumentStatus(
                project_id=demo_project.id,
                document_type_id=doc.id,
                status="pendiente",
            )
        )

    db.session.commit()
    return True
