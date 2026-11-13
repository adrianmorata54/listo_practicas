def test_405_error_page(client):
    response = client.get("/auth/logout")
    html = response.get_data(as_text=True)
    assert response.status_code == 405
    assert "Esa dirección no admite este método." in html
