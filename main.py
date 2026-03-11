from hll import HyperLogLog


def test_merge():
    hll1 = HyperLogLog(p=10)
    hll2 = HyperLogLog(p=10)

    # Birinci set: 1'den 1000'e kadar sayılar
    for i in range(1000):
        hll1.add(f"data_{i}")

    # İkinci set: 500'den 1500'e kadar sayılar (Bazıları ortak!)
    for i in range(500, 1500):
        hll2.add(f"data_{i}")

    # Birleştirme öncesi tahminler
    print(f"HLL1 Tahmini: {hll1.count()}")
    print(f"HLL2 Tahmini: {hll2.count()}")

    # HLL1 içine HLL2'yi birleştir
    hll1.merge(hll2)

    print("-" * 20)
    print(f"Birlestirme Sonrasi Tahmin: {hll1.count()}")
    print(f"(Gerçekte 0-1500 arası 1500 benzersiz öğe olmalı)")


if __name__ == "__main__":
    test_merge()