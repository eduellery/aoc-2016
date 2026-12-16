# The importance of patterns

While solving [2016, Day 19](https://adventofcode.com/2016/day/19), I realized I didn't need to count the presents at all. Instead, I could represent the elves as a linked list, where each elf points to their next victim. Eliminating an elf and taking their present involved reassigning the pointer of the taker to skip over the victim. This simple approach worked efficiently. When an elf's next victim pointed back to themselves, it signified they were the last one standing.

Here's the core logic in Python:

```python
while self.elves[i] != i:
    self.elves[i] = self.elves[self.elves[i]]
    i = self.elves[i]
```

## The challenge of Part 2

The complexity increased in Part 2 due to the new rules, which required dynamic resizing of the list. Using basic math and modular operations, I identified the next victim in front of the current elf. Although the solution worked, it took around 5 minutes for the large input. I suspected a better data structure could improve the efficiency, but this exploration unexpectedly led to an optimized solution for Part 1 instead.

## Discovering the Josephus Problem

While researching, I came across the [Josephus problem](https://en.wikipedia.org/wiki/Josephus_problem), beautifully explained in [this Numberphile video](https://www.youtube.com/watch?v=uCsD3ZGzMgE). What fascinated me was not just the solution but the empirical approach of testing different inputs to uncover patterns. The formula itself emerges from these observations:

```python
int(bin(self.size)[3:] + "0", 2) + 1
```

## Observing patterns for Part 2

Exploring the second part revealed intriguing patterns in the first 100 inputs and their results:

| input | result | input | result | input | result | input | result | input | result |
|-------|--------|-------|--------|-------|--------|-------|--------|-------|--------|
|  1    |  1     |  21   |  15    |  41   |  14    |  61   |  41    |  81   |  81    |
|  2    |  1     |  22   |  17    |  42   |  15    |  62   |  43    |  82   |  1     |
|  3    |  3     |  23   |  19    |  43   |  16    |  63   |  45    |  83   |  2     |
|  4    |  1     |  24   |  21    |  44   |  17    |  64   |  47    |  84   |  3     |
|  5    |  2     |  25   |  23    |  45   |  18    |  65   |  49    |  85   |  4     |
|  6    |  3     |  26   |  25    |  46   |  19    |  66   |  51    |  86   |  5     |
|  7    |  5     |  27   |  27    |  47   |  20    |  67   |  53    |  87   |  6     |
|  8    |  7     |  28   |  1     |  48   |  21    |  68   |  55    |  88   |  7     |
|  9    |  9     |  29   |  2     |  49   |  22    |  69   |  57    |  89   |  8     |
|  10   |  1     |  30   |  3     |  50   |  23    |  70   |  59    |  90   |  9     |
|  11   |  2     |  31   |  4     |  51   |  24    |  71   |  61    |  91   |  10    |
|  12   |  3     |  32   |  5     |  52   |  25    |  72   |  63    |  92   |  11    |
|  13   |  4     |  33   |  6     |  53   |  26    |  73   |  65    |  93   |  12    |
|  14   |  5     |  34   |  7     |  54   |  27    |  74   |  67    |  94   |  13    |
|  15   |  6     |  35   |  8     |  55   |  29    |  75   |  69    |  95   |  14    |
|  16   |  7     |  36   |  9     |  56   |  31    |  76   |  71    |  96   |  15    |
|  17   |  8     |  37   |  10    |  57   |  33    |  77   |  73    |  97   |  16    |
|  18   |  9     |  38   |  11    |  58   |  35    |  78   |  75    |  98   |  17    |
|  19   |  11    |  39   |  12    |  59   |  37    |  79   |  77    |  99   |  18    |
|  20   |  13    |  40   |  13    |  60   |  39    |  80   |  79    |  100  |  19    |

(And so on...)

A connection emerged between the input and the nearest lower power of 3 (1, 3, 9, 27, 81...). After each power of 3, the result restarts at 1 and grows by 1 per input until the input reaches twice that power. From there it grows by 2 per input until the input reaches the next power of 3, where the result equals the input. This insight led to the following algorithm, excluding the corner case of a single elf:

```python
winner = 1
while winner * 3 < self.size:
    winner *= 3
if self.size <= 2 * winner:
    return self.size - winner
return 2 * self.size - 3 * winner
```

## From minutes to milliseconds

With this optimized algorithm, the solution time dropped from 5 minutes to mere milliseconds—a striking improvement. This experience underscored the power of pattern recognition and empirical problem-solving in algorithm design.
