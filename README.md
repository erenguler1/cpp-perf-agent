# cpp-perf-agent

> An AI-powered C++ performance analysis agent built with the Anthropic Claude API. Acts as a Senior C++ Optimization Engineer to identify memory leaks, unnecessary copies, and inefficient algorithms.

[![Status](https://img.shields.io/badge/status-in--development-yellow)](https://github.com/erenguler1/cpp-perf-agent)
[![Version](https://img.shields.io/badge/version-v0.1--skeleton-blue)](https://github.com/erenguler1/cpp-perf-agent/releases)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

🇬🇧 [English](#english) · 🇹🇷 [Türkçe](#türkçe)

---

## English

### Overview

`cpp-perf-agent` is an AI agent that reviews C++ source code through the lens of a **Senior C++ Optimization Engineer**. It uses Anthropic's Claude API to detect common performance pitfalls and suggest concrete improvements.

The agent is being developed as part of a structured 11-week learning program covering Azure AI-900, Anthropic Claude training, and hands-on portfolio work.

### Features

- 🔍 **Memory leak detection** — Flags missing `delete`, raw pointer misuse, and RAII violations
- 📦 **Unnecessary copy detection** — Identifies pass-by-value where references would suffice, missing `std::move`, and redundant temporaries
- ⚡ **Algorithmic inefficiency analysis** — Spots O(n²) patterns, redundant loops, and suboptimal STL usage
- 🎯 **Senior-engineer perspective** — Carefully crafted system prompt produces review-style feedback, not generic suggestions
- 🛠️ **Anthropic API integration** — Built directly on the Claude API for high-quality reasoning

### Requirements

- Python 3.10+
- An Anthropic API key ([get one here](https://console.anthropic.com/))
- `anthropic` Python SDK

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

Example output:

```
[cpp-perf-agent] Analyzing example.cpp...

⚠️  Line 12: Unnecessary copy detected
    std::string takes the argument by value. Consider passing by const reference:
    void process(const std::string& input)

⚠️  Line 24: Potential memory leak
    Raw pointer allocated with `new` is never deleted on the early-return path.
    Suggestion: Use std::unique_ptr<Foo> instead.

✅ Analysis complete. 2 issues found.
```

### Project Status

| Phase   | Focus                              | Status         |
| ------- | ---------------------------------- | -------------- |
| Week 1  | Project skeleton & API integration | ✅ Completed   |
| Week 2  | Prompt engineering                 | ✅ Completed   |
| Week 3+ | Eval sets, error handling, guardrails, cost logging | 🚧 In progress |

Current release: **`v0.1-skeleton`**

### Roadmap

- [ ] Evaluation set for measuring detection accuracy
- [ ] Robust error handling and retries
- [ ] Security guardrails (input validation, prompt injection defense)
- [ ] Cost logging per analysis run
- [ ] Multi-file project support
- [ ] CLI flags for analysis depth and output format

### License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## Türkçe

### Genel Bakış

`cpp-perf-agent`, C++ kaynak kodunu **Kıdemli C++ Optimizasyon Mühendisi** bakış açısıyla inceleyen bir AI ajanıdır. Anthropic'in Claude API'sini kullanarak yaygın performans sorunlarını tespit eder ve somut iyileştirme önerileri sunar.

Ajan; Azure AI-900, Anthropic Claude eğitimi ve uygulamalı portfolyo çalışmalarını kapsayan 11 haftalık yapılandırılmış bir öğrenme programının parçası olarak geliştirilmektedir.

### Özellikler

- 🔍 **Memory leak tespiti** — Eksik `delete`, raw pointer hataları ve RAII ihlallerini işaretler
- 📦 **Gereksiz kopyalama tespiti** — Referans yerine değer ile geçilen parametreleri, eksik `std::move` kullanımını ve gereksiz geçici nesneleri belirler
- ⚡ **Algoritmik verimsizlik analizi** — O(n²) desenlerini, tekrar eden döngüleri ve verimsiz STL kullanımını yakalar
- 🎯 **Kıdemli mühendis bakış açısı** — Özenle hazırlanmış sistem prompt'u sayesinde genel öneriler değil, kod inceleme tarzında geri bildirim üretir
- 🛠️ **Anthropic API entegrasyonu** — Yüksek kaliteli muhakeme için doğrudan Claude API üzerine inşa edilmiştir

### Gereksinimler

- Python 3.10+
- Anthropic API anahtarı ([buradan alabilirsiniz](https://console.anthropic.com/))
- `anthropic` Python SDK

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

Örnek çıktı:

```
[cpp-perf-agent] example.cpp analiz ediliyor...

⚠️  Satır 12: Gereksiz kopyalama tespit edildi
    std::string parametresi değer ile alınıyor. const referans önerilir:
    void process(const std::string& input)

⚠️  Satır 24: Olası memory leak
    `new` ile ayrılan raw pointer, erken çıkış yolunda silinmiyor.
    Öneri: std::unique_ptr<Foo> kullanın.

✅ Analiz tamamlandı. 2 sorun bulundu.
```

### Proje Durumu

| Aşama   | Odak                                    | Durum            |
| ------- | --------------------------------------- | ---------------- |
| Hafta 1 | Proje iskeleti ve API entegrasyonu      | ✅ Tamamlandı    |
| Hafta 2 | Prompt engineering                      | ✅ Tamamlandı    |
| Hafta 3+ | Eval setleri, hata yönetimi, güvenlik, maliyet logu | 🚧 Devam ediyor |

Güncel sürüm: **`v0.1-skeleton`**

### Yol Haritası

- [ ] Tespit doğruluğunu ölçmek için eval seti
- [ ] Sağlam hata yönetimi ve yeniden deneme
- [ ] Güvenlik guardrail'leri (girdi doğrulama, prompt injection savunması)
- [ ] Analiz başına maliyet loglama
- [ ] Çoklu dosya / proje desteği
- [ ] Analiz derinliği ve çıktı formatı için CLI flag'leri

### Lisans

Bu proje MIT Lisansı altında lisanslanmıştır — detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

<p align="center">
  Built with ☕ and Claude · <a href="https://github.com/erenguler1">@erenguler1</a>
</p>
