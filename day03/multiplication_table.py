"""
Generate a multiplication table for a given positive integer.
Provides a reusable function and a CLI interface for printing the table.
"""
from typing import List

def generate_multiplication_table(n : int) -> List[str]:
    """
    Generate a multiplication table of a positive integer.

    Parameters:
        n (int): A positive integer.

    Returns:
        List[str]: List of formatted multiplication lines.

    Raises:
        ValueError: If n is not a positive integer.
    """

    if n <=0:
        raise ValueError("Please enter a positive integer!")

    table_result = []# This Empty list is for the table string values

    for i in range (1,11):
        table_result.append(f"{n} X {i} = {n*i}")
    return table_result

def main()->None:

    """
    Handle user input and print the multiplication table.
    Validates input and prints error messages if necessary.
    """

    try:
        n=input("ENTER A NUMBER: ").strip()
        n=int(n)
        mul_table=generate_multiplication_table(n)

        for i in mul_table:
            print(i)
    except ValueError as e:
        print(f"Invalid input: {e}")
        return


if __name__=="__main__":
  main()
