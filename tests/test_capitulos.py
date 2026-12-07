import unittest
from capitulos.labs import LABORATORIOS, capacidade

class ChapterLabsTests(unittest.TestCase):
    def test_all_nine_chapters(self):
        outputs = {number: execute() for number, execute in LABORATORIOS.items()}
        self.assertEqual(len(outputs), 9)
        self.assertEqual(outputs["01"]["piloto_4_correcoes"]["ganho_min"], 21)
        self.assertEqual(outputs["01"]["piloto_8_correcoes"]["ganho_min"], -3)
        self.assertTrue(outputs["02"]["outro_projeto_rejeitado"])
        self.assertEqual(outputs["02"]["total_centavos"], 105000)
        self.assertTrue(all(len(item["eventos"]) == 5 for item in outputs["03"].values()))
        self.assertEqual(outputs["04"]["menor_tempo"], "B")
        self.assertEqual(outputs["05"]["estudio"]["fontes"][0]["fonte"], "norte-contrato")
        self.assertFalse(outputs["06"]["publicado"])
        self.assertEqual(len(outputs["07"]["casos"]), 4)
        self.assertEqual(outputs["08"]["verificador"]["desconto_nao_autorizado"], 0)
        self.assertFalse(outputs["09"]["versao_promovida"])

    def test_invalid_correction_counts(self):
        with self.assertRaises(ValueError):
            capacidade(20, 5, 2, 21, 6, 15)

if __name__ == "__main__":
    unittest.main()
