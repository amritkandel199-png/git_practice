from typing import List, Optional


def fizzbuzz(start: int = 1, end: int = 100, *, return_list: bool = False) -> Optional[List[str]]:
    """
    Produce FizzBuzz output for numbers from start to end inclusive.

    Rules:
     - multiples of 3 -> "Fizz"
     - multiples of 5 -> "Buzz"
     - multiples of both 3 and 5 -> "FizzBuzz"
     - otherwise -> the number as a string

    If return_list is True, returns a list of strings; otherwise prints each line.
    """
    if start > end:
        raise ValueError("start must be <= end")

    result: List[str] = []
    for n in range(start, end + 1):
        if n % 3 == 0 and n % 5 == 0:
            result.append("FizzBuzz")
        elif n % 3 == 0:
            result.append("Fizz")
        elif n % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(n))

    if return_list:
        return result

    print("\n".join(result))


if __name__ == "__main__":
    # Example: prints FizzBuzz from 0 to 200 (0 is divisible by any number so prints FizzBuzz)
    fizzbuzz(0, 200)