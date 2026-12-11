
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


def test_user_can_search_tickets(client, app):
    with app.app_context():
        user = User.query.filter_by(matricule="U001").first()

        ticket1 = Ticket(
            user_id=user.id,
            kind="DEMAND",
            equipment_type="Laptop",
            description="Unique laptop search test",
            priority="HOCH",
            status="OFFEN"
        )

        ticket2 = Ticket(
            user_id=user.id,
            kind="DEMAND",
            equipment_type="PC",
            description="Different computer request",
            priority="MITTEL",
            status="OFFEN"
        )

        db.session.add_all([ticket1, ticket2])
        db.session.commit()

    client.post("/login", data={
        "matricule": "U001",
        "password": "user123"
    })

    response = client.get("/dashboard?q=Unique laptop")

    assert response.status_code == 200
    assert b"Unique laptop search test" in response.data
    assert b"Different computer request" not in response.data


def test_user_can_filter_tickets_by_status_and_priority(client, app):
    with app.app_context():
        user = User.query.filter_by(matricule="U001").first()

        ticket1 = Ticket(
            user_id=user.id,
            kind="DEMAND",
            equipment_type="Laptop",
            description="High priority validated ticket",
            priority="HOCH",
            status="VALIDIERT"
        )

        ticket2 = Ticket(
            user_id=user.id,
            kind="DEMAND",
            equipment_type="PC",
            description="Medium priority open ticket",
            priority="MITTEL",
            status="OFFEN"
        )

        db.session.add_all([ticket1, ticket2])
        db.session.commit()

    client.post("/login", data={
        "matricule": "U001",
        "password": "user123"
    })

    response = client.get(
        "/dashboard?status=VALIDIERT&priority=HOCH"
    )

    assert response.status_code == 200
    assert b"High priority validated ticket" in response.data
    assert b"Medium priority open ticket" not in response.data
