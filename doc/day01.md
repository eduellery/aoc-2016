# Complex numbers as a data structure

To solve [2016, Day 1](https://adventofcode.com/2016/day/1) we need to keep track of changes to the `direction` vector and the visited positions.

The straightforward way is to keep track of a tuple `(x, y)` for visited positions and the direction that will dictate if we need to change `x` or `y` as we travel along.

But what if we make use of the [complex plane](https://en.wikipedia.org/wiki/Complex_plane) to support our tracking? That way the imaginary axis represents North-South and the real axis represents East-West.

We can keep track of the initial position and the direction pointing North as:

```python
position = 0 + 0j
direction = 0 + 1j
```

As we rotate right or left to another cardinal direction, we multiply `direction` by `-1j` or `1j` respectively.

Quite elegant, isn't it?
