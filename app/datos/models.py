from datetime import datetime
from .database import db


class Project(db.Model):
    __tablename__ = "projects"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    statuses = db.relationship("ProjectDocumentStatus", back_populates="project", cascade="all, delete-orphan")


class DocumentType(db.Model):
    __tablename__ = "document_types"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(120), nullable=False)
    purpose = db.Column(db.Text, nullable=False)
    normative_reference = db.Column(db.Text, nullable=True)
    reference_verified = db.Column(db.Boolean, default=False, nullable=False)
    is_demo = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    statuses = db.relationship("ProjectDocumentStatus", back_populates="document_type", cascade="all, delete-orphan")


class ProjectDocumentStatus(db.Model):
    __tablename__ = "project_document_status"
    __table_args__ = (db.UniqueConstraint("project_id", "document_type_id", name="uq_project_document"),)

    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    document_type_id = db.Column(db.Integer, db.ForeignKey("document_types.id"), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="pendiente")
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    project = db.relationship("Project", back_populates="statuses")
    document_type = db.relationship("DocumentType", back_populates="statuses")
    attachment = db.relationship("Attachment", back_populates="project_document_status", uselist=False, cascade="all, delete-orphan")


class Attachment(db.Model):
    __tablename__ = "attachments"

    id = db.Column(db.Integer, primary_key=True)
    project_document_status_id = db.Column(db.Integer, db.ForeignKey("project_document_status.id"), nullable=False, unique=True)
    original_filename = db.Column(db.String(255), nullable=False)
    stored_filename = db.Column(db.String(255), nullable=False)
    storage_path = db.Column(db.String(500), nullable=False)
    mime_type = db.Column(db.String(100), nullable=False)
    file_size = db.Column(db.Integer, nullable=False)
    sha256_hash = db.Column(db.String(64), nullable=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    project_document_status = db.relationship("ProjectDocumentStatus", back_populates="attachment")
