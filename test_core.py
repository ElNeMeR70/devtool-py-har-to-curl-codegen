import unittest
from core import har_to_commands

class TestHarConverter(unittest.TestCase):
    def test_converts_post(self):
        sample = {"log": {"entries": [{"request": {"method": "POST", "url": "https://api.dev/login", "headers": [{"name": "Cookie", "value": "sid=1"}, {"name": "Accept", "value": "application/json"}], "postData": {"text": "{}"}}}]}}
        cmds = har_to_commands(sample, strip_cookies=True)
        self.assertEqual(len(cmds), 1)
        self.assertIn("-X POST", cmds[0]["curl"])
        self.assertNotIn("sid=1", cmds[0]["curl"])

if __name__ == "__main__":
    unittest.main()
