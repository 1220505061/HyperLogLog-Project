# HyperLogLog (HLL) - Cardinality Estimation Project

Bu proje, Büyük Veri Analitiği dersi kapsamında **HyperLogLog (HLL)** algoritmasını kullanarak "Küme Büyüklüğü Tahmini" (Cardinality Estimation) problemini çözmek amacıyla geliştirilmiştir.

## 🚀 Özellikler
* **Sıfırdan HLL Tasarımı:** Herhangi bir hazır kütüphane kullanılmadan algoritma kodlanmıştır.
* **Yüksek Kaliteli Hashing:** Veri dağılımı için SHA-256 tabanlı hashleme kullanılmıştır.
* **Düzeltme Faktörleri:** Küçük ve büyük veri setleri için bias düzeltmeleri uygulanmıştır.
* **Birleştirilebilir (Mergeable):** İki farklı HLL yapısı veri kaybı olmadan birleştirilebilir.
* **Hata Analizi:** Kova sayısı ($m$) ile hata payı arasındaki ilişki grafiksel olarak incelenmiştir.

## 📁 Proje Yapısı
* `hll.py`: Algoritmanın ana sınıfı ve matematiksel fonksiyonlar.
* `main.py`: Merge ve temel sayım testleri.
* `utils.py`: Hata analizi ve görselleştirme araçları.

## 📊 Algoritma Analizi
Teorik hata sınırı $1.04 / \sqrt{m}$ formülü ile hesaplanmaktadır. Yapılan testlerde $p=10$ (1024 kova) için hata payının %3'ün altında kaldığı gözlemlenmiştir.