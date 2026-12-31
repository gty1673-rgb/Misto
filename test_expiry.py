import sys
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
import expiry

class Freshness(unittest.TestCase):
    def setUp(self):
        clock = patch.object(expiry.time, 'time', return_value=1000)
        clock.start()
        self.addCleanup(clock.stop)

    def test_current(self):
        self.assertTrue(expiry.fresh({'published':1000}))

    def test_before_boundary(self):
        self.assertTrue(expiry.fresh({'published':940.001}))

    def test_exact_boundary(self):
        self.assertFalse(expiry.fresh({'published':940}))

    def test_future(self):
        self.assertFalse(expiry.fresh({'published':1001}))

    def test_malformed(self):
        for row in ({}, {'published':None}, {'published':'invalid'}):
            self.assertFalse(expiry.fresh(row))

    def test_old(self):
        self.assertFalse(expiry.fresh({'published':1000-7200}))
