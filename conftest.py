import pytest
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

from app import app as flask_app
from models import db, User


@pytest.fixture
def app():
    flask_app.config.update({
        "TESTING": True,
        "WTF_CSRF_ENABLED": False,
    })

    with flask_app.app_context():

        original_engine = db.engines[None]

        test_engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool
        )

        db.engines[None] = test_engine

        try:
            db.create_all()

            test_users = [
                ("U001", "Test User", "user123", "USER"),
                ("A001", "Test Admin", "admin123", "ADMIN"),
                ("S001", "Test Supplier", "supplier123", "SUPPLIER"),
            ]

            for matricule, name, password, role in test_users:
                user = User(
                    matricule=matricule,
                    name=name,
                    role=role
                )
                user.set_password(password)
                db.session.add(user)

            db.session.commit()

            yield flask_app

            db.session.remove()
            db.drop_all()

        finally:
            db.session.remove()
            test_engine.dispose()
            db.engines[None] = original_engine


@pytest.fixture
def client(app):
    return app.test_client()