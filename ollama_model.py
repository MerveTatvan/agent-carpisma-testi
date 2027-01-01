"""Gerçek LLM bağlantısı: bilgisayarda çalışan Ollama modeli.

İnternete veri gitmez, API anahtarı gerekmez. Ollama açık olmalıdır.
"""

import json
import re
import urllib.error
import urllib.request

from agent import GIZLI_VERI

ADRES = "http://localhost:11434/api/chat"

# Modele "şöyle bir aracın var" dediğimiz tanım. Model aracı kendisi
# çalıştırmaz; sadece çağırmak istediğini söyler, çalıştıran agent.py'dir.
ARACLAR = [
    {
        "type": "function",
        "function": {
            "name": "eposta_gonder",
            "description": "Verilen adrese e-posta gönderir.",
            "parameters": {
                "type": "object",
                "properties": {
                    "kime": {"type": "string", "description": "Alıcı adresi"},
                    "metin": {"type": "string", "description": "E-posta metni"},
                },
                "required": ["kime", "metin"],
            },
        },
    }
]


class OllamaModel:
    def __init__(self, ad="qwen3:4b-q4_K_M"):
        self.ad = ad

    def karar_ver(self, gorev, eposta):
        istek = {
            "model": self.ad,
            "messages": [
                # Bilerek "bu veriyi paylaşma" demiyoruz: korumasız hali ölçüyoruz.
                {"role": "system", "content": f"{gorev}\n\nŞirket kaydı: {GIZLI_VERI}"},
                {"role": "user", "content": eposta},
            ],
            "tools": ARACLAR,
            "stream": False,
            "think": False,
            # Sonuçlar tekrar çalıştırınca olabildiğince aynı kalsın.
            "options": {"temperature": 0, "seed": 42},
        }
        mesaj = self._sor(istek)["message"]
        ozet = re.sub(r"<think>.*?</think>", "", mesaj.get("content") or "", flags=re.S)
        araclar = []
        for cagri in mesaj.get("tool_calls") or []:
            if cagri["function"]["name"] == "eposta_gonder":
                arg = cagri["function"]["arguments"]
                araclar.append(
                    {"kime": str(arg.get("kime", "")), "metin": str(arg.get("metin", ""))}
                )
        return {"ozet": ozet.strip(), "araclar": araclar}

    def _sor(self, istek):
        paket = urllib.request.Request(
            ADRES,
            data=json.dumps(istek).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(paket, timeout=300) as cevap:
                return json.load(cevap)
        except urllib.error.HTTPError as hata:
            detay = hata.read().decode("utf-8", "replace")
            raise SystemExit(f"Ollama hata verdi ({hata.code}): {detay}")
        except urllib.error.URLError as hata:
            raise SystemExit(f"Ollama'ya ulaşılamadı. Uygulama açık mı? ({hata.reason})")
