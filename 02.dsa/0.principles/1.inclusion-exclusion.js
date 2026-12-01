/*
INCLUSION–EXCLUSION PRINCIPLE

The Inclusion–Exclusion Principle is a counting technique used to count elements in multiple sets without counting overlapping elements more than once.

It is commonly used in:
- Counting problems
- Sets
- Divisibility
- Combinatorics
- Number theory
- DSA

1. EXAMPLE WITH TWO SETS

Imagine a class of 30 students:
- 18 students play Cricket.
- 12 students play Football.
- 5 students play both Cricket and Football.

Let:
A = Students who play Cricket
B = Students who play Football

If we simply add:
18 + 12 = 30

We have counted the 5 students who play both Cricket and Football twice.

Therefore, we subtract the overlap once:

Formula:
|A ∪ B| = |A| + |B| - |A ∩ B|

Calculation:
18 + 12 - 5 = 25

Therefore, 25 students play at least one of the two sports.

2. WHY DO WE SUBTRACT THE INTERSECTION?

When we add the two groups, the students who belong to both groups are counted twice.

| Group | Count |
|-------|-------|
| Cricket | 18 |
| Football | 12 |
| Total before correction | 30 |
| Students counted twice (both) | 5 |
| Correct total | 25 |

We subtract the overlap once to ensure everyone is counted exactly once.

3. INCLUSION–EXCLUSION FORMULA FOR THREE SETS

For three sets A, B and C:

|A ∪ B ∪ C| =
|A| + |B| + |C|
- |A ∩ B| - |A ∩ C| - |B ∩ C|
+ |A ∩ B ∩ C|

The logic:
- Add the individual sets.
- Subtract pairwise overlaps.
- Add the triple intersection back.

Why do we add the triple intersection back?

Elements belonging to all three sets are initially counted 3 times.
Then, they are subtracted 3 times through the pairwise intersections.
They are left with zero counts, but we need to count them exactly once.

Therefore, we add the triple intersection back once.

4. DSA EXAMPLE: NUMBERS DIVISIBLE BY 2 OR 3

Question:
How many numbers from 1 to 100 are divisible by 2 or 3?

Numbers divisible by 2 = 50
Numbers divisible by 3 = 33
Numbers divisible by both 2 and 3 = 16
(These are numbers divisible by 6.)

Using Inclusion–Exclusion:

50 + 33 - 16 = 67

Answer = 67

We subtract 16 because numbers divisible by both 2 and 3 would otherwise be counted twice.

5. GENERAL FORMULA FOR TWO SETS

|A ∪ B| = |A| + |B| - |A ∩ B|

Where:
- A ∪ B = Elements belonging to A or B or both.
- A ∩ B = Elements belonging to both A and B.

6. GENERAL FORMULA FOR THREE SETS

|A ∪ B ∪ C| =
|A| + |B| + |C|
- |A ∩ B| - |A ∩ C| - |B ∩ C|
+ |A ∩ B ∩ C|

CORE IDEA:
Correct overcounting caused by overlapping sets.
*/