"""Les règles d'accès du portail, écrites sous forme de tests."""

import pytest

from campus.app import app


@pytest.fixture
def client():
    return app.test_client()


def test_awa_lit_son_propre_devoir(client):
    client.get("/connexion/awa")
    assert client.get("/devoirs/101").status_code == 200


def test_un_visiteur_non_connecte_est_refuse(client):
    assert client.get("/devoirs/101").status_code == 401


def test_awa_ne_lit_pas_le_devoir_de_binta(client):
    client.get("/connexion/awa")
    reponse = client.get("/devoirs/102")
    assert reponse.status_code == 403, "FAILLE : Awa lit le devoir de Binta"
