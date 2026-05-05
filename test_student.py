import unittest
from proj2 import *


class TestParseRow(unittest.TestCase):

    def test_parse1(self):
        row = parse_row(["US", "2020", "1.1", "2.2", "3.3", "4.4", "5.5", "6.6"])
        self.assertEqual(row.country, "US")
        self.assertEqual(row.year, 2020)
        self.assertEqual(row.energy_co2_emissions, 3.3)

    def test_parse2(self):
        row = parse_row(["France", "2010", "", "", "", "", "", ""])
        self.assertEqual(row.country, "France")
        self.assertEqual(row.year, 2010)
        self.assertIsNone(row.energy_co2_emissions)


class TestListLen(unittest.TestCase):

    def test_len1(self):
        self.assertEqual(listlen(None), 0)

    def test_len2(self):
        row = Row("US", 2020, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0)
        data = Node(row, None)
        self.assertEqual(listlen(data), 1)

    def test_len3(self):
        row1 = Row("US", 2020, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0)
        row2 = Row("England", 2020, 1.0, 2.0, 700.0, 4.0, 5.0, 6.0)
        row3 = Row("Germany", 2012, 1.0, 2.0, 400.0, 4.0, 5.0, 6.0)
        data = Node(row1, Node(row2, Node(row3, None)))
        self.assertEqual(listlen(data), 3)


class TestFilterRows(unittest.TestCase):

    def setUp(self):
        self.row1 = Row("US", 2020, 100.5, 1.2, 5000.0, 15.5, 6000.0, 18.0)
        self.row2 = Row("England", 2020, 50.0, 1.0, 700.0, 10.2, 800.0, 11.5)
        self.row3 = Row("Germany", 2012, 30.0, 0.5, 400.0, 5.0, 500.0, 6.0)
        self.row4 = Row("France", 2010, None, None, None, None, None, None)

        self.data = Node(
            self.row1,
            Node(self.row2, Node(self.row3, Node(self.row4, None)))
        )

    def test_filter1(self):
        result = filter_rows(self.data, "country", "equal", "US")
        self.assertEqual(listlen(result), 1)
        self.assertEqual(result.value.country, "US")

    def test_filter2(self):
        result = filter_rows(self.data, "year", "less_than", 2015)
        self.assertEqual(listlen(result), 2)

    def test_filter3(self):
        result = filter_rows(self.data, "energy_co2_emissions", "greater_than", 600)
        self.assertEqual(listlen(result), 2)

    def test_filter4(self):
        result = filter_rows(self.data, "energy_co2_emissions", "equal", 400.0)
        self.assertEqual(listlen(result), 1)
        self.assertEqual(result.value.country, "Germany")

if __name__ == "__main__":
    unittest.main()