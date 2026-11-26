from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.negocio.catalog_service import CatalogService
from app.negocio.common import ValidationError

catalogo_bp = Blueprint("catalogo", __name__, url_prefix="/catalogo")


@catalogo_bp.route("/")
def lista():
    documentos = CatalogService.list_document_types()
    return render_template("catalogo/lista.html", documentos=documentos)


@catalogo_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        try:
            CatalogService.create_document_type(request.form)
            flash("Tipo de documento creado correctamente.", "success")
            return redirect(url_for("catalogo.lista"))
        except ValidationError as e:
            flash(str(e), "error")
            return render_template("catalogo/formulario.html", documento=request.form, modo="nuevo"), 400
    return render_template("catalogo/formulario.html", documento={}, modo="nuevo")


@catalogo_bp.route("/<int:document_type_id>/editar", methods=["GET", "POST"])
def editar(document_type_id):
    doc = CatalogService.get_document_type(document_type_id)
    if not doc:
        flash("El tipo de documento no existe.", "error")
        return redirect(url_for("catalogo.lista"))
    if request.method == "POST":
        try:
            CatalogService.update_document_type(document_type_id, request.form)
            flash("Tipo de documento actualizado correctamente.", "success")
            return redirect(url_for("catalogo.lista"))
        except ValidationError as e:
            flash(str(e), "error")
            data = dict(request.form)
            data["id"] = document_type_id
            return render_template("catalogo/formulario.html", documento=data, modo="editar"), 400
    return render_template("catalogo/formulario.html", documento=doc, modo="editar")


@catalogo_bp.route("/<int:document_type_id>/eliminar", methods=["POST"])
def eliminar(document_type_id):
    try:
        CatalogService.delete_document_type(document_type_id)
        flash("Tipo de documento eliminado.", "success")
    except ValidationError as e:
        flash(str(e), "error")
    return redirect(url_for("catalogo.lista"))
