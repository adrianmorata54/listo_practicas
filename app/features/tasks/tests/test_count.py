"""Tests de /tasks/count."""

from app.features.tasks import services


def test_count_requires_login(client):
    assert client.get("/tasks/count").status_code == 302


def test_count_pending_by_default(logged_client, user):
    services.create_task(user, "Una")
    services.toggle_task(services.create_task(user, "Otra"))
    assert logged_client.get("/tasks/count").get_data(as_text=True) == "1 de 2"


def test_count_done(logged_client, user):
    services.create_task(user, "Una")
    services.toggle_task(services.create_task(user, "Otra"))
    services.toggle_task(services.create_task(user, "Otra más"))
    assert logged_client.get("/tasks/count?state=done").get_data(as_text=True) == "2 de 3"


def test_count_all(logged_client, user):
    services.create_task(user, "Una")
    services.toggle_task(services.create_task(user, "Otra"))
    services.toggle_task(services.create_task(user, "Otra más"))
    assert logged_client.get("/tasks/count?state=all").get_data(as_text=True) == "3 de 3"


def test_count_error_state(logged_client, user):
    services.create_task(user, "Una")
    services.toggle_task(services.create_task(user, "Otra"))
    services.toggle_task(services.create_task(user, "Otra más"))
    response = logged_client.get("/tasks/count?state=raro")
    assert response.get_data(as_text=True) == "Estado no válido: usa pending, done o all."
    assert response.status_code == 400


