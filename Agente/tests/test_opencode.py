import importlib.util
import json
import os
import shutil
import stat
import tempfile
import unittest
from pathlib import Path
from unittest import mock

MODULE = Path(__file__).resolve().parents[1] / "scripts/dos_cerebros.py"
spec = importlib.util.spec_from_file_location("dos_cerebros_oc", MODULE)
dc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc)

# opencode simulado: "limitado" imita el límite de uso (registra el error y nunca termina),
# "roto" devuelve texto sin JSON y "bueno" devuelve la respuesta de FAKE_RESPONSE en eventos JSON.
FAKE = r'''#!/usr/bin/env python3
import json, os, sys, time
args = sys.argv[1:]
if args[:1] == ["models"]:
    print("opencode/limitado-free\nopencode/roto-free\nopencode/bueno-free\nopencode/pago")
    sys.exit(0)
model = args[args.index("-m") + 1]
prompt = sys.stdin.read()
cfg = json.load(open(os.path.join(args[args.index("--dir") + 1], "opencode.json")))
tools = cfg["agent"]["dos-cerebros"]["tools"]
assert tools["bash"] is False and tools["read"] is False, "herramientas no desactivadas"
assert "Devuelve JSON" in prompt
def event(kind, **kw):
    print(json.dumps(dict(type=kind, **kw)), flush=True)
event("step_start", part={"type": "step-start"})
if model.startswith("opencode/limitado"):
    print('level=ERROR message="stream error" error.error="AI_APICallError: Free usage limit reached."',
          file=sys.stderr, flush=True)
    time.sleep(60)
elif model.startswith("opencode/roto"):
    event("text", part={"type": "text", "text": "Lo siento, no puedo."})
else:
    text = open(os.environ["FAKE_RESPONSE"], encoding="utf-8").read()
    half = len(text) // 2
    event("text", part={"type": "text", "text": "```json\n" + text[:half]})
    event("text", part={"type": "text", "text": text[half:] + "\n```"})
'''


class OpencodeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.v = root / "vault"
        dc.dump(self.v / "Agente/config.json", {"perfiles": {"estudio": {
            "materias": {"demo": "Material/Demo"}, "salida": "Humano/Estudio"}}})
        dc.write(self.v / "Agente/criterios.md", "No modificar originales.")
        dc.write(self.v / "Material/Demo/Una nota.md", "# Concepto\nTexto original.\n")
        self.s = dc.System(self.v)
        self.s.inventory("demo")
        bin_dir = root / "bin"
        bin_dir.mkdir()
        fake = bin_dir / "opencode"
        fake.write_text(FAKE)
        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
        self.response = root / "respuesta.json"
        env = {"PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}", "FAKE_RESPONSE": str(self.response),
               "DOS_CEREBROS_OPENCODE_TIMEOUT": "20"}
        patcher = mock.patch.dict(os.environ, env)
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop("DOS_CEREBROS_OPENCODE_MODELOS", None)

    def write_response(self, task):
        t = dc.load(task / "tarea.json")
        prods = []
        for kind in t["tipos"]:
            titles = ["Simulacro"] if kind == "simulacro" else ["01 Tema A"] + (["Simulacro"] if kind == "soluciones" else [])
            prods += [{"tipo": kind, "titulo": ti, "contenido": "Contenido.", "fuentes": [t["primaria"]]} for ti in titles]
        dc.dump(self.response, {"resumen": "Prueba con opencode simulado.", "productos": prods})

    def test_only_free_models_in_preferred_order(self):
        self.assertEqual(self.s.opencode_models(),
                         ["opencode/bueno-free", "opencode/limitado-free", "opencode/roto-free"])
        os.environ["DOS_CEREBROS_OPENCODE_MODELOS"] = "a/x, b/y"
        self.assertEqual(self.s.opencode_models(), ["a/x", "b/y"])

    def test_skips_limited_and_broken_models_then_publishes(self):
        os.environ["DOS_CEREBROS_OPENCODE_MODELOS"] = "opencode/limitado-free,opencode/roto-free,opencode/bueno-free"
        task = self.s.prepare("demo", course=True)
        self.write_response(task)
        self.s.run(task, "opencode")
        t = dc.load(task / "tarea.json")
        self.assertEqual((t["motor"], t["modelo"]), ("opencode", "opencode/bueno-free"))
        self.assertTrue((task / "publicado.json").exists())
        self.assertTrue(list(self.s.out("demo").glob("*/*.md")))
        log = (task / "opencode.log").read_text(encoding="utf-8")
        self.assertIn("Free usage limit", log)

    def test_all_models_fail_publishes_nothing(self):
        os.environ["DOS_CEREBROS_OPENCODE_MODELOS"] = "opencode/limitado-free,opencode/roto-free"
        task = self.s.prepare("demo", course=True)
        with self.assertRaises(ValueError) as ctx:
            self.s.run(task, "opencode")
        self.assertIn("limitado-free", str(ctx.exception))
        self.assertIn("roto-free", str(ctx.exception))
        self.assertFalse((task / "publicado.json").exists())
        self.assertEqual(list(self.s.out("demo").glob("*/*.md")), [])

    def test_extract_json_variants(self):
        data = {"resumen": "r", "productos": []}
        for text in (json.dumps(data), "Aquí está:\n```json\n" + json.dumps(data) + "\n```", "x " + json.dumps(data) + " y"):
            self.assertEqual(dc.System.extract_json(text), data)
        with self.assertRaises(ValueError):
            dc.System.extract_json("sin json")


if __name__ == "__main__":
    unittest.main()
