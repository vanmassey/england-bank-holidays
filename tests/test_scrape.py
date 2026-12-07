import unittest

from scrape import normalize


class NormalizeTests(unittest.TestCase):
    def test_selects_england_and_wales_and_sorts_dates(self):
        result = normalize(
            {
                "england-and-wales": {
                    "events": [
                        {"title": "Later", "date": "2027-12-25"},
                        {"title": "Sooner", "date": "2027-01-01", "bunting": True},
                    ]
                },
                "scotland": {"events": [{"title": "Scottish holiday"}]},
            }
        )
        self.assertEqual(
            [event["title"] for event in result["events"]],
            ["Sooner", "Later"],
        )
        self.assertEqual(result["division"], "england-and-wales")
        self.assertTrue(result["events"][0]["bunting"])

    def test_rejects_unexpected_response(self):
        with self.assertRaisesRegex(ValueError, "England and Wales event list"):
            normalize({})


if __name__ == "__main__":
    unittest.main()
