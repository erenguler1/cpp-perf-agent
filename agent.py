import os
import json
from dotenv import load_dotenv #.env dosyasını okur.
from anthropic import Anthropic  #API istemcisi
from prompts import SYSTEM_PROMPT # promptlar için prompts.py dosyası oluştur ve system prompt'u import ettik

load_dotenv() #.env dosyasını yükle
anthropic_client = Anthropic() #istemci oluşturma


def log_usage(response):
    i_tokens = response.usage.input_tokens
    o_tokens = response.usage.output_tokens
    maliyet = (i_tokens * 1 / 1_000_000) + (o_tokens * 5 / 1_000_000)
    print(f"[USAGE] Input : {i_tokens} tokens | Output : {o_tokens} tokens | Cost : {maliyet}")
    return maliyet


def clean_json_response(text: str) -> str: #LLM çıktısındaki markdown bloklarını temizlemek için kullanılan fonksiyon
    text = text.strip()
    if text.startswith("```json"):
        text = text[7:]
    elif text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    return text

def ask_agent(user_message: str) -> tuple[str,float]:
    response = anthropic_client.messages.create( #API çağrısı
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": user_message}
        ]
    )
    cost = log_usage(response)
    return response.content[0].text,cost

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Kullanım: python agent.py <dosya.cpp>")
        sys.exit(1)

    with open(sys.argv[1], "r") as f:
        cpp_kodu = f.read()

    soru = f"Aşağıdaki C++ kodunda ne iyileştirilebilir?\n\n{cpp_kodu}"
    ham_cevap, _ = ask_agent(soru)   # ask_agent (cevap, maliyet) döndürüyor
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