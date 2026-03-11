import hashlib
import math


class HyperLogLog:
    def __init__(self, p=10):
        if not (4 <= p <= 16):
            raise ValueError("p degeri analiz icin 4 ile 16 arasinda olmalidir.")
        self.p = p
        self.m = 1 << p
        self.registers = [0] * self.m
        self.alpha_m = self._get_alpha()

    def _get_alpha(self):
        if self.m == 16:
            return 0.673
        elif self.m == 32:
            return 0.697
        elif self.m == 64:
            return 0.709
        else:
            return 0.7213 / (1 + 1.079 / self.m)

    def _hash(self, value):
        hash_bytes = hashlib.sha256(str(value).encode('utf-8')).digest()
        return int.from_bytes(hash_bytes[:8], byteorder='big')

    def _rho(self, w):
        if w == 0: return 64 - self.p + 1
        binary_val = bin(w).lstrip('-0b').zfill(64 - self.p)
        return binary_val.find('1') + 1

    def add(self, value):
        x = self._hash(value)
        idx = x >> (64 - self.p)
        w = x & ((1 << (64 - self.p)) - 1)
        self.registers[idx] = max(self.registers[idx], self._rho(w))

    def count(self):
        z = sum(2.0 ** -reg for reg in self.registers)
        estimate = self.alpha_m * (self.m ** 2) / z

        # Kucuk veri duzeltmesi
        if estimate <= 2.5 * self.m:
            v = self.registers.count(0)
            if v != 0:
                estimate = self.m * math.log(self.m / v)
        return int(estimate)

    def merge(self, other):
        if self.p != other.p:
            raise ValueError("P degerleri ayni olmali!")
        for i in range(self.m):
            self.registers[i] = max(self.registers[i], other.registers[i])