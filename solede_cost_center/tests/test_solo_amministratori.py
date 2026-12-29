"""L'importazione cancella i centri di costo dell'azienda e, a richiesta, i suoi movimenti contabili: solo «System Manager».

La prova legge il codice e non la chiama: senza il controllo cancellerebbe davvero i dati del sito di prova."""

import ast
import inspect
from textwrap import dedent

from frappe.tests import UnitTestCase

from solede_cost_center.solede_cost_center.doctype.cost_center_importer.cost_center_importer import (
	import_cost_centers,
)


class TestSoloAmministratori(UnitTestCase):
	def test_il_controllo_del_ruolo_e_la_prima_istruzione(self):
		funzione = ast.parse(dedent(inspect.getsource(import_cost_centers))).body[0]
		self.assertEqual(ast.unparse(funzione.body[1 if ast.get_docstring(funzione) else 0]), "frappe.only_for('System Manager')")
