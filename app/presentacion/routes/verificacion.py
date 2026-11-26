from pathlib import Path

from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, send_file, url_for
from werkzeug.exceptions import RequestEntityTooLarge

from app.datos.repositories import ProjectDocumentStatusRepository
from app.negocio.attachment_service import AttachmentService
from app.negocio.common import ValidationError
from app.negocio.project_service import ProjectService
from app.negocio.verification_service import VerificationService

verificacion_bp = Blueprint("verificacion", __name__, url_prefix="/verificacion")


@verificacion_bp.route("/proyecto/<int:project_id>")
def detalle(project_id):
    project = ProjectService.get_project(project_id)
    if not project:
        flash("El proyecto no existe.", "error")
        return redirect(url_for("proyectos.lista"))
    items = VerificationService.get_project_checklist(project_id)
    completion = VerificationService.calculate_completion(items)
    pendientes = VerificationService.pending_summary(items)
    return render_template(
        "verificacion/detalle.html",
        proyecto=project,
        items=items,
        completion=completion,
        pendientes=pendientes,
    )


@verificacion_bp.route("/proyecto/<int:project_id>/documento/<int:document_type_id>", methods=["POST"])
def actualizar(project_id, document_type_id):
    project = ProjectService.get_project(project_id)
    if not project:
        flash("El proyecto no existe.", "error")
        return redirect(url_for("proyectos.lista"))
    try:
        VerificationService.update_status(
            project_id=project_id,
            document_type_id=document_type_id,
            new_status=request.form.get("status"),
            file_storage=request.files.get("attachment"),
            upload_folder=current_app.config["UPLOAD_FOLDER"],
            remove_attachment=bool(request.form.get("remove_attachment")),
        )
        flash("Estado documental actualizado correctamente.", "success")
    except ValidationError as e:
        flash(str(e), "error")
    except RequestEntityTooLarge:
        abort(413)
    except Exception:
        current_app.logger.exception("Error al actualizar estado documental")
        flash("Ocurrió un error al procesar la solicitud.", "error")
    return redirect(url_for("verificacion.detalle", project_id=project_id))


@verificacion_bp.route("/proyecto/<int:project_id>/documento/<int:document_type_id>/adjunto")
def descargar_adjunto(project_id, document_type_id):
    status_obj = ProjectDocumentStatusRepository.get(project_id, document_type_id)
    if not status_obj or not status_obj.attachment:
        flash("No hay adjunto disponible para este documento.", "error")
        return redirect(url_for("verificacion.detalle", project_id=project_id))
    try:
        path = AttachmentService.get_safe_attachment_path(
            status_obj.attachment, current_app.config["UPLOAD_FOLDER"]
        )
    except ValidationError:
        flash("Ruta de adjunto inválida.", "error")
        return redirect(url_for("verificacion.detalle", project_id=project_id))
    if not path.exists():
        flash("El archivo adjunto no se encontró en el almacenamiento local.", "error")
        return redirect(url_for("verificacion.detalle", project_id=project_id))
    return send_file(path, as_attachment=True, download_name=status_obj.attachment.original_filename)
