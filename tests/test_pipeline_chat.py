"""Offline checks for the combined practical. No model download required."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import shutil
import tempfile
import unittest

LAB = Path(__file__).resolve().parents[1] / "practicals" / "pipeline-chat"
BUILD = runpy.run_path(str(LAB / "build_notebook.py"))["build"]
CODE = {c["id"]: c["source"] for c in BUILD(False)["cells"] if c["cell_type"] == "code"}


class PipelineChat(unittest.TestCase):
    def test_editions(self):
        for instructor, name in enumerate(("exercise", "solutions")):
            notebook = json.loads((LAB / f"{name}.ipynb").read_text())
            self.assertEqual(notebook, BUILD(instructor))
            self.assertEqual(CODE, {c["id"]: c["source"] for c in notebook["cells"]
                                    if c["cell_type"] == "code"})
        for name, source in CODE.items():
            if name != "install":
                compile(source, name, "exec")

    def test_dispatch(self):
        ns = {"tools": {"run": lambda: "started"}, "report": lambda: ""}
        with contextlib.redirect_stdout(io.StringIO()):
            exec(CODE["chat"], ns)
        for request in [None, {"tool": []}, {"tool": "shell"}, {"tool": "run", "args": []}]:
            self.assertEqual(ns["dispatch"](request, True), "Rejected request")
        self.assertEqual(ns["dispatch"]({"tool": "run"}, True), "started")

    @unittest.skipUnless(all(shutil.which(t) for t in ("bwa", "samtools", "bcftools")),
                         "requires BWA, SAMtools and BCFtools")
    def test_rerun_and_bad_fastq(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
            ns = {}
            with contextlib.chdir(folder):
                for name in ("data", "runner", "qc", "align", "bam", "call", "check",
                             "register", "tools", "chat"):
                    exec(CODE[name], ns)
                ns["chat"]("/run", allow_run=True)
                exec(CODE["compare"], ns)
                ns["chat"]("/report")
                self.assertIn("50.0%", (ns["latest"] / "report.md").read_text())
                (ns["inputs"] / "reads.fq").write_text("@broken\nAC\n+\nI\n")
                ns["chat"]("/run", allow_run=True)
                self.assertIn("Failed at qc", ns["report"]())
                self.assertFalse((ns["latest"] / "calls.vcf").exists())
                self.assertEqual(ns["calls"](ns["manual"]), ns["truth"])
