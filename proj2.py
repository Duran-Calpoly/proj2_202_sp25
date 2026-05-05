from __future__ import annotations
import sys
import csv
from typing import *
from dataclasses import dataclass
import unittest
import math

sys.setrecursionlimit(10_000)

#Task 1
@dataclass(frozen=True)
class Row:
    country: str
    year: int
    electricity_and_heat_co2_emissions: Optional[float]
    electricity_and_heat_co2_emissions_per_capita: Optional[float]
    energy_co2_emissions: Optional[float]
    energy_co2_emissions_per_capita: Optional[float]
    total_co2_emissions_excluding_lucf: Optional[float]
    total_co2_emissions_excluding_lucf_per_capita: Optional[float]

@dataclass(frozen=True)
class Node:
    value: Row
    next: Optional[Node]

#Task 2
expected_labels = [
    "country",
    "year",
    "electricity_and_heat_co2_emissions",
    "electricity_and_heat_co2_emissions_per_capita",
    "energy_co2_emissions",
    "energy_co2_emissions_per_capita",
    "total_co2_emissions_excluding_lucf",
    "total_co2_emissions_excluding_lucf_per_capita",
]

def parse_row(fields: list[str]) -> Row:
    #Convert list of CSV string fields into a Row object with proper types
    return Row(
        fields[0],
        int(fields[1]),
        None if fields[2] == "" else float(fields[2]),
        None if fields[3] == "" else float(fields[3]),
        None if fields[4] == "" else float(fields[4]),
        None if fields[5] == "" else float(fields[5]),
        None if fields[6] == "" else float(fields[6]),
        None if fields[7] == "" else float(fields[7]),
    )

def read_csv_lines_helper(iter) -> Optional[Node]:
    #Reads rows from a CSV iterator and builds a linked list of Row nodes
    try:
        line = next(iter)
    except StopIteration:
        return None

    return Node(parse_row(line), read_csv_lines_helper(iter))

def read_csv_lines(filename: str) -> Optional[Node]:
    #Read CSV file returns a linked list of Row objects
    with open(filename, newline="") as csvfile:
        iter = csv.reader(csvfile)
        topline = next(iter)

        if not (topline == expected_labels):
            raise ValueError("unexpected first line: got: {}".format(topline))

        return read_csv_lines_helper(iter)

#Task 3
def listlen(data: Optional[Node]) -> int:
    #Return number of nodes in linked list
    if data is None:
        return 0
    return 1 + listlen(data.next)


#Task 4
def filter_rows(
    data: Optional[Node],
    field_name: str,
    comparison: str,
    value: Union[str, float, int]
) -> Optional[Node]:
    #Return new linked list w/ rows that have given filter
    if data is None:
        return None
    if field_name == "country":
        field_value = data.value.country
    elif field_name == "year":
        field_value = data.value.year
    elif field_name == "electricity_and_heat_co2_emissions":
        field_value = data.value.electricity_and_heat_co2_emissions
    elif field_name == "electricity_and_heat_co2_emissions_per_capita":
        field_value = data.value.electricity_and_heat_co2_emissions_per_capita
    elif field_name == "energy_co2_emissions":
        field_value = data.value.energy_co2_emissions
    elif field_name == "energy_co2_emissions_per_capita":
        field_value = data.value.energy_co2_emissions_per_capita
    elif field_name == "total_co2_emissions_excluding_lucf":
        field_value = data.value.total_co2_emissions_excluding_lucf
    elif field_name == "total_co2_emissions_excluding_lucf_per_capita":
        field_value = data.value.total_co2_emissions_excluding_lucf_per_capita
    else:
        raise ValueError("invalid name")
    filtered_next = filter_rows(data.next, field_name, comparison, value)
    if field_value is None:
        return filtered_next
    if field_name == "country":
        if comparison == "equal" and field_value == value:
            return Node(data.value, filtered_next)
        return filtered_next
    if comparison == "equal" and field_value == value:
        return Node(data.value, filtered_next)
    if comparison == "less_than" and field_value < value:
        return Node(data.value, filtered_next)
    if comparison == "greater_than" and field_value > value:
        return Node(data.value, filtered_next)
    return filtered_next