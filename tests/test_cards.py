import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

class CardTests(unittest.TestCase):
    def test_cards_are_safe_and_accessible(self):
        cards = list((Path(__file__).resolve().parents[1] / 'cards').glob('*.svg'))
        self.assertEqual(len(cards), 4)
        for path in cards:
            text = path.read_text()
            root = ET.fromstring(text)
            self.assertEqual(root.attrib['role'], 'img')
            self.assertIn('prefers-reduced-motion', text)
            self.assertNotIn('<script', text)
            self.assertNotIn('href=', text)
