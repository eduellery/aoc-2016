class Day19:
    def __init__(self, size: int):
        self.size = size

    def solve1(self) -> int:
        return int(bin(self.size)[3:] + "0", 2) + 1

    def solve2(self) -> int:
        if self.size == 1:
            # Corner case...
            return 1
        winner = 1
        while winner * 3 < self.size:
            winner *= 3
        if self.size <= 2 * winner:
            return self.size - winner
        return 2 * self.size - 3 * winner

