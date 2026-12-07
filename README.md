# england-bank-holidays

A tiny Git scraper for official England and Wales bank-holiday dates. Each run
stores a normalized JSON snapshot in `data/latest.json`; Git history records
when the calendar changes.

Run locally with `python scrape.py`. Run tests with
`python -m unittest discover -s tests -v`. GitHub Actions refreshes the
snapshot weekly and can also be started manually.

Source: [GOV.UK bank holidays API](https://www.gov.uk/bank-holidays.json).
Data is published under the Open Government Licence.
