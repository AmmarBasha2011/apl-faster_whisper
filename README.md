Last updated: 2026-12-12

# مكتبة faster_whisper للغة APL

مكتبة faster_whisper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `faster_whisper`.

## التثبيت

```
عمار مكتبة تحميل faster_whisper
```

أو من داخل مشروعك:

```apl
استورد faster_whisper
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `faster_whisper`، فلازم تكون متسطبة:

```
pip install faster-whisper
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 57، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستير_وهيسبير_اوديو_حشو_ور_تريم` | `faster_whisper.audio.pad_or_trim` | دالة |
| `فاستير_وهيسبير_اوديو_ديكود_اوديو` | `faster_whisper.audio.decode_audio` | دالة |
| `فاستير_وهيسبير_ترانسكريب_باتشيد_ينفيرينك_بيبيلين` | `faster_whisper.transcribe.BatchedInferencePipeline` | دالة |
| `فاستير_وهيسبير_ترانسكريب_باتشيد_ينفيرينك_بيبيلين_ترانسكريب` | `faster_whisper.transcribe.BatchedInferencePipeline.transcribe` | دالة |
| `فاستير_وهيسبير_ترانسكريب_باتشيد_ينفيرينك_بيبيلين_جينيرات_سيجمينت_باتشيد` | `faster_whisper.transcribe.BatchedInferencePipeline.generate_segment_batched` | دالة |
| `فاستير_وهيسبير_ترانسكريب_باتشيد_ينفيرينك_بيبيلين_فوروارد` | `faster_whisper.transcribe.BatchedInferencePipeline.forward` | دالة |
| `فاستير_وهيسبير_ترانسكريب_ترانسكريبتيون_خيارات` | `faster_whisper.transcribe.TranscriptionOptions` | دالة |
| `فاستير_وهيسبير_ترانسكريب_ترانسكريبتيون_معلومات` | `faster_whisper.transcribe.TranscriptionInfo` | دالة |
| `فاستير_وهيسبير_ترانسكريب_جلب_سوبريسيد_توكينس` | `faster_whisper.transcribe.get_suppressed_tokens` | دالة |
| `فاستير_وهيسبير_ترانسكريب_جلب_كترانسلات_2_ستوراج` | `faster_whisper.transcribe.get_ctranslate2_storage` | دالة |
| `فاستير_وهيسبير_ترانسكريب_جلب_كومبريسيون_راتيو` | `faster_whisper.transcribe.get_compression_ratio` | دالة |
| `فاستير_وهيسبير_ترانسكريب_ريستور_سبيتش_تيميستامبس` | `faster_whisper.transcribe.restore_speech_timestamps` | دالة |
| `فاستير_وهيسبير_ترانسكريب_سيجمينت` | `faster_whisper.transcribe.Segment` | دالة |
| `فاستير_وهيسبير_ترانسكريب_كلمة` | `faster_whisper.transcribe.Word` | دالة |
| `فاستير_وهيسبير_ترانسكريب_ميرج_بونكتواتيونس` | `faster_whisper.transcribe.merge_punctuations` | دالة |
| `فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل` | `faster_whisper.transcribe.WhisperModel` | دالة |
| `فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_أضف_كلمة_تيميستامبس` | `faster_whisper.transcribe.WhisperModel.add_word_timestamps` | دالة |
| `فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_ترانسكريب` | `faster_whisper.transcribe.WhisperModel.transcribe` | دالة |
| `فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_جد_اليجنمينت` | `faster_whisper.transcribe.WhisperModel.find_alignment` | دالة |
| `فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_جلب_برومبت` | `faster_whisper.transcribe.WhisperModel.get_prompt` | دالة |
| `فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_جينيرات_سيجمينتس` | `faster_whisper.transcribe.WhisperModel.generate_segments` | دالة |
| `فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_جينيرات_ويث_فالباك` | `faster_whisper.transcribe.WhisperModel.generate_with_fallback` | دالة |
| `فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_ديتيكت_لانجواج` | `faster_whisper.transcribe.WhisperModel.detect_language` | دالة |
| `فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_ينكود` | `faster_whisper.transcribe.WhisperModel.encode` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير` | `faster_whisper.tokenizer.Tokenizer` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_ترانسكريب` | `faster_whisper.tokenizer.Tokenizer.transcribe` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_ترانسلات` | `faster_whisper.tokenizer.Tokenizer.translate` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_ديكود` | `faster_whisper.tokenizer.Tokenizer.decode` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_ديكود_ويث_تيميستامبس` | `faster_whisper.tokenizer.Tokenizer.decode_with_timestamps` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_سوت` | `faster_whisper.tokenizer.Tokenizer.sot` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_سوت_بريف` | `faster_whisper.tokenizer.Tokenizer.sot_prev` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_سوت_لم` | `faster_whisper.tokenizer.Tokenizer.sot_lm` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_قسّم_إلى_كلمة_توكينس` | `faster_whisper.tokenizer.Tokenizer.split_to_word_tokens` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_قسّم_توكينس_عند_سباسيس` | `faster_whisper.tokenizer.Tokenizer.split_tokens_on_spaces` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_قسّم_توكينس_عند_ونيكود` | `faster_whisper.tokenizer.Tokenizer.split_tokens_on_unicode` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_نو_تيميستامبس` | `faster_whisper.tokenizer.Tokenizer.no_timestamps` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_نو_سبيتش` | `faster_whisper.tokenizer.Tokenizer.no_speech` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_نون_سبيتش_توكينس` | `faster_whisper.tokenizer.Tokenizer.non_speech_tokens` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_ينكود` | `faster_whisper.tokenizer.Tokenizer.encode` | دالة |
| `فاستير_وهيسبير_توكينيزير_توكينيزير_يوت` | `faster_whisper.tokenizer.Tokenizer.eot` | دالة |
| `فاستير_وهيسبير_فاد_جلب_سبيتش_تيميستامبس` | `faster_whisper.vad.get_speech_timestamps` | دالة |
| `فاستير_وهيسبير_فاد_سبيتش_تيميستامبس_طبّق` | `faster_whisper.vad.SpeechTimestampsMap` | دالة |
| `فاستير_وهيسبير_فاد_سبيتش_تيميستامبس_طبّق_جلب_مقطع_فهرس` | `faster_whisper.vad.SpeechTimestampsMap.get_chunk_index` | دالة |
| `فاستير_وهيسبير_فاد_سبيتش_تيميستامبس_طبّق_جلب_وريجينال_وقت` | `faster_whisper.vad.SpeechTimestampsMap.get_original_time` | دالة |
| `فاستير_وهيسبير_فاد_سيليرو_VAD_موديل` | `faster_whisper.vad.SileroVADModel` | دالة |
| `فاستير_وهيسبير_فاد_فاد_خيارات` | `faster_whisper.vad.VadOptions` | دالة |
| `فاستير_وهيسبير_فاد_كوليكت_تشونكس` | `faster_whisper.vad.collect_chunks` | دالة |
| `فاستير_وهيسبير_فيتور_يكستراكتور_فيتور_يكستراكتور` | `faster_whisper.feature_extractor.FeatureExtractor` | دالة |
| `فاستير_وهيسبير_فيتور_يكستراكتور_فيتور_يكستراكتور_جلب_ميل_فيلتيرس` | `faster_whisper.feature_extractor.FeatureExtractor.get_mel_filters` | دالة |
| `فاستير_وهيسبير_فيتور_يكستراكتور_فيتور_يكستراكتور_ستفت` | `faster_whisper.feature_extractor.FeatureExtractor.stft` | دالة |
| `فاستير_وهيسبير_وتيلس_افيلابل_موديلس` | `faster_whisper.utils.available_models` | دالة |
| `فاستير_وهيسبير_وتيلس_جلب_اسيتس_مسار` | `faster_whisper.utils.get_assets_path` | دالة |
| `فاستير_وهيسبير_وتيلس_جلب_لوجير` | `faster_whisper.utils.get_logger` | دالة |
| `فاستير_وهيسبير_وتيلس_جلب_نهاية` | `faster_whisper.utils.get_end` | دالة |
| `فاستير_وهيسبير_وتيلس_دونلود_موديل` | `faster_whisper.utils.download_model` | دالة |
| `فاستير_وهيسبير_وتيلس_ديسابليد_تقدم` | `faster_whisper.utils.disabled_tqdm` | دالة |
| `فاستير_وهيسبير_وتيلس_فورمات_تيميستامب` | `faster_whisper.utils.format_timestamp` | دالة |
