import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "scripts/dos_cerebros.py"
spec = importlib.util.spec_from_file_location("dos_cerebros", MODULE)
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)


class FlowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.v = Path(self.tmp.name)
        dc.dump(self.v / "Agente/config.json", {"perfiles": {"estudio": {
            "materias": {"demo": "Material/Demo"}, "salida": "Humano/Estudio"}}})
        dc.write(self.v / "Agente/criterios.md", "No modificar originales.")
        self.original = self.v / "Material/Demo/Una nota.md"
        dc.write(self.original, "# Concepto\nTexto original íntegro.\n")
        self.s = dc.System(self.v)
        self.s.inventory("demo")

    def task(self):
        return self.s.prepare("demo", course=True)

    def response(self, task):
        t = dc.load(task / "tarea.json")
        p = task / "respuesta.json"
        prods = []
        for kind in t["tipos"]:
            titles = ["01 Tema A", "02 Tema B"] + (["Simulacro"] if kind == "soluciones" else [])
            titles = ["Simulacro"] if kind == "simulacro" else titles
            titles = [kind] if t["modo"] == "correccion" else titles
            prods += [{"tipo": kind, "titulo": ti, "contenido": "Contenido de prueba.", "fuentes": [t["primaria"]]} for ti in titles]
        dc.dump(p, {"resumen": "Prueba local, no salida real de IA.", "productos": prods})
        return p

    def test_preserves_original_and_publishes_separate_answers(self):
        before = self.original.read_bytes()
        task = self.task()
        self.s.apply(task, self.response(task))
        self.assertEqual(before, self.original.read_bytes())
        self.assertEqual(len(list(self.s.out("demo").glob("*/*.md"))), 10)
        self.assertTrue((self.s.out("demo") / "Apuntes" / "Demo - 01 Tema A.md").exists())
        for folder, name in [("Observaciones", "Demo - 02 Tema B - Observaciones.md"),
                             ("Practicas", "Demo - 01 Tema A - Práctica.md"),
                             ("Soluciones", "Demo - 01 Tema A - Soluciones.md"),
                             ("Soluciones", "Demo - Simulacro - Soluciones.md"),
                             ("Simulacros", "Demo - Simulacro.md")]:
            self.assertTrue((self.s.out("demo") / folder / name).exists(), name)
        st = self.s.status("demo")
        self.assertEqual((st["apuntes"], st["temas_completos"], st["completa"]), (2, 2, True))
        practice = (self.s.out("demo") / "Practicas" / "Demo - 01 Tema A - Práctica.md").read_text()
        self.assertIn("Demo - 01 Tema A - Soluciones|Soluciones]]", practice)
        self.assertNotIn("02 Tema B", practice)
        self.assertEqual(self.s.verify("demo"), 1)

    def test_invalid_reference_publishes_nothing(self):
        task = self.task()
        response = self.response(task)
        data = dc.load(response)
        data["productos"][-1]["fuentes"] = ["Trabajo/Cliente/secreto.md"]
        dc.dump(response, data)
        with self.assertRaises(ValueError):
            self.s.apply(task, response)
        self.assertEqual(list(self.s.out("demo").glob("*/*.md")), [])

    def test_duplicate_types_rejected(self):
        task = self.task()
        response = self.response(task)
        data = dc.load(response)
        data["productos"][-1]["tipo"] = "practica"
        dc.dump(response, data)
        with self.assertRaises(ValueError):
            self.s.apply(task, response)

    def test_changed_original_blocks_publication(self):
        task = self.task()
        response = self.response(task)
        dc.write(self.original, "Cambió mientras se procesaba")
        with self.assertRaises(ValueError):
            self.s.apply(task, response)

    def test_new_source_requires_new_inventory(self):
        dc.write(self.original.parent / "Nueva.md", "Nuevo material")
        with self.assertRaises(ValueError):
            self.s.verify("demo")

    def test_human_edit_is_not_overwritten(self):
        task = self.task()
        self.s.apply(task, self.response(task))
        second = self.task()
        target = dc.internal(self.v, dc.load(second / "tarea.json")["destinos"][0]["ruta"])
        target.write_text("Edición humana nueva", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.s.apply(second, self.response(second))
        self.assertEqual(target.read_text(), "Edición humana nueva")

    def test_comment_correction_preserves_comment_and_other_outputs(self):
        task = self.task()
        self.s.apply(task, self.response(task))
        outputs = dc.load(task / "publicado.json")["archivos"]
        before = {p: dc.internal(self.v, p).read_bytes() for p in outputs[1:]}
        ident = self.s.comment(outputs[0], "Añadir un ejemplo sin eliminar lo anterior.")
        correction = self.s.prepare("demo", comment=ident)
        self.s.apply(correction, self.response(correction))
        cp = self.v / "Humano/Comentarios" / (ident + ".md")
        data, body = dc.read_comment(cp)
        self.assertEqual(data["estado"], "atendido_pendiente_revision")
        self.assertEqual(body, "Añadir un ejemplo sin eliminar lo anterior.")
        for p, old in before.items():
            self.assertEqual(dc.internal(self.v, p).read_bytes(), old)
        self.assertTrue(list((correction / "anteriores").rglob("*.md")))

    def test_comment_edited_during_run_blocks_publication(self):
        task = self.task()
        self.s.apply(task, self.response(task))
        target = dc.load(task / "publicado.json")["archivos"][0]
        ident = self.s.comment(target, "Primer comentario")
        correction = self.s.prepare("demo", comment=ident)
        cp = self.v / "Humano/Comentarios" / (ident + ".md")
        cp.write_text(cp.read_text() + "\nOtra petición.", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.s.apply(correction, self.response(correction))

    def _published(self):
        task = self.task()
        self.s.apply(task, self.response(task))
        return dc.load(task / "publicado.json")["archivos"]

    def _fake_run(self):
        calls = []
        def run(taskdir, motor="auto"):
            calls.append(taskdir)
            return self.s.apply(taskdir, self.response(taskdir))
        self.s.run = run
        return calls

    def test_obsidian_draft_becomes_comment_and_is_corrected(self):
        target = self._published()[0]
        calls = self._fake_run()
        draft = self.v / "Humano/Comentarios/Borrador 1.md"
        dc.write(draft, '---\nnota: "[[' + target[:-3] + ']]"\n---\nAñade un ejemplo.\n')
        self.assertEqual(self.s.process_comments(now_ts=draft.stat().st_mtime + 1), [])  # aún se edita
        self.assertTrue(draft.exists())
        done = self.s.process_comments(now_ts=draft.stat().st_mtime + 60)
        self.assertFalse(draft.exists())
        self.assertEqual(len(done), 1)
        data, body = dc.read_comment(self.v / "Humano/Comentarios" / (done[0] + ".md"))
        self.assertEqual((data["estado"], data["objetivo"], body), ("atendido_pendiente_revision", target, "Añade un ejemplo."))
        self.assertEqual(len(calls), 1)

    def test_plain_draft_with_link_by_name(self):
        target = self._published()[2]
        self._fake_run()
        draft = self.v / "Humano/Comentarios/Sin formato.md"
        dc.write(draft, "[[" + Path(target).stem + "]]\nNo entiendo el segundo paso.\n")
        done = self.s.process_comments(now_ts=draft.stat().st_mtime + dc.System.QUIET_SECONDS)
        data, body = dc.read_comment(self.v / "Humano/Comentarios" / (done[0] + ".md"))
        self.assertEqual((data["objetivo"], body), (target, "No entiendo el segundo paso."))

    def test_bad_draft_reports_error_and_failed_run_marks_comment(self):
        self._published()
        draft = self.v / "Humano/Comentarios/Malo.md"
        dc.write(draft, "[[No existe]]\nTexto\n")
        self.s.process_comments(now_ts=draft.stat().st_mtime + 60)
        self.assertIn("No se encontró", dc.read_comment(draft)[0]["error"])
        draft.unlink()
        ident = self.s.comment(self._published()[0], "Pedido")
        def boom(taskdir, motor="auto"):
            raise ValueError("motor caído")
        self.s.run = boom
        cp = self.v / "Humano/Comentarios" / (ident + ".md")
        self.s.process_comments(now_ts=cp.stat().st_mtime + 60)
        data, _ = dc.read_comment(cp)
        self.assertEqual((data["estado"], data["error"]), ("error", "motor caído"))
        # Reintento desde Obsidian: el editor de propiedades escribe YAML sin comillas.
        cp.write_text(cp.read_text().replace('estado: "error"', "estado: pendiente"), encoding="utf-8")
        self._fake_run()
        self.assertEqual(self.s.process_comments(now_ts=cp.stat().st_mtime + 60), [ident])
        self.assertNotIn("error", dc.read_comment(cp)[0])

    def test_traversal_and_external_symlink_rejected(self):
        with self.assertRaises(ValueError):
            dc.internal(self.v, "../fuera")
        (self.v / "externo").symlink_to("/etc")
        with self.assertRaises(ValueError):
            dc.internal(self.v, "externo/passwd")

    def test_internal_symlink_cannot_import_client_context(self):
        private = self.v / 'Trabajo/Cliente.md'
        dc.write(private, 'Contenido ajeno a la materia')
        (self.original.parent / 'Enlace.md').symlink_to(private)
        with self.assertRaises(ValueError):
            self.s.inventory('demo')

    def test_replay_rejected(self):
        task = self.task()
        response = self.response(task)
        self.s.apply(task, response)
        with self.assertRaises(ValueError):
            self.s.apply(task, response)

    def test_answer_link_goes_to_separate_note(self):
        content = '# Preguntas\n[Abrir tras intentar](#solucion-p1)\n[Local](#preguntas)'
        fixed = dc.solution_links(content, '# Solucion P1\nRespuesta', 'Humano/Estudio/demo/Soluciones/curso.md')
        self.assertIn('[[Humano/Estudio/demo/Soluciones/curso#Solucion P1|Abrir tras intentar]]', fixed)
        self.assertIn('[Local](#preguntas)', fixed)

    def test_copied_metadata_is_removed_but_body_is_preserved(self):
        raw = '---\norigen: ia\nestado: pendiente\ntags: [concepto]\n---\n# Ejemplo\n\n## Conservar\nTexto anterior y ejemplo nuevo.'
        clean = dc.clean_content(raw, 'Ejemplo')
        self.assertEqual(clean, '## Conservar\nTexto anterior y ejemplo nuevo.')

    def test_course_packet_includes_all_extracted_text_without_truncation(self):
        second = self.original.parent / "Otra nota.md"
        dc.write(second, "SEGUNDA FUENTE " + "contenido " * 3000)
        self.s.inventory("demo")
        task = self.s.prepare("demo", course=True)
        prompt = (task / "prompt.txt").read_text()
        self.assertIn(second.read_text(), prompt)
        self.assertIn(self.original.read_text(), prompt)


    def test_config_accepts_name_and_path_dict(self):
        dc.dump(self.v / "Agente/config.json", {"perfiles": {"estudio": {
            "materias": {"demo": {"ruta": "Material/Demo", "nombre": "Demo bonita"}}, "salida": "Humano/Estudio"}}})
        s = dc.System(self.v)
        self.assertEqual(s.subjects(), {"demo": "Material/Demo"})
        self.assertEqual(s.name("demo"), "Demo bonita")

    def test_relocate_moves_folder_rewrites_links_and_keeps_bytes(self):
        before = self.original.read_bytes()
        note = self.v / "Humano/Estudio/demo/Apuntes/x.md"
        dc.write(note, "Ver [[Material/Demo/Una nota#Concepto]] y [[Material/Demo/Una nota]]")
        new_rel, _ = self.s.relocate("Material/Demo", "Humano/Materias")
        moved = self.v / "Humano/Materias/Demo/Una nota.md"
        self.assertEqual(new_rel, "Humano/Materias/Demo")
        self.assertEqual(moved.read_bytes(), before)
        self.assertFalse(self.original.exists())
        self.assertIn("[[Humano/Materias/Demo/Una nota#Concepto]]", note.read_text())
        self.assertEqual(dc.System(self.v).subjects()["demo"], "Humano/Materias/Demo")
        self.s.inventory("demo")
        self.assertEqual(self.s.verify("demo"), 1)

    def test_add_subject_and_detect(self):
        dc.write(self.v / "Material/Carrera/Nueva Materia/tema.md", "# Tema\nContenido")
        found = self.s.detect()
        self.assertIn(("nueva-materia", "Material/Carrera/Nueva Materia", "Nueva Materia"), found)
        self.s.add_subject("nueva-materia", "Material/Carrera/Nueva Materia", "Nueva Materia")
        self.assertTrue((self.v / "Humano/Materias/Nueva Materia/tema.md").exists())
        self.assertEqual(self.s.status("nueva-materia")["fuentes"], 1)
        self.assertNotIn("nueva-materia", [f[0] for f in self.s.detect()])

    def test_response_from_folder_publishes(self):
        task = self.task()
        folder = self.v / "borrador"
        for sub in ("apuntes", "observaciones", "practicas"):
            dc.write(folder / sub / "01.md", "# 01 Introducción\n\nCuerpo. [Ver](#solucion-p1)")
        dc.write(folder / "soluciones" / "01.md", "# 01 Introducción\n\n### Solución P1\nRespuesta")
        dc.write(folder / "soluciones" / "99.md", "# Simulacro\n\n### Solución 1\nRespuesta")
        dc.write(folder / "simulacro.md", "# Simulacro\n\n1. Pregunta [Ver](#solucion-1)")
        self.s.apply(task, self.s.response_from_folder(task, folder))
        practice = (self.s.out("demo") / "Practicas" / "Demo - 01 Introducción - Práctica.md").read_text()
        self.assertIn("Demo - 01 Introducción - Soluciones#Solución P1|Ver]]", practice)
        exam = (self.s.out("demo") / "Simulacros" / "Demo - Simulacro.md").read_text()
        self.assertIn("Demo - Simulacro - Soluciones#Solución 1|Ver]]", exam)

    def test_engine_rejects_unknown(self):
        with self.assertRaises(ValueError):
            dc.System.engine("gpt")

    def test_check_links_reports_missing(self):
        dc.write(self.v / "Humano/Estudio/demo/Apuntes/y.md", "[[Material/Demo/Una nota]] [[No existe]] `[[ignorar]]`")
        targets = [b[1] for b in self.s.check_links() if b[0].endswith("y.md")]
        self.assertEqual(targets, ["No existe"])


    def test_course_regeneration_retires_old_ia_notes_but_keeps_human_ones(self):
        task = self.task()
        self.s.apply(task, self.response(task))
        human = self.s.out("demo") / "Apuntes" / "Demo - Mi resumen.md"
        dc.write(human, "Escrito por la persona")
        second = self.task()
        data = dc.load(self.response(second))
        data["productos"] = [p for p in data["productos"] if p["titulo"] != "02 Tema B"]  # el tema entero
        dc.dump(second / "respuesta.json", data)
        self.s.apply(second, second / "respuesta.json")
        names = sorted(f.name for f in (self.s.out("demo") / "Apuntes").glob("*.md"))
        self.assertEqual(names, ["Demo - 01 Tema A.md", "Demo - Mi resumen.md"])
        self.assertTrue(list((second / "anteriores").rglob("Demo - 02 Tema B.md")))
        self.assertFalse((self.s.out("demo") / "Practicas" / "Demo - 02 Tema B - Práctica.md").exists())

    def test_topic_without_its_practice_is_rejected(self):
        task = self.task()
        data = dc.load(self.response(task))
        data["productos"] = [p for p in data["productos"] if not (p["tipo"] == "practica" and p["titulo"] == "02 Tema B")]
        dc.dump(task / "respuesta.json", data)
        with self.assertRaises(ValueError):
            self.s.apply(task, task / "respuesta.json")
        self.assertEqual(list(self.s.out("demo").glob("*/*.md")), [])

    def test_table_gets_blank_line_outside_code(self):
        raw = "Texto\n| a | b |\n|---|---|\n\n```\nx\n| no |\n```"
        self.assertEqual(dc.table_spacing(raw), "Texto\n\n| a | b |\n|---|---|\n\n```\nx\n| no |\n```")

    def test_safe_name_and_prefix(self):
        self.assertEqual(dc.safe_name("Estructura 2/2025: tipos"), "Estructura 2-2025 - tipos")
        self.assertEqual(self.s.prefix("demo"), "Demo")


if __name__ == "__main__":
    unittest.main()
