#!/usr/bin/env python3

def add(a: int, b: int) -> int:
    """Add two integers"""
    return a + b

def subtract(a: int, b: int) -> int:
    """Subtract two integers"""
    return a - b

def multiply(a: int, b: int) -> int:
    """Multiply two integers"""
    return a * b

def divide(a: int, b: int) -> float:
    """Divide two integers"""
    return a / b

if __name__ == "__main__":
    # Test the functions
    print("Testing math functions:")
    print(f"add(5, 4) = {add(5, 4)}")
    print(f"subtract(10, 3) = {subtract(10, 3)}")
    print(f"multiply(6, 7) = {multiply(6, 7)}")
    print(f"divide(15, 3) = {divide(15, 3)}") 