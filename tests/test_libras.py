import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from libras_essencial.core import ALFABETO, SINAIS, buscar, categorias, demo, grafico_svg, quiz, soletrar
from libras_essencial.server import criar_servidor
from libras_essencial.web import pagina


class TestNucleo(unittest.TestCase):
    def test_alfabeto_completo(self):
        self.assertEqual(len(ALFABETO), 26)
        self.assertEqual(sorted(ALFABETO), [chr(c) for c in range(ord("A"), ord("Z") + 1)])

    def test_sinais_tem_categoria_e_descricao(self):
        self.assertGreaterEqual(len(SINAIS), 25)
        for nome, categoria, descricao, contexto in SINAIS:
            self.assertTrue(nome and categoria and len(descricao) > 20 and contexto)

    def test_buscar_sem_acento(self):
        nomes = [a["nome"] for a in buscar("obrigado")]
        self.assertIn("Obrigado(a)", nomes)
        self.assertTrue(buscar("agua"))  # Água, sem acento na busca
        self.assertEqual(buscar(""), [])
        self.assertEqual(buscar("xyzzy-inexistente"), [])

    def test_soletrar(self):
        self.assertEqual([l["letra"] for l in soletrar("Libras")], list("LIBRAS"))
        self.assertEqual(soletrar("a b")[1]["letra"], "␣")

    def test_categorias_somam_sinais(self):
        self.assertEqual(sum(categorias().values()), len(SINAIS))

    def test_quiz_deterministico(self):
        q1, q2 = quiz(), quiz()
        self.assertEqual(q1, q2)
        self.assertEqual(len(q1), 5)
        for pergunta in q1:
            self.assertIn(pergunta["resposta"], pergunta["opcoes"])
            self.assertEqual(len(pergunta["opcoes"]), 3)

    def test_demo_deterministica_e_ressalva(self):
        self.assertEqual(demo(), demo())
        self.assertIn("comunidade surda", demo()["ressalva"])

    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertTrue(grafico_svg().startswith("<svg"))


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, rota):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{rota}", timeout=5) as r:
            return r.status, r.read().decode()

    def test_health(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo), {"ok": True, "agente": "ara158", "porta": 1580})

    def test_demo_api(self):
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["agente"], "ara158")

    def test_pagina(self):
        _, corpo = self._get("/")
        self.assertIn("Libras Essencial", corpo)
        self.assertIn("comunidade surda", corpo)
        self.assertEqual(corpo, pagina())

    def test_post_buscar_e_soletrar(self):
        for rota, dados, chave in [
            ("/api/buscar", {"termo": "ajuda"}, "resultados"),
            ("/api/soletrar", {"palavra": "Oi"}, "letras"),
        ]:
            req = urllib.request.Request(
                f"http://127.0.0.1:{self.porta}{rota}",
                data=json.dumps(dados).encode(),
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=5) as r:
                self.assertTrue(json.loads(r.read())[chave])


if __name__ == "__main__":
    unittest.main()
