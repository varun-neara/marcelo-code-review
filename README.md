# Spreadsheet

## Description

Write a program to parse a given CSV file and evaluate each cell by these rules

* Each cell is an expression in postfix notation. Please refer to [the wikipedia page](https://en.wikipedia.org/wiki/Reverse_Polish_notation) for a full description.
* Each number or operation will always be separated by one or more spaces.
* A cell can refer to another cell, via the `Letter` `Number` notation (A2, B4, etc - letters refer to columns, numbers to rows, same format as Microsoft Excel).
* Support the basic arithmetic operators `+`, `-`, `*`, `/`
* Decimals should have 5 digits after the decimal place
* The output will be a CSV file of the same dimensions written to **STDOUT**, where each cell is evaluated.
* For invalid expression output `#ERR`.
* Accepted Languages are Java, Rust and Dart.
* For ML and SRE/Infra roles, Python is also accepted.

For example, the following CSV input:

```
10,      1 3 +,   2 3 -
b1 b2 *, a1,      b1 a2 / c1 +
+,       1 2 3,   c3
1 7 /,   1 10 /,  a4 b4 /
```

Should output this:

```
10,4,-1
40,10,-0.9
#ERR,#ERR,#ERR
0.14286,0.1,1.42857
```

## Command line spec

Aside from reviewing the code, we run automated tests on your task. Please make sure it confirms to the following spec:

* There should be a single command to run your submission after it has been built. 
* Submission must take input from file name provided as cli arg (`java Spreadsheet $INPUT`/`python spreadsheet.py $INPUT`)
* Submission must write its output to **STDOUT**
* For Example
  * For java it would be `java Spreadsheet $INPUT` (where `Spreadsheet` is name of the main class)
  * For python it would be `python3 spreadsheet.py $INPUT` (where `spreadsheet.py` is name of your python file)

## Deliverables

* Source code
* Short report (half a page max) with brief description of
  * The code structure
  * Any limitations of your implementation
  * Any trade-offs or design decisions you made that are worth noting

## Assessment

You will be assessed according to the following criteria:

* Compliance with the requirements.
* Code is robust and is well tested.
* Design of the implementation, especially it's readability and maintainability. 
* Feature completeness and compute efficiency
* Edge case handling


You will not be assessed against

* Memory Efficiency
* Use of language paradigms

## Requirements

* Use only what is available in the standard library. This problem is simple enough that you shouldn’t need 3rd party libraries.
* Provide any tests you write to evaluate the correctness of your implementation.

## Tips

* Do not over engineer your solution, you should aim to finish the task in 2-4 hours. We are looking for simple solutions and clearly written code.
* The timeframe is just a guide to help you plan. You are not being timed, there is no bonus point for finishing quickly. Do not rush.
* Specific details about the behaviour of the application are left for you to decide how best to handle.
* Limitations in your implementation are fine but please document them.
* The in person interview involves adding new functionality to your spreadsheet implementation - we recommend you understand it thoroughly and can patch new functionality without assistance. 
