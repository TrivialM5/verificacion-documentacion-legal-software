from app.datos.repositories import ProjectRepository
from .common import ValidationError


class ProjectService:
    @staticmethod
    def list_projects():
        return ProjectRepository.list_all()

    @staticmethod
    def get_project(project_id):
        return ProjectRepository.get_by_id(project_id)

    @staticmethod
    def create_project(name, description):
        name = (name or "").strip()
        description = (description or "").strip()
        if not name:
            raise ValidationError("El nombre del proyecto es obligatorio.")
        if not description:
            raise ValidationError("La descripción del proyecto es obligatoria.")
        return ProjectRepository.create(name=name, description=description)
