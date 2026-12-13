import os
import tempfile
import unittest

os.environ["DATABASE_URL"] = f"sqlite:///{tempfile.NamedTemporaryFile(suffix='.db').name}"

import script


class UsuarioCrudTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        script.criar_tabelas()

    def setUp(self):
        for usuario in script.selecionar_usuarios():
            script.deletar_usuario(usuario["id"])

    def test_inserir_selecionar_e_atualizar(self):
        usuario = script.inserir_usuario("Ana", "Convidada")
        self.assertEqual(script.selecionar_usuarios("Ana"), [usuario])
        self.assertTrue(script.atualizar_nome_usuario(usuario["id"], "Ana Paula"))
        self.assertEqual(script.selecionar_usuarios()[0]["nome"], "Ana Paula")

    def test_deletar_usuario_existente_e_inexistente(self):
        usuario = script.inserir_usuario("Joao", "Convidado")
        self.assertTrue(script.deletar_usuario(usuario["id"]))
        self.assertFalse(script.deletar_usuario(usuario["id"]))

    def test_valida_campos_obrigatorios(self):
        with self.assertRaises(ValueError):
            script.inserir_usuario("", "Convidado")


if __name__ == "__main__":
    unittest.main()
