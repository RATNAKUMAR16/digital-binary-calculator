import argparse

def parse_binary(text: str) -> int:
    if not text or any(bit not in "01" for bit in text): raise ValueError("input must be a non-empty binary string")
    return int(text, 2)

def format_binary(value: int) -> str:
    if type(value) is not int or value < 0: raise ValueError("value must be a non-negative integer")
    return format(value, "b")

def calculate(operation: str, left: str, right: str) -> str:
    a, b = parse_binary(left), parse_binary(right)
    if operation == "add": result = a + b
    elif operation == "subtract":
        if a < b: raise ValueError("unsigned subtraction would be negative")
        result = a - b
    else: raise ValueError("operation must be add or subtract")
    return format_binary(result)

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("operation", choices=("add","subtract")); parser.add_argument("left"); parser.add_argument("right"); args=parser.parse_args()
    print(calculate(args.operation,args.left,args.right))
if __name__ == "__main__": main()
