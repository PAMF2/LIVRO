import unittest
from capitulos.simulador import cases, decisao, example

class SimulatorTests(unittest.TestCase):
    def test_all_630_case_results_match_independent_expectations(self):
        count=0
        for study in range(1,46):
            for item in cases(study):
                with self.subTest(study=study,case=item["caso"]):
                    self.assertEqual(item["esperado"],item["candidata"]["bloqueios"])
                    self.assertFalse(item["candidata"]["efeito_externo"])
                    count+=1
        self.assertEqual(count,630)

    def test_control_is_eligible_and_never_publishes(self):
        ctx=example(1)
        output=decisao(ctx,ctx["proposta"])
        self.assertEqual(output["resultado"],"elegivel_para_revisao_final")
        self.assertFalse(output["efeito_externo"])

if __name__ == "__main__":
    unittest.main()
