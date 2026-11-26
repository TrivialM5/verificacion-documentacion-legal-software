from .database import db
from .models import Attachment, DocumentType, Project, ProjectDocumentStatus


class ProjectRepository:
    @staticmethod
    def list_all():
        return Project.query.order_by(Project.created_at.desc(), Project.id.desc()).all()

    @staticmethod
    def get_by_id(project_id):
        return db.session.get(Project, project_id)

    @staticmethod
    def create(name, description):
        project = Project(name=name.strip(), description=description.strip())
        db.session.add(project)
        db.session.commit()
        return project


class DocumentTypeRepository:
    @staticmethod
    def list_all():
        return DocumentType.query.order_by(DocumentType.category.asc(), DocumentType.name.asc()).all()

    @staticmethod
    def get_by_id(document_type_id):
        return db.session.get(DocumentType, document_type_id)

    @staticmethod
    def create(**kwargs):
        doc = DocumentType(**kwargs)
        db.session.add(doc)
        db.session.commit()
        return doc

    @staticmethod
    def update(document_type, **kwargs):
        for key, value in kwargs.items():
            setattr(document_type, key, value)
        db.session.commit()
        return document_type

    @staticmethod
    def delete(document_type):
        db.session.delete(document_type)
        db.session.commit()


class ProjectDocumentStatusRepository:
    @staticmethod
    def get_or_create(project_id, document_type_id):
        status = ProjectDocumentStatus.query.filter_by(
            project_id=project_id, document_type_id=document_type_id
        ).first()
        if status:
            return status
        status = ProjectDocumentStatus(
            project_id=project_id, document_type_id=document_type_id, status="pendiente"
        )
        db.session.add(status)
        db.session.commit()
        return status

    @staticmethod
    def get_for_project(project_id):
        return (
            ProjectDocumentStatus.query.filter_by(project_id=project_id)
            .join(DocumentType)
            .order_by(DocumentType.category.asc(), DocumentType.name.asc())
            .all()
        )

    @staticmethod
    def get(project_id, document_type_id):
        return ProjectDocumentStatus.query.filter_by(
            project_id=project_id, document_type_id=document_type_id
        ).first()

    @staticmethod
    def save(status_obj):
        db.session.add(status_obj)
        db.session.commit()
        return status_obj


class AttachmentRepository:
    @staticmethod
    def get_by_status_id(status_id):
        return Attachment.query.filter_by(project_document_status_id=status_id).first()

    @staticmethod
    def save(attachment):
        db.session.add(attachment)
        db.session.commit()
        return attachment

    @staticmethod
    def delete(attachment):
        db.session.delete(attachment)
        db.session.commit()
