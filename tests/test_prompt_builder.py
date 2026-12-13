import unittest

from prompt_builder import load_library, parse_kv_pairs, render_template


class PromptBuilderTests(unittest.TestCase):
    def setUp(self) -> None:
        self.lib = load_library()

    def test_all_templates_render_with_defaults(self) -> None:
        self.assertGreaterEqual(len(self.lib["templates"]), 10)
        for tpl in self.lib["templates"]:
            rendered = render_template(self.lib, tpl["id"])
            self.assertTrue(rendered["prompt"])
            self.assertNotIn("{", rendered["prompt"])
            self.assertEqual(rendered["warnings"], [])

    def test_override_variables_and_model(self) -> None:
        overrides = parse_kv_pairs(["subject=titanium espresso machine", "lighting=morning sunlight"])
        out = render_template(self.lib, "product-hero-orbit", overrides, model="wan3")
        self.assertEqual(out["model"], "wan3")
        self.assertIn("titanium espresso machine", out["prompt"])
        self.assertIn("morning sunlight", out["prompt"])

    def test_unknown_template_raises(self) -> None:
        with self.assertRaises(KeyError):
            render_template(self.lib, "non-existent-id")


if __name__ == "__main__":
    unittest.main()
