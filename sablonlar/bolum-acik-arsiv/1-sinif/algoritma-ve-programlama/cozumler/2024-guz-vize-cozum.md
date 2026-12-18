# 2024 Güz Vize — Açıklamalı Çözümler (Örnek Şablon)

> Bu çözümler öğrenciler tarafından topluluk katkısıyla hazırlanmıştır. Daha iyi veya alternatif bir çözümünüz varsa Pull Request açabilirsiniz.

## Soru 1: Asal Sayı Kontrolü

Bir `n` sayısının asal olması için `n >= 2` olmalı ve `2`'den `sqrt(n)`'e kadar hiçbir tam sayıya tam bölünmemelidir.

```python
import math


def asal_mi(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True
```

- **Zaman Karmaşıklığı:** `O(sqrt(n))`
- **Alan Karmaşıklığı:** `O(1)`
