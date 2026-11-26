from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.negocio.project_service import ProjectService
from app.negocio.common import ValidationError

proyectos_bp = Blueprint("proyectos", __name__, url_prefix="/proyectos")


@proyectos_bp.route("/")
def lista():
    proyectos = ProjectService.list_projects()
    return render_template("proyectos/lista.html", proyectos=proyectos)


@proyectos_bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        try:
            ProjectService.create_project(request.form.get("name"), request.form.get("description"))
            flash("Proyecto registrado correctamente.", "success")
            return redirect(url_for("proyectos.lista"))
        except ValidationError as e:
            flash(str(e), "error")
            return render_template("proyectos/nuevo.html", name=request.form.get("name", ""), description=request.form.get("description", "")), 400
    return render_template("proyectos/nuevo.html")
