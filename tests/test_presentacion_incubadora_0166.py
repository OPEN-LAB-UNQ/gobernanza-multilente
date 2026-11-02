"""0.10.66: la presentación muestra los dos ejes y el nombre «Gobernanza Multilente e Incubadora» es el mismo en
cada superficie pública; «Gobernanza Multilente» sigue nombrando la revisión de informes."""
from pathlib import Path

from fastapi.testclient import TestClient

from core.auth import login_html
from main import LANDING_NAV, app

NOMBRE = "Gobernanza Multilente e Incubadora"
STATIC = Path(__file__).resolve().parents[1] / "static"
client = TestClient(app)


def test_presentacion_muestra_los_dos_ejes_y_la_incubadora():
    html = client.get("/presentacion").text
    assert f"<span>{NOMBRE}</span>" in html
    assert f"<strong>{NOMBRE}</strong> · Concreta. Honesta. Humana." in html  # el pie, igual que el encabezado
    assert html.index('id="video"') < html.index('id="ejes"') < html.index('id="sintesis"')  # video primero (0.10.41.7)
    assert html.index('id="probalo"') < html.index('id="incubadora"') < html.index('id="uso"')
    assert 'href="#incubadora"' in LANDING_NAV and LANDING_NAV.index("#incubadora") < LANDING_NAV.index("#criterio")
    for criterio in ("problema", "usuarios", "evidencia", "datos", "flujo actual", "rol de la IA", "supervisión",
                     "riesgos", "indicador", "próximo paso"):
        assert criterio in html, criterio
    seccion = html[html.index('id="incubadora"'):html.index('id="uso"')]
    for texto in ("un segundo modelo verifica cada cita", "la IA nunca emite un sello", "su propia votación",
                  "no recibe archivos", "La tutoría usa OpenAI", "/privacidad#proveedores"):
        assert texto in seccion, texto
    assert "¿Tiene informes cerrados" not in html and "¿Tenés informes cerrados" in html


def test_el_nombre_es_el_mismo_en_acceso_aplicacion_privacidad_y_api():
    acceso = login_html()
    assert f"<title>{NOMBRE} · acceso</title>" in acceso and f"<h1>{NOMBRE}</h1>" in acceso
    assert f"Conocer {NOMBRE}" in acceso
    indice = (STATIC / "index.html").read_text(encoding="utf-8")
    assert f"<title>{NOMBRE}</title>" in indice and f"<h1>{NOMBRE}</h1>" in indice
    privacidad = client.get("/privacidad").text
    assert f"{NOMBRE} · privacidad" in privacidad and f"responsable de {NOMBRE}" in privacidad
    assert app.title == NOMBRE


def test_multilente_sigue_nombrando_la_revision_de_informes():
    assert "<title>Ficha técnica · Gobernanza Multilente</title>" in client.get("/detalle").text
    assert "(charla)</title>" in client.get("/multilente").text
