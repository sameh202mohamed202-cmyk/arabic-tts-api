# Arabic TTS API

API مجاني لتحويل النص العربي لصوت

## الاستخدام

POST /tts
```json
{
  "text": "مرحبا بالعالم",
  "voice": "ar-EG-ShakirNeural"
}
```

## الأصوات المتاحة
- ar-EG-ShakirNeural (مصري ذكر)
- ar-EG-SalmaNeural (مصري أنثى)
- ar-SA-HamedNeural (سعودي ذكر)
