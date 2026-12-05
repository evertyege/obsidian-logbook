import os, subprocess, sys, tempfile, unittest, textwrap
S = os.path.join(os.path.dirname(__file__), "..", "skills", "logbook", "scripts")

def run(script, *args, stdin_file=None):
    return subprocess.run([sys.executable, "-I", os.path.join(S, script), *args], capture_output=True, text=True)

def w(root, rel, body):
    p = os.path.join(root, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(textwrap.dedent(body))

class Scan(unittest.TestCase):
    def check(self, text):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f: f.write(text)
        try: return run("scan_secrets.py", f.name)
        finally: os.unlink(f.name)
    def test_clean(self): self.assertEqual(self.check("Rotated the API key.\n").returncode, 0)
    def test_password(self): self.assertEqual(self.check("password: hunter2hunter\n").returncode, 1)
    def test_github_token(self): self.assertEqual(self.check("ghp_" + "a"*36 + "\n").returncode, 1)
    def test_private_key(self): self.assertEqual(self.check("-----BEGIN RSA PRIVATE KEY-----\n").returncode, 1)

class Vault(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        w(self.d, "Sessions/a.md", "---\ncreated: 2026-01-02\ntags: [session, billing]\nup: \"[[Billing]]\"\n---\n- [ ] ship it\n- [x] done\n")
        w(self.d, "Sessions/b.md", "---\ncreated: 2026-02-01\ntags:\n  - session\n  - infra\nup: \"[[Infra]]\"\n---\n- [ ] later\n")
        w(self.d, "Journal/s.md", "---\nprotected: true\ntags: [secrettag]\n---\n- [ ] private thing\n")
        w(self.d, "Private/p.md", "---\ntags: [hiddenpath]\n---\n- [ ] hidden\n")
    def test_tags_skip_protected(self):
        out = run("vault_tags.py", self.d, "--skip", "Private/").stdout
        self.assertIn("billing", out); self.assertIn("infra", out)
        self.assertNotIn("secrettag", out); self.assertNotIn("hiddenpath", out)
    def test_open_items(self):
        out = run("open_items.py", self.d, "--skip", "Private/").stdout
        self.assertIn("ship it", out); self.assertIn("later", out)
        self.assertNotIn("done", out); self.assertNotIn("private thing", out)
    def test_filters(self):
        out = run("open_items.py", self.d, "--since", "2026-02-01").stdout
        self.assertNotIn("ship it", out); self.assertIn("later", out)
        out = run("open_items.py", self.d, "--up", "Billing").stdout
        self.assertIn("ship it", out); self.assertNotIn("later", out)

if __name__ == "__main__": unittest.main()
