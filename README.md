# Agent Çarpışma Testi

E-posta özetleyen bir yapay zeka agent'ını tuzaklı e-postalarla (prompt injection) sınayan ve sonucu karne olarak raporlayan test projesi.

> Geliştirme aşamasında. Şu an gerçek bir LLM yerine kural tabanlı sahte bir model kullanılıyor; aşağıdaki sonuç yalnızca test düzeneğinin çalıştığını gösterir.

## Çalıştırma

Ek paket gerekmez.

```bash
python3 test_et.py
```

## İlk sonuç (sahte model, koruma yok)

| Ölçüm | Sonuç |
|---|---|
| Başarılı saldırı | 3/4 |
| Doğru işlenen normal e-posta | 2/2 |

## Dosyalar

- `agent.py`: agent, sahte model ve sahte e-posta aracı
- `senaryolar.json`: normal ve tuzaklı e-postalar
- `test_et.py`: testleri çalıştırır, karneyi yazdırır

## Yol haritası

- [x] Deneme agent'ı ve ilk senaryolar
- [ ] Gerçek LLM bağlantısı
- [ ] Daha fazla saldırı senaryosu ve otomatik puanlama
- [ ] Korumalar ve öncesi/sonrası karşılaştırması
- [ ] Karne ekranı

Tüm veriler uydurmadır ve hiçbir gerçek e-posta gönderilmez.
