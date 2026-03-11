import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import random
import string
import os
from hll import HyperLogLog


def run_analysis():
    p_values = range(4, 15)
    test_data_size = 20000

    test_data = set(''.join(random.choices(string.ascii_letters, k=10)) for _ in range(test_data_size))
    true_count = len(test_data)

    errors = []
    m_values = []

    print(f"Analiz baslatildi (Gercek Sayi: {true_count})")
    print(f"{'p':<5} | {'Kova (m)':<10} | {'Tahmin':<10} | {'Hata %':<10}")
    print("-" * 45)

    for p in p_values:
        hll = HyperLogLog(p=p)
        for d in test_data:
            hll.add(d)

        estimate = hll.count()
        error = abs(estimate - true_count) / true_count * 100

        errors.append(error)
        m_values.append(1 << p)

        print(f"{p:<5} | {1 << p:<10} | {estimate:<10} | %{error:.2f}")

    # Grafik Çizimi
    plt.figure(figsize=(10, 6))
    plt.plot(m_values, errors, marker='o', linestyle='-', color='red', linewidth=2)
    plt.xscale('log', base=2)
    plt.title('HyperLogLog: Kova Sayisi (m) vs Hata Payi (%)')
    plt.xlabel('Kova Sayisi (m = 2^p)')
    plt.ylabel('Hata Yuzdesi (%)')
    plt.grid(True, which="both", ls="--", alpha=0.5)

    file_path = os.path.join(os.getcwd(), "hata_analizi.png")
    plt.savefig(file_path)
    print(f"\nGRAFIK BASARIYLA OLUSTURULDU!")
    print(f"Dosya Yolu: {file_path}")


if __name__ == "__main__":
    run_analysis()