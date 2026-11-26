from pathlib import Path

from flask import Flask, redirect, render_template, url_for

from .config import Config, INSTANCE_DIR
from .datos.database import db
from .datos.seed import seed_demo_data


def create_app(test_config=None):
    app = Flask(
        __name__,
        template_folder="presentacion/templates",
        static_folder="presentacion/static",
    )
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)

    db.init_app(app)

    from .presentacion.routes.proyectos import proyectos_bp
    from .presentacion.routes.catalogo import catalogo_bp
    from .presentacion.routes.verificacion import verificacion_bp

    app.register_blueprint(proyectos_bp)
    app.register_blueprint(catalogo_bp)
    app.register_blueprint(verificacion_bp)

    @app.route("/")
    def inicio():
        return redirect(url_for("proyectos.lista"))

    @app.errorhandler(413)
    def archivo_demasiado_grande(_error):
        return render_template("413.html"), 413

    with app.app_context():
        db.create_all()
        if not app.config.get("TESTING"):
            seed_demo_data()

    return app
