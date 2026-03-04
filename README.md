---

# Gemini Talker Chat 🎙️🤖

**Gemini Talker Chat**, Google'ın güçlü Gemini dil modelini (Ollama üzerinden) kullanarak yazdıklarınıza sesli cevap veren, minimalist bir Python tabanlı sohbet asistanıdır. Microsoft Edge TTS motoru sayesinde kulağa doğal gelen bir Türkçe ses deneyimi sunar.

## ✨ Özellikler

* **Akıllı Sohbet:** Ollama altyapısı ile Gemini-3-Flash modelini kullanır.
* **Doğal Seslendirme:** `edge-tts` kütüphanesi ile yüksek kaliteli, akıcı ses sentezleme.
* **Basit Arayüz:** Terminal üzerinden doğrudan etkileşim.
* **Otomatik Temizlik:** Oluşturulan geçici ses dosyaları her yanıttan sonra otomatik olarak silinir.

## 🛠️ Kurulum

Projeyi çalıştırmadan önce sisteminizde **Python** ve **Ollama** yüklü olmalıdır.

1. **Repoyu klonlayın:**
```bash
git clone https://github.com/kullaniciadi/Gemini-Talker-Chat.git
cd Gemini-Talker-Chat

```


2. **Gerekli kütüphaneleri yükleyin:**
```bash
pip install ollama edge-tts playsound3

```


3. **Ollama üzerinden Gemini modelini çekin:**
*(Not: Gemini modelinin Ollama'da kurulu olduğundan emin olun)*
```bash
ollama pull gemini-3-flash-preview

```



## 🚀 Kullanım

Uygulamayı başlatmak için terminale şu komutu yazın\:

```bash
python main.py

```

Sohbet başladığında mesajınızı yazın; Gemini size hem metin olarak cevap verecek hem de bu cevabı **Ahmet** sesiyle seslendirecektir.

## 📦 Bağımlılıklar

* `ollama`: AI model etkileşimi için.
* `edge-tts`: Microsoft Edge'in çevrimiçi TTS servisi için.
* `playsound3`: Ses dosyalarını oynatmak için.
* `asyncio`: Eşzamansız işlem yönetimi için.

---

### ⚠️ Önemli Not

Eğer `playsound` ile ilgili bir hata alırsanız, sisteminizdeki ses kodeklerinin güncel olduğundan emin olun. Kod içerisinde varsayılan olarak `tr-TR-AhmetNeural` sesi kullanılmıştır; dilerseniz kod içerisinden farklı ses seçeneklerini deneyebilirsiniz.

---
