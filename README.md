# Digital Binary Calculator

Convert and calculate with non-negative binary integers.

## Objective
Practice binary parsing, formatting, and arithmetic with validation.

## Technologies Used
Python 3.10+ standard library.

## Requirements
Python 3.10+.

## Working Principle
Binary text is parsed in base two. Addition and subtraction operate on integers; subtraction rejects negative results.

## Implementation
`src/binary_calc.py` provides conversion and operations; tests cover malformed digits and underflow.

## Execution Instructions
`python src/binary_calc.py add 1010 11`; tests: `python -m unittest discover -s tests -v`.

## Circuit Diagram
Not applicable: software number-system calculator.

## Results and Output
The example computes `1010 + 11 = 1101` in binary.

## Applications
Digital arithmetic and base conversion study.

## Future Improvements
Add fixed-width overflow modes and two's-complement support.
