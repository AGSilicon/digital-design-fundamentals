# Boolean Algebra

## First pass

In [Logic Gates](../03_Logic_Gates/README.md#16-summary-of-basic-gates), the symbol tells you what the hardware does. Boolean algebra lets you write the same behavior as an expression. The counter uses that skill to recognize when all four bits are 1.

Start with [operators](#4-boolean-operators) and [turning a truth table into an expression](#37-boolean-expression-from-truth-table). For example, `Y = AB + C` means form the AND of A and B, then OR that result with C.

![A and B enter an AND gate, whose output enters an OR gate with C](../images/and-or.svg)

Here `AB` is AND, `+` is OR, and `A′` is NOT A. In this notation `1 + 1 = 1` because either input being 1 makes OR output 1. In binary arithmetic, adding one and one gives `10₂`.

Build a row by first writing A, B and C, then finding X, then using that value to find Y. To build the full truth table, repeat for the eight combinations from `000` to `111`.

| A | B | C | X = AB | Y = X + C |
| --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 |

Try C = 0 and 1 with A = 1 and B = 0. Decide whether the AND gate changes. Check both intermediate values below.

<div data-digital-lab="boolean"></div>

<details>
<summary>Trace the circuit for A = 0, B = 1, C = 0</summary>

The AND output is 0. The OR receives 0 from that wire and 0 from C, so Y = 0.

</details>

Go deeper with [De Morgan’s rules](#25-de-morgans-theorems), [canonical SOP](#33-canonical-sop), and [Karnaugh maps](#44-karnaugh-maps) once you can work between a table, an expression and a circuit.

**Next:** [build a 2:1 multiplexer from its expression](../04_Combinational_Logic/README.md#first-pass).

## Overview

Boolean Algebra is the mathematical system used to represent, analyze, simplify, and optimize digital logic.

Unlike ordinary algebra, Boolean Algebra deals with variables that have only two possible values:

* `0` → FALSE
* `1` → TRUE

Boolean Algebra is the foundation of:

* Digital Electronics
* Logic Gates
* Combinational Logic
* Sequential Logic
* RTL Design
* FPGA Design
* ASIC Design
* Processor Design
* Computer Architecture
* Hardware Description Languages such as Verilog
* Logic Synthesis and Optimization

Understanding Boolean Algebra is essential before moving into logic gates, multiplexers, adders, ALUs, processor datapaths, and RTL design.

---

# Learning Objectives

After completing this chapter, you will be able to:

* Understand Boolean variables and constants.
* Understand Boolean operators.
* Write Boolean expressions.
* Build truth tables.
* Understand operator precedence.
* Apply fundamental Boolean laws.
* Apply the principle of duality.
* Simplify Boolean expressions.
* Use De Morgan's theorems.
* Understand minterms and maxterms.
* Convert Boolean expressions into canonical forms.
* Understand SOP and POS representations.
* Derive Boolean expressions from truth tables.
* Simplify expressions using Karnaugh Maps.
* Understand don't-care conditions.
* Understand universal gates.
* Understand XOR and XNOR operations.
* Apply Boolean algebra to digital circuit optimization.
* Relate Boolean expressions to Verilog RTL.
* Understand why Boolean simplification is important in synthesis.

---

# Table of Contents

1. Introduction
2. Boolean Variables
3. Boolean Constants
4. Boolean Operators
5. AND Operation
6. OR Operation
7. NOT Operation
8. NAND Operation
9. NOR Operation
10. XOR Operation
11. XNOR Operation
12. Truth Tables
13. Boolean Expressions
14. Operator Precedence
15. Fundamental Boolean Laws
16. Identity Laws
17. Null or Dominance Laws
18. Idempotent Laws
19. Complement Laws
20. Involution Law
21. Commutative Laws
22. Associative Laws
23. Distributive Laws
24. Absorption Laws
25. De Morgan's Theorems
26. Principle of Duality
27. Simplification of Boolean Expressions
28. Common Boolean Simplification Patterns
29. SOP and POS
30. Literal, Product Term, and Sum Term
31. Minterms
32. Maxterms
33. Canonical SOP
34. Canonical POS
35. Standard SOP and POS
36. Converting Between SOP and POS
37. Boolean Expression from Truth Table
38. Truth Table from Boolean Expression
39. XOR/XNOR Algebra
40. Universal Gates
41. NAND as Universal Gate
42. NOR as Universal Gate
43. Logic Function Implementation
44. Karnaugh Maps
45. 2-Variable K-Map
46. 3-Variable K-Map
47. 4-Variable K-Map
48. K-Map Grouping Rules
49. Don't-Care Conditions
50. Prime Implicants
51. Essential Prime Implicants
52. Hazards and Boolean Logic
53. Boolean Algebra in Digital Circuits
54. Boolean Algebra in RTL Design
55. Boolean Optimization and Synthesis
56. Worked Examples
57. Common Mistakes
58. Interview Questions
59. Practice Problems
60. Summary
61. References

---

# 1. Introduction

Boolean Algebra was developed to represent logical relationships mathematically.

A Boolean variable can have only two values:

```text
A = 0
```

or

```text
A = 1
```

Boolean Algebra provides rules for manipulating these values.

For example:

```text
A + 0 = A
```

```text
A · 1 = A
```

```text
A + A' = 1
```

These rules allow complex logic circuits to be simplified before they are implemented using gates.

---

# 2. Boolean Variables

A Boolean variable represents a logical value.

Common variable names are:

```text
A
B
C
X
Y
Z
```

Each variable can have only two values:

```text
A = 0
```

or

```text
A = 1
```

Example:

```text
A = 1
B = 0
```

---

# 3. Boolean Constants

There are two Boolean constants:

| Constant | Meaning |
| -------- | ------- |
| `0`      | FALSE   |
| `1`      | TRUE    |

In digital hardware:

```text
0 → LOW
1 → HIGH
```

The actual voltage represented by LOW and HIGH depends on the technology and circuit.

---

# 4. Boolean Operators

The three fundamental Boolean operations are:

| Operation | Symbol     | Description                  |
| --------- | ---------- | ---------------------------- |
| AND       | `·`        | All inputs must be 1         |
| OR        | `+`        | At least one input must be 1 |
| NOT       | `'` or bar | Inverts the value            |

Example:

```text
Y = A · B
```

```text
Y = A + B
```

```text
Y = A'
```

---

# 5. AND Operation

The AND operation produces `1` only when all inputs are `1`.

Expression:

```text
Y = A · B
```

Truth table:

| A | B | Y = A·B |
| - | - | ------- |
| 0 | 0 | 0       |
| 0 | 1 | 0       |
| 1 | 0 | 0       |
| 1 | 1 | 1       |

AND can also be written as:

```text
AB
```

Therefore:

```text
A · B = AB
```

---

# 6. OR Operation

The OR operation produces `1` when at least one input is `1`.

Expression:

```text
Y = A + B
```

Truth table:

| A | B | Y = A+B |
| - | - | ------- |
| 0 | 0 | 0       |
| 0 | 1 | 1       |
| 1 | 0 | 1       |
| 1 | 1 | 1       |

---

# 7. NOT Operation

The NOT operation complements a Boolean variable.

Expression:

```text
Y = A'
```

Truth table:

| A | Y = A' |
| - | ------ |
| 0 | 1      |
| 1 | 0      |

Other notations include:

```text
Y = ~A
```

```text
Y = !A
```

In Boolean mathematics, `A'` is commonly used.

---

# 8. NAND Operation

NAND means:

```text
NOT AND
```

Expression:

```text
Y = (A · B)'
```

Truth table:

| A | B | A·B | Y |
| - | - | --- | - |
| 0 | 0 | 0   | 1 |
| 0 | 1 | 0   | 1 |
| 1 | 0 | 0   | 1 |
| 1 | 1 | 1   | 0 |

NAND is a universal gate.

---

# 9. NOR Operation

NOR means:

```text
NOT OR
```

Expression:

```text
Y = (A + B)'
```

Truth table:

| A | B | A+B | Y |
| - | - | --- | - |
| 0 | 0 | 0   | 1 |
| 0 | 1 | 1   | 0 |
| 1 | 0 | 1   | 0 |
| 1 | 1 | 1   | 0 |

NOR is also a universal gate.

---

# 10. XOR Operation

XOR means:

```text
Exclusive OR
```

XOR produces `1` when the inputs are different.

Expression:

```text
Y = A ⊕ B
```

Boolean representation:

```text
A ⊕ B = A'B + AB'
```

Truth table:

| A | B | A⊕B |
| - | - | --- |
| 0 | 0 | 0   |
| 0 | 1 | 1   |
| 1 | 0 | 1   |
| 1 | 1 | 0   |

XOR is widely used in:

* Adders
* Comparators
* Parity circuits
* Error detection
* Arithmetic circuits

---

# 11. XNOR Operation

XNOR means:

```text
Exclusive NOR
```

XNOR produces `1` when the inputs are equal.

Expression:

```text
Y = A ⊙ B
```

Boolean representation:

```text
A ⊙ B = AB + A'B'
```

Truth table:

| A | B | A⊙B |
| - | - | --- |
| 0 | 0 | 1   |
| 0 | 1 | 0   |
| 1 | 0 | 0   |
| 1 | 1 | 1   |

XNOR is commonly used for:

* Equality comparison
* Digital comparators
* Error checking

---

# 12. Truth Tables

A truth table lists all possible input combinations and the corresponding output.

For `n` Boolean inputs:

```text
Number of combinations = 2^n
```

Examples:

| Inputs | Combinations |
| ------ | -----------: |
| 1      |            2 |
| 2      |            4 |
| 3      |            8 |
| 4      |           16 |
| 5      |           32 |

For three variables:

```text
A, B, C
```

there are:

```text
2³ = 8
```

possible combinations.

---

# 13. Boolean Expressions

A Boolean expression combines variables, constants, and operators.

Example:

```text
Y = AB + C
```

This means:

```text
Y = (A AND B) OR C
```

Another example:

```text
Y = A'B + BC
```

This contains:

* NOT
* AND
* OR

Boolean expressions describe the behavior of digital circuits.

---

# 14. Operator Precedence

Boolean operators are normally evaluated in this order:

1. Parentheses
2. NOT
3. AND
4. OR

For example:

```text
Y = A + BC'
```

is evaluated as:

```text
C'
```

then:

```text
BC'
```

then:

```text
A + BC'
```

Therefore:

```text
Y = A + (B · C')
```

Using parentheses makes expressions easier to understand.

---

# 15. Fundamental Boolean Laws

Boolean Algebra contains several important laws used to simplify expressions.

The most important laws are:

* Identity
* Null/Dominance
* Idempotent
* Complement
* Involution
* Commutative
* Associative
* Distributive
* Absorption
* De Morgan's laws

---

# 16. Identity Laws

The identity laws are:

```text
A + 0 = A
```

```text
A · 1 = A
```

Example:

```text
X + 0 = X
```

```text
X · 1 = X
```

---

# 17. Null or Dominance Laws

The null laws are:

```text
A + 1 = 1
```

```text
A · 0 = 0
```

Example:

```text
X + 1 = 1
```

```text
X · 0 = 0
```

---

# 18. Idempotent Laws

Repeating the same variable does not change the result.

```text
A + A = A
```

```text
A · A = A
```

Example:

```text
X + X = X
```

---

# 19. Complement Laws

A variable ORed with its complement gives `1`:

```text
A + A' = 1
```

A variable ANDed with its complement gives `0`:

```text
A · A' = 0
```

These are fundamental Boolean identities.

---

# 20. Involution Law

Double complementation returns the original variable.

```text
(A')' = A
```

Example:

```text
((X')') = X
```

---

# 21. Commutative Laws

The order of variables does not matter.

For OR:

```text
A + B = B + A
```

For AND:

```text
AB = BA
```

---

# 22. Associative Laws

The grouping of variables does not affect the result.

For OR:

```text
A + (B + C) = (A + B) + C
```

For AND:

```text
A(BC) = (AB)C
```

---

# 23. Distributive Laws

Boolean Algebra has two distributive laws.

### AND over OR

```text
A(B + C) = AB + AC
```

### OR over AND

```text
A + BC = (A + B)(A + C)
```

The second identity is different from ordinary algebra and is especially important in Boolean simplification.

---

# 24. Absorption Laws

The absorption laws are:

```text
A + AB = A
```

and:

```text
A(A + B) = A
```

Example:

```text
X + XY = X
```

The term `XY` is absorbed by `X`.

---

# 25. De Morgan's Theorems

De Morgan's theorems are among the most important rules in Boolean Algebra.

## First Theorem

The complement of an AND becomes the OR of the complements.

```text
(AB)' = A' + B'
```

## Second Theorem

The complement of an OR becomes the AND of the complements.

```text
(A + B)' = A'B'
```

General form:

```text
(ABC)' = A' + B' + C'
```

and:

```text
(A + B + C)' = A'B'C'
```

### Memory Rule

When a complement crosses a group:

```text
AND ↔ OR
```

and:

```text
each variable is complemented
```

---

# 26. Principle of Duality

The Principle of Duality states that if a Boolean identity is valid, its dual is also valid.

To obtain the dual:

```text
AND ↔ OR
0 ↔ 1
```

Variables remain unchanged.

Example:

```text
A + 0 = A
```

Dual:

```text
A · 1 = A
```

Another example:

```text
A + 1 = 1
```

Dual:

```text
A · 0 = 0
```

---

# 27. Simplification of Boolean Expressions

Boolean simplification reduces a complex expression into a simpler equivalent expression.

Example:

```text
Y = A + AB
```

Using absorption:

```text
Y = A
```

The simplified circuit requires fewer gates.

### Why simplify?

Simplification can reduce:

* Number of gates
* Number of transistors
* Area
* Power consumption
* Propagation delay
* Routing complexity
* Hardware cost

---

# 28. Common Boolean Simplification Patterns

## Pattern 1

```text
A + AB = A
```

## Pattern 2

```text
A(A+B) = A
```

## Pattern 3

```text
A + A'B = A + B
```

Proof:

```text
A + A'B
= (A + A')(A + B)
= 1(A + B)
= A + B
```

## Pattern 4

```text
AB + AB' = A
```

Proof:

```text
AB + AB'
= A(B+B')
= A(1)
= A
```

## Pattern 5

```text
(A+B)(A+C) = A + BC
```

---

# 29. SOP and POS

Two important forms of Boolean expressions are:

* SOP — Sum of Products
* POS — Product of Sums

---

# 30. Literal, Product Term, and Sum Term

## Literal

A literal is a variable or its complement.

Examples:

```text
A
B'
C
```

## Product Term

Variables are ANDed together.

Examples:

```text
AB
A'BC
XY'Z
```

## Sum Term

Variables are ORed together.

Examples:

```text
A+B
A'+B+C
X+Y'
```

---

# 31. Minterms

A minterm is a product term that contains every variable exactly once, either complemented or uncomplemented.

For two variables `A` and `B`:

```text
A'B'
A'B
AB'
AB
```

These correspond to:

| A | B | Minterm |
| - | - | ------- |
| 0 | 0 | A'B'    |
| 0 | 1 | A'B     |
| 1 | 0 | AB'     |
| 1 | 1 | AB      |

Minterms are commonly represented using:

```text
m0, m1, m2, ...
```

For example:

```text
A'B' = m0
A'B  = m1
AB'  = m2
AB   = m3
```

---

# 32. Maxterms

A maxterm is a sum term that contains every variable exactly once.

For two variables:

```text
A + B
A + B'
A' + B
A' + B'
```

Maxterms are represented using:

```text
M0, M1, M2, ...
```

A maxterm is `0` for exactly one input combination.

---

# 33. Canonical SOP

Canonical SOP is formed by ORing minterms corresponding to rows where the output is `1`.

Example:

| A | B | Y |
| - | - | - |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Rows with output `1` are:

```text
01
10
```

Therefore:

```text
Y = A'B + AB'
```

In minterm notation:

```text
Y = Σm(1,2)
```

---

# 34. Canonical POS

Canonical POS is formed by ANDing maxterms corresponding to rows where the output is `0`.

For the same truth table:

| A | B | Y |
| - | - | - |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Rows with output `0` are:

```text
00
11
```

Therefore:

```text
Y = (A+B)(A'+B')
```

In maxterm notation:

```text
Y = ΠM(0,3)
```

---

# 35. Standard SOP and POS

## Standard SOP

A Boolean expression written as:

```text
AB + CD + EF
```

is in SOP form.

It consists of:

```text
AND terms connected by OR
```

Example:

```text
Y = A'B + BC + AC'
```

## Standard POS

A Boolean expression written as:

```text
(A+B)(C+D)(E+F)
```

is in POS form.

It consists of:

```text
OR terms connected by AND
```

Example:

```text
Y = (A+B')(B+C)(A'+C')
```

---

# 36. Converting Between SOP and POS

A Boolean function can be represented using either minterms or maxterms.

If:

```text
Y = Σm(1,3,5,7)
```

and there are four variables, the complete set of minterms is:

```text
0–15
```

The missing minterms are:

```text
0,2,4,6,8,9,10,11,12,13,14,15
```

Therefore:

```text
Y = ΠM(0,2,4,6,8,9,10,11,12,13,14,15)
```

General relationship:

```text
Σm → rows where Y = 1
ΠM → rows where Y = 0
```

---

# 37. Boolean Expression from Truth Table

If you need to practice filling one row before writing the expression, use the [AND-to-OR trace](#first-pass).

A Boolean expression can be obtained directly from a truth table.

Steps:

1. Identify rows where output is `1`.
2. Write a minterm for each such row.
3. OR all minterms together.
4. Simplify if required.

Example:

| A | B | Y |
| - | - | - |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

Output is `1` for:

```text
01
10
11
```

Therefore:

```text
Y = A'B + AB' + AB
```

Simplification:

```text
Y = A + B
```

---

# 38. Truth Table from Boolean Expression

Given:

```text
Y = A + B'
```

create all possible input combinations:

| A | B | B' | Y |
| - | - | -- | - |
| 0 | 0 | 1  | 1 |
| 0 | 1 | 0  | 0 |
| 1 | 0 | 1  | 1 |
| 1 | 1 | 0  | 1 |

Therefore:

```text
Y = 1,0,1,1
```

for the four input combinations.

---

# 39. XOR/XNOR Algebra

Important XOR identities:

```text
A ⊕ 0 = A
```

```text
A ⊕ 1 = A'
```

```text
A ⊕ A = 0
```

```text
A ⊕ A' = 1
```

XOR is commutative:

```text
A ⊕ B = B ⊕ A
```

XOR is associative:

```text
A ⊕ (B ⊕ C) = (A ⊕ B) ⊕ C
```

XNOR can be expressed as:

```text
A ⊙ B = (A ⊕ B)'
```

or:

```text
A ⊙ B = AB + A'B'
```

---

# 40. Universal Gates

A universal gate can be used to implement any Boolean function.

The two universal gates are:

* NAND
* NOR

---

# 41. NAND as Universal Gate

![Two NAND gate symbols, with the first output tied to both inputs of the second](../images/nand-and.svg)

When both pins of a NAND receive the same signal, the gate inverts that signal. In this circuit, the second NAND inverts the first NAND’s output, so the combined circuit produces AND.

## NOT using NAND

Connect both inputs together:

```text
Y = (A·A)'
```

Since:

```text
A·A = A
```

therefore:

```text
Y = A'
```

## AND using NAND

First NAND:

```text
X = (AB)'
```

Then invert `X` using another NAND:

```text
Y = (X·X)'
```

Therefore:

```text
Y = AB
```

## OR using NAND

Using De Morgan:

```text
A+B = (A'B')'
```

Generate:

```text
A' = (AA)'
```

```text
B' = (BB)'
```

Then:

```text
Y = (A'B')'
```

Therefore OR can be implemented using NAND gates only.

---

# 42. NOR as Universal Gate

## NOT using NOR

```text
Y = (A+A)'
```

Therefore:

```text
Y = A'
```

## OR using NOR

First:

```text
X = (A+B)'
```

Then invert:

```text
Y = (X+X)'
```

Therefore:

```text
Y = A+B
```

## AND using NOR

Using De Morgan:

```text
AB = (A'+B')'
```

Generate:

```text
A' = (A+A)'
```

```text
B' = (B+B)'
```

Then:

```text
Y = (A'+B')'
```

Therefore AND can be implemented using NOR gates only.

---

# 43. Logic Function Implementation

A Boolean expression can be directly translated into gates.

Example:

```text
Y = AB + C
```

Implementation:

```text
A ──┐
    AND ──┐
B ──┘     │
          OR ── Y
C ────────┘
```

The implementation contains:

* One AND gate
* One OR gate

---

# 44. Karnaugh Maps

A Karnaugh Map, or K-Map, is a graphical method for simplifying Boolean expressions.

K-Maps are especially useful for:

* 2 variables
* 3 variables
* 4 variables
* Small 5-variable problems

K-Maps help identify groups of adjacent `1`s or `0`s and eliminate unnecessary variables.

---

# 45. 2-Variable K-Map

For variables `A` and `B`:

| A\B | 0  | 1  |
| --- | -- | -- |
| 0   | m0 | m1 |
| 1   | m2 | m3 |

Example:

```text
Y = Σm(1,3)
```

The cells `m1` and `m3` are grouped.

The common variable is:

```text
B = 1
```

Therefore:

```text
Y = B
```

---

# 46. 3-Variable K-Map

![Three-variable K-map showing two adjacent edge columns grouped by wraparound and simplified to C prime](../images/lesson-kmap-group.svg)

Look at the labels before grouping. Between columns `10` and `00` only B changes. Since A also varies across the rows, C is the only variable fixed in the group.

### Worked example with wraparound

For `F(A,B,C) = Σm(0,2,4,6)`, use A for the rows and BC for the columns.

| A ↓ / BC → | **00** | 01 | 11 | **10** |
| --- | --- | --- | --- | --- |
| 0 | **1** | 0 | 0 | **1** |
| 1 | **1** | 0 | 0 | **1** |

The two bold columns touch across the left and right edges. Group all four 1s. A and B vary across the group, while C stays 0, so `F = C′`.

For variables:

```text
A, B, C
```

the K-Map has:

```text
2 × 4 = 8 cells
```

The columns follow Gray-code order:

```text
00
01
11
10
```

This ordering ensures that adjacent cells differ by only one variable.

---

# 47. 4-Variable K-Map

For:

```text
A, B, C, D
```

there are:

```text
2⁴ = 16
```

cells.

Typical arrangement:

| AB\CD | 00 | 01 | 11 | 10 |
| ----- | -- | -- | -- | -- |
| 00    |    |    |    |    |
| 01    |    |    |    |    |
| 11    |    |    |    |    |
| 10    |    |    |    |    |

Both rows and columns use Gray-code ordering.

---

# 48. K-Map Grouping Rules

When simplifying using a K-Map:

1. Group only `1`s for SOP simplification.
2. Group only `0`s for POS simplification.
3. Groups must contain powers of two:

```text
1
2
4
8
16
...
```

4. Make groups as large as possible.
5. Groups may overlap.
6. Every required `1` must be covered.
7. Wrapping around edges is allowed.
8. Corner cells can be adjacent.
9. Diagonal cells are not adjacent.
10. Use the minimum number of groups when possible.

---

# 49. Don't-Care Conditions

Sometimes certain input combinations never occur or their output does not matter.

These are represented as:

```text
X
```

or:

```text
d
```

Don't-care conditions may be used as either:

```text
0
```

or:

```text
1
```

depending on which produces a simpler expression.

Example:

```text
Y = Σm(1,3,7) + d(5)
```

The don't-care cell `5` may be included in a group if it helps simplify the expression.

---

# 50. Prime Implicants

A prime implicant is a group in a K-Map that cannot be combined with another group to create a larger valid group.

Prime implicants represent simplified product terms.

---

# 51. Essential Prime Implicants

An essential prime implicant covers at least one `1` that is not covered by any other prime implicant.

Essential prime implicants must be included in the final simplified expression.

---

# 52. Hazards and Boolean Logic

Boolean simplification is also related to hazards in digital circuits.

A hazard is an unwanted temporary output transition caused by different propagation delays.

Common types include:

* Static-1 hazard
* Static-0 hazard
* Dynamic hazard

For example, a simplified expression may theoretically produce the correct logical result, but physical gate delays can cause a short unwanted pulse.

Hazard analysis becomes especially important in asynchronous and high-speed digital circuits.

---

# 53. Boolean Algebra in Digital Circuits

Boolean Algebra provides the mathematical representation of digital circuits.

For example:

```text
Y = AB + C
```

can be implemented using:

```text
AND → OR
```

A more complex circuit can first be converted into a Boolean expression, simplified, and then implemented.

Typical design flow:

```text
Specification
     ↓
Truth Table
     ↓
Boolean Expression
     ↓
Simplification
     ↓
Logic Gates
     ↓
RTL
     ↓
Synthesis
     ↓
Gate-Level Netlist
```

---

# 54. Boolean Algebra in RTL Design

Boolean expressions directly appear in Verilog RTL.

Example:

```verilog
module logic_example (
    input  A,
    input  B,
    input  C,
    output Y
);

assign Y = (A & B) | C;

endmodule
```

The Boolean expression is:

```text
Y = AB + C
```

Verilog operators include:

| Boolean Operation | Verilog      |   |
| ----------------- | ------------ | - |
| AND               | `&`          |   |
| OR                | `            | ` |
| NOT               | `~`          |   |
| XOR               | `^`          |   |
| XNOR              | `~^` or `^~` |   |

---

# 55. Boolean Optimization and Synthesis

Consider:

```text
Y = A + AB
```

Using Boolean Algebra:

```text
Y = A
```

The original expression requires an AND gate and an OR gate.

The optimized expression requires only:

```text
Y = A
```

Therefore, Boolean optimization can reduce hardware complexity.

In an RTL-to-gate synthesis flow:

```text
Verilog RTL
     ↓
Elaboration
     ↓
Logic Optimization
     ↓
Technology Mapping
     ↓
Gate-Level Netlist
```

Tools such as Yosys perform logic optimization during synthesis.

Boolean Algebra helps understand why synthesis tools can transform:

```text
A + AB
```

into:

```text
A
```

while preserving functionality.

---

# 56. Worked Examples

## Example 1: Simplify

```text
Y = A + AB
```

Using absorption:

```text
A + AB = A
```

Therefore:

```text
Y = A
```

---

## Example 2: Simplify

```text
Y = AB + AB'
```

Factor `A`:

```text
Y = A(B+B')
```

Using complement:

```text
B+B' = 1
```

Therefore:

```text
Y = A
```

---

## Example 3: Simplify

```text
Y = A + A'B
```

Using the distributive identity:

```text
A + A'B
= (A+A')(A+B)
```

Since:

```text
A+A' = 1
```

therefore:

```text
Y = A+B
```

---

## Example 4: Simplify

```text
Y = (A+B)(A+B')
```

Using:

```text
(X+Y)(X+Z) = X+YZ
```

we get:

```text
Y = A + BB'
```

Since:

```text
BB' = 0
```

therefore:

```text
Y = A
```

---

## Example 5: Apply De Morgan's Theorem

Given:

```text
Y = (AB)'
```

Using De Morgan:

```text
Y = A' + B'
```

---

## Example 6: Apply De Morgan's Theorem

Given:

```text
Y = (A+B+C)'
```

Therefore:

```text
Y = A'B'C'
```

---

## Example 7: SOP from Truth Table

Given:

| A | B | C | Y |
| - | - | - | - |
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 |

Rows with output `1`:

```text
001
011
101
110
111
```

Therefore:

```text
Y = A'B'C + A'BC + AB'C + ABC' + ABC
```

In minterm notation:

```text
Y = Σm(1,3,5,6,7)
```

This can then be simplified using Boolean Algebra or a K-Map.

---

# 57. Common Mistakes

## Mistake 1

Treating Boolean Algebra exactly like ordinary algebra.

For example:

```text
A + A = A
```

not:

```text
2A
```

---

## Mistake 2

Forgetting that:

```text
A + A' = 1
```

but:

```text
AA' = 0
```

---

## Mistake 3

Incorrect De Morgan transformation.

Wrong:

```text
(AB)' = A'B'
```

Correct:

```text
(AB)' = A' + B'
```

Wrong:

```text
(A+B)' = A'+B'
```

Correct:

```text
(A+B)' = A'B'
```

---

## Mistake 4

Confusing XOR with OR.

OR:

```text
1 + 1 = 1
```

XOR:

```text
1 ⊕ 1 = 0
```

---

## Mistake 5

Incorrect K-Map adjacency.

Diagonal cells are not adjacent.

K-Map adjacency follows Gray-code ordering.

---

## Mistake 6

Creating K-Map groups with invalid sizes.

Valid groups:

```text
1, 2, 4, 8, 16
```

Invalid examples:

```text
3
5
6
7
```

---

## Mistake 7

Forgetting wrap-around adjacency.

The first and last rows or columns can be adjacent.

---

# 58. Interview Questions

### Basic

1. What is Boolean Algebra?
2. What are Boolean variables?
3. What are Boolean constants?
4. What are the three basic Boolean operations?
5. What is the difference between Boolean Algebra and ordinary algebra?
6. What is a truth table?
7. How many combinations are possible for `n` Boolean variables?
8. What is the precedence of Boolean operators?

### Boolean Laws

9. State the identity laws.
10. State the null laws.
11. State the idempotent laws.
12. State the complement laws.
13. State the involution law.
14. State the commutative laws.
15. State the associative laws.
16. State the distributive laws.
17. State the absorption laws.
18. Explain the Principle of Duality.

### De Morgan

19. State De Morgan's first theorem.
20. State De Morgan's second theorem.
21. Simplify `(AB)'`.
22. Simplify `(A+B)'`.
23. Why are De Morgan's theorems important in digital design?

### SOP/POS

24. What is SOP?
25. What is POS?
26. What is a minterm?
27. What is a maxterm?
28. What is canonical SOP?
29. What is canonical POS?
30. What is the difference between a minterm and a maxterm?
31. What does `Σm` mean?
32. What does `ΠM` mean?

### Gates

33. What is a universal gate?
34. Why is NAND called a universal gate?
35. Why is NOR called a universal gate?
36. How can NOT be implemented using NAND?
37. How can AND be implemented using NAND?
38. How can OR be implemented using NAND?
39. How can AND be implemented using NOR?

### K-Maps

40. What is a Karnaugh Map?
41. Why is Gray-code ordering used in K-Maps?
42. What are valid K-Map group sizes?
43. Can K-Map groups overlap?
44. Can K-Map groups wrap around?
45. What is a prime implicant?
46. What is an essential prime implicant?
47. What is a don't-care condition?
48. What is the difference between SOP and POS K-Map simplification?

### RTL and Synthesis

49. How is Boolean Algebra related to Verilog?
50. Which Verilog operator represents AND?
51. Which Verilog operator represents OR?
52. Which Verilog operator represents XOR?
53. Why is Boolean simplification important in synthesis?
54. How can Boolean optimization reduce hardware?
55. How does Yosys optimize Boolean logic?

---

# 59. Practice Problems

## Boolean Laws

1. Simplify:

```text
A + A
```

2. Simplify:

```text
AA
```

3. Simplify:

```text
A + 0
```

4. Simplify:

```text
A · 1
```

5. Simplify:

```text
A + A'
```

6. Simplify:

```text
AA'
```

7. Simplify:

```text
A + AB
```

8. Simplify:

```text
A(A+B)
```

9. Simplify:

```text
AB + AB'
```

10. Simplify:

```text
A + A'B
```

---

## De Morgan's Theorems

11. Simplify:

```text
(AB)'
```

12. Simplify:

```text
(A+B)'
```

13. Simplify:

```text
(ABC)'
```

14. Simplify:

```text
(A+B+C)'
```

15. Apply De Morgan's theorem:

```text
(AB + C)'
```

---

## SOP/POS

16. Convert the following truth table into SOP:

| A | B | Y |
| - | - | - |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

17. Convert the same truth table into POS.

18. Write the minterm representation.

19. Write the maxterm representation.

20. Convert:

```text
Σm(1,3,5,7)
```

into POS notation.

---

## K-Map

21. Simplify:

```text
Y = Σm(1,3)
```

22. Simplify:

```text
Y = Σm(1,3,5,7)
```

23. Simplify:

```text
Y = Σm(0,2,4,6)
```

24. Simplify a three-variable function using a K-Map.

25. Simplify a four-variable function using a K-Map.

26. Solve a K-Map containing don't-care conditions.

---

## Digital Logic

27. Implement NOT using NAND gates.

28. Implement AND using NAND gates.

29. Implement OR using NAND gates.

30. Implement NOT using NOR gates.

31. Implement AND using NOR gates.

32. Implement OR using NOR gates.

33. Implement XOR using basic gates.

34. Implement XNOR using basic gates.

---

## RTL

35. Write Verilog RTL for:

```text
Y = AB + C
```

36. Write Verilog RTL for:

```text
Y = A'B + AB'
```

37. Write a Verilog module for a two-input XOR gate.

38. Write a Verilog module for a two-input XNOR gate.

39. Synthesize the RTL using Yosys and inspect the optimized logic.

---

# 60. Summary

Boolean Algebra provides the mathematical foundation for digital logic.

The most important concepts are:

```text
Boolean Variables
      ↓
Boolean Operators
      ↓
Truth Tables
      ↓
Boolean Laws
      ↓
De Morgan's Theorems
      ↓
SOP / POS
      ↓
Minterms / Maxterms
      ↓
Karnaugh Maps
      ↓
Logic Simplification
      ↓
Logic Gates
      ↓
RTL Design
      ↓
Logic Synthesis
```

The most important laws to remember are:

```text
A + 0 = A
A · 1 = A

A + 1 = 1
A · 0 = 0

A + A = A
A · A = A

A + A' = 1
A · A' = 0

(A')' = A

A + AB = A
A(A+B) = A

(AB)' = A' + B'
(A+B)' = A'B'
```

Boolean Algebra connects mathematical logic to physical digital hardware.

A Boolean expression can be transformed into:

```text
Truth Table
      ↓
Logic Circuit
      ↓
Verilog RTL
      ↓
Synthesized Logic
      ↓
Gate-Level Netlist
```

Therefore, mastering Boolean Algebra is an important step toward RTL Design, FPGA Design, ASIC Design, Computer Architecture, and Processor Design.

---

# 61. References

* Digital Design — M. Morris Mano
* Digital Fundamentals — Thomas L. Floyd
* Digital Design and Computer Architecture — David Harris and Sarah Harris
* Computer Organization and Design — Patterson & Hennessy
* CMOS VLSI Design — Weste & Harris
* IEEE Standard Logic Symbols and Boolean Logic References
* Verilog HDL References
* Yosys Open SYnthesis Suite Documentation
