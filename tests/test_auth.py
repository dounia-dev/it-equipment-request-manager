
from models import db, User, Ticket


def test_login_success(client):
    response = client.post("/login", data={
        "matricule": "U001",
        "password": "user123"
    })

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/dashboard")


def test_login_failure(client):
    response = client.post("/login", data={
        "matricule": "U001",
        "password": "wrongpassword"
    })

    assert response.status_code == 200
    assert b"Matricule oder Passwort falsch." in response.data


def test_user_cannot_validate_ticket(client, app):
    with app.app_context():
        user = User.query.filter_by(matricule="U001").first()

        ticket = Ticket(
            user_id=user.id,
            kind="DEMAND",
            equipment_type="Laptop",
            description="User validation test",
            priority="MITTEL",
            status="OFFEN"
        )

        db.session.add(ticket)
        db.session.commit()
        ticket_id = ticket.id

    client.post("/login", data={
        "matricule": "U001",
        "password": "user123"
    })

    response = client.post(f"/tickets/{ticket_id}/validate")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/dashboard")

    with app.app_context():
        ticket = db.session.get(Ticket, ticket_id)
        assert ticket.status == "OFFEN"


def test_admin_can_validate_ticket(client, app):
    with app.app_context():
        user = User.query.filter_by(matricule="U001").first()

        ticket = Ticket(
            user_id=user.id,
            kind="DEMAND",
            equipment_type="Laptop",
            description="Admin validation test",
            priority="MITTEL",
            status="OFFEN"
        )

        db.session.add(ticket)
        db.session.commit()
        ticket_id = ticket.id

    client.post("/login", data={
        "matricule": "A001",
        "password": "admin123"
    })

    response = client.post(f"/tickets/{ticket_id}/validate")

    assert response.status_code == 302

    with app.app_context():
        ticket = db.session.get(Ticket, ticket_id)
        assert ticket.status == "VALIDIERT"


def test_supplier_can_deliver_ticket(client, app):
    with app.app_context():
        user = User.query.filter_by(matricule="U001").first()

        ticket = Ticket(
            user_id=user.id,
            kind="DEMAND",
            equipment_type="Laptop",
            description="Test supplier ticket",
            priority="MITTEL",
            status="VALIDIERT"
        )

        db.session.add(ticket)
        db.session.commit()
        ticket_id = ticket.id

    client.post("/login", data={
        "matricule": "S001",
        "password": "supplier123"
    })

    response = client.post(f"/tickets/{ticket_id}/deliver")

    assert response.status_code == 302

    with app.app_context():
        ticket = db.session.get(Ticket, ticket_id)
        assert ticket.status == "GELIEFERT"


def test_supplier_cannot_deliver_open_ticket(client, app):
    with app.app_context():
        user = User.query.filter_by(matricule="U001").first()

        ticket = Ticket(
            user_id=user.id,
            kind="DEMAND",
            equipment_type="Laptop",
            description="Test ticket",
            priority="MITTEL",
            status="OFFEN"
        )

        db.session.add(ticket)
        db.session.commit()
        ticket_id = ticket.id

    client.post("/login", data={
        "matricule": "S001",
        "password": "supplier123"
    })

    response = client.post(f"/tickets/{ticket_id}/deliver")

    assert response.status_code == 302

    with app.app_context():
        ticket = db.session.get(Ticket, ticket_id)
        assert ticket.status == "OFFEN"


def test_user_cannot_view_another_users_ticket(client, app):
    with app.app_context():
        other_user = User(
            matricule="U002",
            name="Another User",
            role="USER"
        )
        other_user.set_password("user456")

        db.session.add(other_user)
        db.session.commit()

        ticket = Ticket(
            user_id=other_user.id,
            kind="DEMAND",
            equipment_type="Laptop",
            description="Private ticket",
            priority="MITTEL",
            status="OFFEN"
        )

        db.session.add(ticket)
        db.session.commit()
        ticket_id = ticket.id

    client.post("/login", data={
        "matricule": "U001",
        "password": "user123"
    })

    response = client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/dashboard")

def test_csrf_rejects_post_without_token(client, app):
    app.config["WTF_CSRF_ENABLED"] = True

    response = client.post("/login", data={
        "matricule": "U001",
        "password": "user123"
    })

    assert response.status_code == 400