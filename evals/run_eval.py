import sys
import os

# Bir üst dizini Python yoluna ekle (agent.py'yi import edebilmek için)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
from test_cases import TEST_CASES
from agent import ask_agent, clean_json_response

gecen_sayisi=0
toplam_maliyet = 0.0

for test in TEST_CASES:
    # Header
    print("=" * 50)
    print(f"Test {test['id']}: {test['name']}")
    
    # Ajan Çağırılması

    with open(test["code_file"],"r") as g:
        cpp_kodu = g.read()
    soru = f"Aşağıdaki C++ kodunda hangi iyileştiremeleri yapılabilir?\n\n{cpp_kodu}"
    
    print(f"Kod: {cpp_kodu}")

    ham_cevap,maliyet = ask_agent(soru)
    toplam_maliyet += maliyet
    temiz_cevap = clean_json_response(ham_cevap) 
    veri = json.loads(temiz_cevap)
    
    # Sonuçları ekrana yazdırma
    print(f"Bulunan soru sayısı : {len(veri['issues'])}")
    for sorun in veri['issues']:
        print(f"  -{sorun['type']} ({sorun['severity']})")
   
    beklenen_types = set()
    for e in test["expected_issues"]:
        beklenen_types.add(e['type'])
    bulunan_types = set()
    for s in veri["issues"]:
        bulunan_types.add(s['type'])
    print(f"Beklenen type: {beklenen_types}")
    print(f"Bulunan type: {bulunan_types}")
    
    if (beklenen_types.issubset(bulunan_types)):
        print(f"Sonuç: ✅ PASS")
        gecen_sayisi += 1
    else:
        print(f"Sonuç: ❌ FAIL")
        kalan_sayisi += 1

print("=" * 50)
print(f"EVAL SONUÇLARI")
print("=" * 50)
print(f"Toplam Test: {len(TEST_CASES)}")
print(f"Geçen Sayısı: {gecen_sayisi}")
print(f"Kalan Sayısı: {len(TEST_CASES)-gecen_sayisi}")
print(f"Accuracy: %{(100*gecen_sayisi)/len(TEST_CASES)}")
print(f"Toplam Maliyet: ${toplam_maliyet:.5f}")
print(f"Ortalama Maliyet/Test: ${toplam_maliyet/len(TEST_CASES):.5f}")
print("=" * 50)

    
# İlk testimde Type accuracy: 5/5 Her test'te ajan doğru kategori buldu 
# Severity accuracy: 4/5 Test 4'te severity farkı 
# False positive rate: 1/5 Test 5'te ekstra (yanlış olabilecek) bulgu
# Beklenen ve bulunan type çıktılarını da ekledikten sonra diğer testimde model test 5 için de doğru sonucu verdi
# Her testin sonuna testi geçip geçmediğine dair ibare eklendi.
# En sonunda Eval Raporu oluşturuldu.
# Daha sonra dosya okuma işlemi gerçekleştirildi. 
# Eval Raporuna toplam maliyet ve ortalama maliyet/test eklendi.