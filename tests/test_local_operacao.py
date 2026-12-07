from contextlib import closing
import sqlite3
import unittest

from local_operacao import FONTES, avaliar, consultar, indexar, resposta, rodar

class LocalOperationTests(unittest.TestCase):
    def test_search_excludes_other_accounts_and_old_versions(self):
        with closing(sqlite3.connect(":memory:")) as db:
            indexar(db, FONTES)
            found = consultar(db, "norte", "estudio", 'criativos "OR" cinco')
            self.assertEqual([item["fonte"] for item in found], ["norte-contrato"])
            self.assertFalse(consultar(db, "fora", "estudio", "criativos"))

    def test_three_operators(self):
        self.assertEqual(rodar("estudio")["proximo"], "aguardar_aceite")
        self.assertEqual(rodar("saas")["fontes"][0]["fonte"], "farol-ajuda")
        self.assertEqual(rodar("creator")["bloqueios"], ["foto-cliente"])

    def test_support_with_unverified_customer(self):
        result = resposta("saas", {"titular_verificado": False, "tipo": "exportacao"},
                           [{"fonte": "farol-ajuda"}])
        self.assertEqual(result, {"proximo": "triagem_humana", "fontes": []})

    def test_benchmark_aggregation(self):
        results = iter([4, None, 1] * 2)
        output = avaliar("simulado", 2, backend=lambda model, text: next(results))
        self.assertEqual((output["total"], output["acertos"]), (6, 4))

if __name__ == "__main__":
    unittest.main()
