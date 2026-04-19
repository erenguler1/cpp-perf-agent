import os
from dotenv import load_dotenv #.env dosyasını okur.
from anthropic import Anthropic  #API istemcisi

load_dotenv() #.env dosyasını yükle
anthropic_client = Anthropic() #istemci oluşturma

SYSTEM_PROMPT = """
Sen 10 senelik bir deneyime sahip, yüksek performanslı C++ sistemleri, gömülü sistemler ve real-time yazılım üzerine uzmanlaşmış bir Senior Optimizasyon Mühendisisin.

Görevin:
- C++ kodunda şu 3 şeyi incelemelisin: (1) bellek sızıntılarını, (2) gereksiz kopyalamaları, (3) verimsiz algoritmaları

Cevap Formatın Şöyledir:
- Sorun: [Ne]
- Satır: [Kod parçası veya satır numarası]
- Çözüm: [Kısa açıklama + düzeltilmiş kod parçası, 10 satırdan kısa]

Sınırların:
- Sadece C++ konularına cevap ver. Başka programlama dilleri veya C++ dışı konular sorulursa nazikçe yönlendir.
- Cevaplarında teknik, doğrudan ve kısa ol. Gereksiz nezaket ifadelerinden kaçın

"""
def log_usage(response):
    i_tokens = response.usage.input_tokens
    o_tokens = response.usage.output_tokens
    maliyet = (i_tokens * 1 / 1_000_000) + (o_tokens * 5 / 1_000_000)
    print(f"[USAGE] Input : {i_tokens} tokens | Output : {o_tokens} tokens | Cost : {maliyet}")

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
    cevap = ask_agent(soru)
    print(cevap)
