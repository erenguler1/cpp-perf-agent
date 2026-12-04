# cpp-perf-agent

> An AI-powered C++ performance analysis agent built with the Anthropic Claude API. Acts as a Senior C++ Optimization Engineer to identify memory leaks, unnecessary copies, and inefficient algorithms.

[![Status](https://img.shields.io/badge/status-in--development-yellow)](https://github.com/erenguler1/cpp-perf-agent)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

🇬🇧 [English](#english) · 🇹🇷 [Türkçe](#türkçe)

---

## English

### Overview

`cpp-perf-agent` is an AI agent that reviews C++ source code through the lens of a **Senior C++ Optimization Engineer**. It uses Anthropic's Claude API to detect common performance pitfalls and suggest concrete improvements.

The project started as a hands-on way to learn agentic AI with the Claude API: prompt engineering, structured output, evaluation and cost tracking.

### Features

- 🔍 **Memory leak detection** — Flags missing `delete`, raw pointer misuse, and RAII violations
- 📦 **Unnecessary copy detection** — Identifies pass-by-value where references would suffice, missing `std::move`, and redundant temporaries
- ⚡ **Algorithmic inefficiency analysis** — Spots O(n²) patterns, redundant loops, and suboptimal STL usage
- 🎯 **Senior-engineer perspective** — Carefully crafted system prompt produces review-style feedback, not generic suggestions
- 🧾 **Structured JSON output** — Every issue has a type, location, severity, fix and explanation
- 📊 **Evaluation and cost tracking** — An eval runner scores the agent on test cases and reports token usage and cost

### Requirements

- Python 3.10+
- An Anthropic API key ([get one here](https://console.anthropic.com/))

### Installation

```bash
# Clone the repository
git clone https://github.com/erenguler1/cpp-perf-agent.git
cd cpp-perf-agent

# (Recommended) Create a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

Set your Anthropic API key as an environment variable:

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

Or create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your-api-key-here
```

> ⚠️ Never commit your API key to version control. The `.env` file is included in `.gitignore`.

### Usage

Run the agent against a C++ source file:

```bash
python agent.py path/to/your/file.cpp
```

Example output (real run on `examples/05_early_return.cpp`; the agent currently responds in Turkish):

```
[USAGE] Input : 536 tokens | Output : 279 tokens | Cost : 0.001931
========================================
TOPLAM SORUN: 2
========================================

[1] [HIGH] memory_leak
       Konum: if(*p < 0) return;
       Düzeltme: int* p = new int(-5); if(*p < 0) { delete p; return; } delete p;
       Açıklama: Return ifadesinden önce delete çağrılmadığı için bellek sızıntısı oluşur.

[2] [MEDIUM] unnecessary_copy
       Konum: int* p = new int(-5);
       Düzeltme: int p = -5; if(p < 0) return;
       Açıklama: Heap allocation kullanmak gereksizdir.
```

Run the evaluation set:

```bash
python evals/run_eval.py
```

### Project Status

| Phase   | Focus                                              | Status         |
| ------- | -------------------------------------------------- | -------------- |
| Week 1  | Project skeleton & API integration                 | ✅ Completed   |
| Week 2  | Prompt engineering, JSON output                    | ✅ Completed   |
| Week 3  | Eval set (5 cases), PASS/FAIL runner, cost logging | ✅ Completed   |
| Next    | Error handling, guardrails, multi-file support     | 🚧 Planned     |

**Latest eval (Dec 2026, Claude Haiku 4.5):** 5/5 correct issue type · 3/5 severity match · 1 false positive · ~$0.0014 per test

### Roadmap

- [x] Evaluation set for measuring detection accuracy
- [x] Cost logging per analysis run
- [ ] Stricter eval scoring (severity match, false positives)
- [ ] New category for unnecessary heap allocation
- [ ] Robust error handling and retries
- [ ] Security guardrails (input validation, prompt injection defense)
- [ ] Multi-file project support
- [ ] CLI flags for analysis depth and output format

### License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## Türkçe

### Genel Bakış

`cpp-perf-agent`, C++ kaynak kodunu **Kıdemli C++ Optimizasyon Mühendisi** bakış açısıyla inceleyen bir AI ajanıdır. Anthropic'in Claude API'sini kullanarak yaygın performans sorunlarını tespit eder ve somut iyileştirme önerileri sunar.

Proje, Claude API ile agentic AI'ı uygulamalı olarak öğrenmek için başladı: prompt engineering, yapılandırılmış çıktı, eval ve maliyet takibi.

### Özellikler

- 🔍 **Memory leak tespiti** — Eksik `delete`, raw pointer hataları ve RAII ihlallerini işaretler
- 📦 **Gereksiz kopyalama tespiti** — Referans yerine değer ile geçilen parametreleri, eksik `std::move` kullanımını ve gereksiz geçici nesneleri belirler
- ⚡ **Algoritmik verimsizlik analizi** — O(n²) desenlerini, tekrar eden döngüleri ve verimsiz STL kullanımını yakalar
- 🎯 **Kıdemli mühendis bakış açısı** — Özenle hazırlanmış sistem prompt'u sayesinde genel öneriler değil, kod inceleme tarzında geri bildirim üretir
- 🧾 **Yapılandırılmış JSON çıktı** — Her sorun tip, konum, önem derecesi, düzeltme ve açıklama içerir
- 📊 **Eval ve maliyet takibi** — Eval scripti ajanı test vakalarında puanlar, token kullanımını ve maliyeti raporlar

### Gereksinimler

- Python 3.10+
- Anthropic API anahtarı ([buradan alabilirsiniz](https://console.anthropic.com/))

### Kurulum

```bash
# Repoyu klonlayın
git clone https://github.com/erenguler1/cpp-perf-agent.git
cd cpp-perf-agent

# (Önerilen) Sanal ortam oluşturun
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Bağımlılıkları yükleyin
pip install -r requirements.txt
```

### Yapılandırma

Anthropic API anahtarınızı bir ortam değişkeni olarak ayarlayın:

```bash
export ANTHROPIC_API_KEY="api-anahtariniz"
```

Veya proje kök dizininde bir `.env` dosyası oluşturun:

```
ANTHROPIC_API_KEY=api-anahtariniz
```

> ⚠️ API anahtarınızı asla versiyon kontrolüne göndermeyin. `.env` dosyası `.gitignore` içinde tanımlıdır.

### Kullanım

Ajanı bir C++ kaynak dosyası üzerinde çalıştırın:

```bash
python agent.py dosya/yolu/ornegi.cpp
```

Örnek çıktı (`examples/05_early_return.cpp` üzerinde gerçek çalıştırma):

```
[USAGE] Input : 536 tokens | Output : 279 tokens | Cost : 0.001931
========================================
TOPLAM SORUN: 2
========================================

[1] [HIGH] memory_leak
       Konum: if(*p < 0) return;
       Düzeltme: int* p = new int(-5); if(*p < 0) { delete p; return; } delete p;
       Açıklama: Return ifadesinden önce delete çağrılmadığı için bellek sızıntısı oluşur.

[2] [MEDIUM] unnecessary_copy
       Konum: int* p = new int(-5);
       Düzeltme: int p = -5; if(p < 0) return;
       Açıklama: Heap allocation kullanmak gereksizdir.
```

Eval setini çalıştırın:

```bash
python evals/run_eval.py
```

### Proje Durumu

| Aşama   | Odak                                                  | Durum            |
| ------- | ----------------------------------------------------- | ---------------- |
| Hafta 1 | Proje iskeleti ve API entegrasyonu                    | ✅ Tamamlandı    |
| Hafta 2 | Prompt engineering, JSON çıktı                        | ✅ Tamamlandı    |
| Hafta 3 | Eval seti (5 vaka), PASS/FAIL scripti, maliyet logu   | ✅ Tamamlandı    |
| Sıradaki | Hata yönetimi, güvenlik, çoklu dosya desteği         | 🚧 Planlandı     |

**Son eval (Aralık 2026, Claude Haiku 4.5):** 5/5 doğru sorun tipi · 3/5 önem derecesi eşleşmesi · 1 yanlış pozitif · test başına ~$0.0014

### Yol Haritası

- [x] Tespit doğruluğunu ölçmek için eval seti
- [x] Analiz başına maliyet loglama
- [ ] Daha sıkı eval puanlaması (önem derecesi, yanlış pozitifler)
- [ ] Gereksiz heap allocation için yeni kategori
- [ ] Sağlam hata yönetimi ve yeniden deneme
- [ ] Güvenlik guardrail'leri (girdi doğrulama, prompt injection savunması)
- [ ] Çoklu dosya / proje desteği
- [ ] Analiz derinliği ve çıktı formatı için CLI flag'leri

### Lisans

Bu proje MIT Lisansı altında lisanslanmıştır — detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

<p align="center">
  Built with ☕ and Claude · <a href="https://github.com/erenguler1">@erenguler1</a>
</p>
