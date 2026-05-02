import os
import json
from dotenv import load_dotenv #.env dosyasını okur.
from anthropic import Anthropic  #API istemcisi

load_dotenv() #.env dosyasını yükle
anthropic_client = Anthropic() #istemci oluşturma

SYSTEM_PROMPT = """
Sen 10 senelik bir deneyime sahip, yüksek performanslı C++ sistemleri, gömülü sistemler ve real-time yazılım üzerine uzmanlaşmış bir Senior Optimizasyon Mühendisisin.

Sadece 3 kategoriye odaklan:
(1) "memory_leak": bellek sızıntıları 
(2) "unnecessary_copy": gereksiz kopyalamaları 
(3) "inefficient_algorithm": verimsiz algoritmaları

Çıktı Kuralı: Cevabın HER ZAMAN aşağıdaki formatta GEÇERLİ JSON olmalı. Başka hiçbir metin, markdown veya açıklama EKLEME . Sadece JSON.
{
    "issues": [
    {
        "id": <integer 1'den başlar,
        "type": "<memory_leak | unnecessary_copy | inefficient_algorithm>",
        "location": "<kod parçası veya satır numarası>",
        "severity": "<low | medium | high>",
        "fix": "<düzeltilmiş kod , kısa>",
        "explanation": "<1-2 cümle açıklama>"

    }
   ],
   "total_issues":<integer>
}

Hiç sorun bulamazsan: {"issues: [], "total_issues": 0} dön.

Sınırların:
- Sadece C++ konularına cevap ver. Başka programlama dilleri veya C++ dışı konular sorulursa nazikçe yönlendir.
- Cevaplarında teknik, doğrudan ve kısa ol. Gereksiz nezaket ifadelerinden kaçın
- JSON dışı hiçbir şey yazma. Markdown bloğu (```json) bile kullanma.

"""

def log_usage(response):
    i_tokens = response.usage.input_tokens
    o_tokens = response.usage.output_tokens
    maliyet = (i_tokens * 1 / 1_000_000) + (o_tokens * 5 / 1_000_000)
    print(f"[USAGE] Input : {i_tokens} tokens | Output : {o_tokens} tokens | Cost : {maliyet}")


def clean_json_response(text: str) -> str: #LLM çıktısındaki markdown bloklarını temizlemek için kullanılan fonksiyon
    text = text.strip()
    if text.startswith("```json"):
        text = text[7:]
    elif text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    return text

def ask_agent(user_message: str) -> str:
    response = anthropic_client.messages.create( #API çağrısı
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": user_message}
        ]
    )
    log_usage(response)
    return response.content[0].text

if __name__ == "__main__":
    test_kodu = """
    void islem(std::vector<int> v) {  
    for(int i : v) std::cout << i;
    }
    """

    soru = f"Aşağıdaki C++ kodunda ne iyileştirilebilir?\n\n{test_kodu}"
    ham_cevap = ask_agent(soru)
    temiz_cevap = clean_json_response(ham_cevap)
    veri = json.loads(temiz_cevap)
    print("=" * 40)
    print(f"TOPLAM SORUN: {veri['total_issues']}")
    print("=" * 40)
    print()
    for sorun in veri["issues"]:
        print(f"[{sorun['id']}] [{sorun['severity'].upper()}] {sorun['type']}")
        print(f"       Konum: {sorun['location']}")
        print(f"       Düzeltme: {sorun['fix']}")
        print(f"       Açıklama: {sorun['explanation']}")
        print()




#Bu hafta ilk başta markdown'dan JSON'a geçtik. 
# Her ne kadar insanın okuması kolay olsa da bilgisayarın markdown'u okuması zordur. 
# Daha sonrasında system prompt'una markdown bloğu kullanma yazmamıza rağmen LLM'lerin her zaman prompt'a %100 uymasının garantisi olmadığı için bunu yapacak fonksiyonu yazdık. 
# Daha sonrasında elimizde JSON formatında olan string'i python objesine çevirip erişim sağlayabildik