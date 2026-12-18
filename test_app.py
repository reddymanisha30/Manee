import unittest
from http.server import HTTPServer
from app import MyHandler

class TestApplication(unittest.TestCase):

    def test_handler_exists(self):
        self.assertTrue(callable(MyHandler.do_GET))

if __name__ == "__main__":
    unittest.main()import unittest
from http.server import HTTPServer
from app import MyHandler

class TestApplication(unittest.TestCase):

    def test_handler_exists(self):
        self.assertTrue(callable(MyHandler.do_GET))

if __name__ == "__main__":
    unittest.main()
