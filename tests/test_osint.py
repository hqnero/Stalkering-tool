import unittest

from app.osint import is_ip, search_links


class OsintTests(unittest.TestCase):
    def test_valid_ipv4_address(self):
        self.assertTrue(is_ip("8.8.8.8"))

    def test_invalid_address(self):
        self.assertFalse(is_ip("not-an-ip"))

    def test_search_links_are_public_urls(self):
        links = dict(search_links("test"))
        self.assertIn("Google", links)
        self.assertIn("GitHub", links)
        self.assertTrue(all(url.startswith("https://") for url in links.values()))


if __name__ == "__main__":
    unittest.main()
