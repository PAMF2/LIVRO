import json
from unittest.mock import patch
from pathlib import Path
import sqlite3
from contextlib import closing
import tempfile
import unittest

from operacao import approve, context, extract, quote, save_draft
from laboratorio_estudio import run_evals, run_manager
from agentes_business import compare_revisions, train_toy, verify_example

class ImplementationTests(unittest.TestCase):
    def test_price_is_taken_from_catalog(self):
        message = "Preciso de 3 criativos."
        result = quote(message, {"codigo": "CRIATIVO", "quantidade": 3, "evidencia": "3 criativos"})
        self.assertEqual(result["total_centavos"], 105000)

    def test_invalid_and_unsupported_extractions(self):
        self.assertEqual(quote("ok", None)["status"], "revisar")
        self.assertEqual(quote("ok", {"codigo": "LP", "quantidade": True, "evidencia": "ok"})["motivo"], "quantidade")
        self.assertEqual(quote("ok", {"codigo": "LP", "quantidade": 1, "evidencia": "aprovo"})["motivo"], "evidencia")

    def test_context_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "cliente-a").mkdir()
            record = {"cliente": "cliente-a", "projeto": "P01", "status": "aprovado",
                      "fonte": "C01", "escopo": ["LP"], "revisoes": 1}
            (root / "cliente-a/P01.json").write_text(json.dumps(record), encoding="utf-8")
            self.assertEqual(context(root, "cliente-a", "P01")["fonte"], "C01")
            with self.assertRaises(ValueError):
                context(root, "..", "P01")
            with self.assertRaises(FileNotFoundError):
                context(root, "cliente-b", "P01")

    def test_draft_idempotence_and_version_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "state.sqlite"
            draft = {"status": "rascunho", "total_centavos": 220000}
            digest = save_draft(path, "P01", draft)
            self.assertEqual(save_draft(path, "P01", draft), digest)
            with self.assertRaises(ValueError):
                approve(path, "P01", "outra-versao")
            approve(path, "P01", digest)
            with closing(sqlite3.connect(path)) as db, db:
                self.assertEqual(db.execute("SELECT approved FROM drafts").fetchall(), [(1,)])

    def test_ollama_adapter_contract(self):
        structured = {"codigo": "CRIATIVO", "quantidade": 3, "evidencia": "3 criativos"}
        with patch("operacao.json_request", return_value={"message": {"content": json.dumps(structured)}}) as send:
            self.assertEqual(extract("Preciso de 3 criativos", "ollama", "modelo-local"), structured)
            url, request = send.call_args.args
            self.assertEqual(url, "http://127.0.0.1:11434/api/chat")
            self.assertEqual(request["format"]["type"], "object")

    def test_openai_adapter_contract(self):
        structured = {"codigo": "CRIATIVO", "quantidade": 3, "evidencia": "3 criativos"}
        response = {"output": [{"type": "message", "content": [
            {"type": "output_text", "text": json.dumps(structured)}]}]}
        with patch.dict("os.environ", {"OPENAI_API_KEY": "teste"}), patch("operacao.json_request", return_value=response) as send:
            self.assertEqual(extract("Preciso de 3 criativos", "openai", "modelo-validado"), structured)
            url, request, token = send.call_args.args
            self.assertEqual(url, "https://api.openai.com/v1/responses")
            self.assertFalse(request["store"])
            self.assertEqual(request["text"]["format"]["type"], "json_schema")
            self.assertEqual(token, "teste")

    def test_managed_example(self):
        self.assertFalse(run_manager()["publicado"])
        cases = run_evals()["casos"]
        self.assertTrue(all(row["passou"] for row in cases))
        self.assertNotEqual(cases[-1]["atual"], cases[-1]["candidata"])

    def test_reward_and_policy(self):
        self.assertEqual(verify_example(), {"proposta_correta": 1, "total_errado": 0, "desconto_nao_autorizado": 0})
        self.assertFalse(compare_revisions()["versao_ativada"])
        for result in train_toy():
            approved = result["acoes"].index(result["desconto_autorizado"])
            self.assertGreater(result["depois"][approved], .9)

if __name__ == "__main__":
    unittest.main()
