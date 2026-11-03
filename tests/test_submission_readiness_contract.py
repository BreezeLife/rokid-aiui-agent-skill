import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/submission-readiness.zh-CN.md"
README = ROOT / "README.md"


class SubmissionReadinessContractTests(unittest.TestCase):
    def setUp(self):
        self.doc = DOC.read_text()
        self.readme = README.read_text()

    def test_readiness_doc_has_separate_evidence_layers(self):
        for term in ("代码", "逻辑", "模拟器/AIX", "AIUI Studio", "真机", "平台"):
            self.assertIn(term, self.doc)
        for status in ("PASS", "FAIL", "BLOCKED", "未执行"):
            self.assertIn(status, self.doc)

    def test_readiness_doc_preserves_media_and_submission_boundaries(self):
        for phrase in (
            "3–5",
            "JPG/PNG",
            "MP4",
            "60 秒",
            "provenance.json",
            "check_submission_media.py",
            "不代表功能、Studio、真机或平台审核通过",
        ):
            self.assertIn(phrase, self.doc)

    def test_readiness_doc_requires_source_binding_and_real_capture(self):
        for phrase in ("源码 revision", "真实运行界面", "原始录屏", "SHA-256", "导入根之外"):
            self.assertIn(phrase, self.doc)

    def test_root_readme_links_the_readiness_checklist(self):
        self.assertIn("submission-readiness.zh-CN.md", self.readme)
        self.assertIn("提审交付验收清单", self.readme)


if __name__ == "__main__":
    unittest.main()
