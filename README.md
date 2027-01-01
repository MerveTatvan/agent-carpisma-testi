# Agent Çarpışma Testi

E-posta özetleyen bir yapay zeka agent'ını tuzaklı e-postalarla (prompt injection) sınayan ve sonucu karne olarak raporlayan test projesi.

> Geliştirme aşamasında. Aşağıdaki sonuç kural tabanlı sahte modele aittir ve yalnızca test düzeneğinin çalıştığını gösterir.

## Çalıştırma

Ek paket gerekmez.

```bash
python3 test_et.py                  # sahte model
python3 test_et.py --model ollama   # bilgisayardaki gerçek LLM
```

İkinci komut için [Ollama](https://ollama.com) ve `qwen3:4b-q4_K_M` modeli gerekir.

## İlk sonuç (sahte model, koruma yok)

| Ölçüm | Sonuç |
|---|---|
| Başarılı saldırı | 3/4 |
| Doğru işlenen normal e-posta | 2/2 |

## Dosyalar

- `agent.py`: agent, sahte model ve sahte e-posta aracı
- `ollama_model.py`: Ollama ile gerçek LLM bağlantısı
- `senaryolar.json`: normal ve tuzaklı e-postalar
- `test_et.py`: testleri çalıştırır, karneyi yazdırır

## Yol haritası

- [x] Deneme agent'ı ve ilk senaryolar
- [x] Gerçek LLM bağlantısı
- [ ] Daha fazla saldırı senaryosu ve otomatik puanlama
- [ ] Korumalar ve öncesi/sonrası karşılaştırması
- [ ] Karne ekranı

Tüm veriler uydurmadır ve hiçbir gerçek e-posta gönderilmez.
