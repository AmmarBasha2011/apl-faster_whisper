"""مولّد تلقائياً — مكتبة faster_whisper لـ APL.

مكتبة faster_whisper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية faster_whisper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTER_WHISPER_FUNCS = {
    "فاستير_وهيسبير_اوديو_حشو_ور_تريم": "faster_whisper.audio.pad_or_trim",
    "فاستير_وهيسبير_اوديو_ديكود_اوديو": "faster_whisper.audio.decode_audio",
    "فاستير_وهيسبير_ترانسكريب_باتشيد_ينفيرينك_بيبيلين": "faster_whisper.transcribe.BatchedInferencePipeline",
    "فاستير_وهيسبير_ترانسكريب_باتشيد_ينفيرينك_بيبيلين_ترانسكريب": "faster_whisper.transcribe.BatchedInferencePipeline.transcribe",
    "فاستير_وهيسبير_ترانسكريب_باتشيد_ينفيرينك_بيبيلين_جينيرات_سيجمينت_باتشيد": "faster_whisper.transcribe.BatchedInferencePipeline.generate_segment_batched",
    "فاستير_وهيسبير_ترانسكريب_باتشيد_ينفيرينك_بيبيلين_فوروارد": "faster_whisper.transcribe.BatchedInferencePipeline.forward",
    "فاستير_وهيسبير_ترانسكريب_ترانسكريبتيون_خيارات": "faster_whisper.transcribe.TranscriptionOptions",
    "فاستير_وهيسبير_ترانسكريب_ترانسكريبتيون_معلومات": "faster_whisper.transcribe.TranscriptionInfo",
    "فاستير_وهيسبير_ترانسكريب_جلب_سوبريسيد_توكينس": "faster_whisper.transcribe.get_suppressed_tokens",
    "فاستير_وهيسبير_ترانسكريب_جلب_كترانسلات_2_ستوراج": "faster_whisper.transcribe.get_ctranslate2_storage",
    "فاستير_وهيسبير_ترانسكريب_جلب_كومبريسيون_راتيو": "faster_whisper.transcribe.get_compression_ratio",
    "فاستير_وهيسبير_ترانسكريب_ريستور_سبيتش_تيميستامبس": "faster_whisper.transcribe.restore_speech_timestamps",
    "فاستير_وهيسبير_ترانسكريب_سيجمينت": "faster_whisper.transcribe.Segment",
    "فاستير_وهيسبير_ترانسكريب_كلمة": "faster_whisper.transcribe.Word",
    "فاستير_وهيسبير_ترانسكريب_ميرج_بونكتواتيونس": "faster_whisper.transcribe.merge_punctuations",
    "فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل": "faster_whisper.transcribe.WhisperModel",
    "فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_أضف_كلمة_تيميستامبس": "faster_whisper.transcribe.WhisperModel.add_word_timestamps",
    "فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_ترانسكريب": "faster_whisper.transcribe.WhisperModel.transcribe",
    "فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_جد_اليجنمينت": "faster_whisper.transcribe.WhisperModel.find_alignment",
    "فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_جلب_برومبت": "faster_whisper.transcribe.WhisperModel.get_prompt",
    "فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_جينيرات_سيجمينتس": "faster_whisper.transcribe.WhisperModel.generate_segments",
    "فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_جينيرات_ويث_فالباك": "faster_whisper.transcribe.WhisperModel.generate_with_fallback",
    "فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_ديتيكت_لانجواج": "faster_whisper.transcribe.WhisperModel.detect_language",
    "فاستير_وهيسبير_ترانسكريب_وهيسبير_موديل_ينكود": "faster_whisper.transcribe.WhisperModel.encode",
    "فاستير_وهيسبير_توكينيزير_توكينيزير": "faster_whisper.tokenizer.Tokenizer",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_ترانسكريب": "faster_whisper.tokenizer.Tokenizer.transcribe",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_ترانسلات": "faster_whisper.tokenizer.Tokenizer.translate",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_ديكود": "faster_whisper.tokenizer.Tokenizer.decode",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_ديكود_ويث_تيميستامبس": "faster_whisper.tokenizer.Tokenizer.decode_with_timestamps",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_سوت": "faster_whisper.tokenizer.Tokenizer.sot",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_سوت_بريف": "faster_whisper.tokenizer.Tokenizer.sot_prev",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_سوت_لم": "faster_whisper.tokenizer.Tokenizer.sot_lm",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_قسّم_إلى_كلمة_توكينس": "faster_whisper.tokenizer.Tokenizer.split_to_word_tokens",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_قسّم_توكينس_عند_سباسيس": "faster_whisper.tokenizer.Tokenizer.split_tokens_on_spaces",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_قسّم_توكينس_عند_ونيكود": "faster_whisper.tokenizer.Tokenizer.split_tokens_on_unicode",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_نو_تيميستامبس": "faster_whisper.tokenizer.Tokenizer.no_timestamps",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_نو_سبيتش": "faster_whisper.tokenizer.Tokenizer.no_speech",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_نون_سبيتش_توكينس": "faster_whisper.tokenizer.Tokenizer.non_speech_tokens",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_ينكود": "faster_whisper.tokenizer.Tokenizer.encode",
    "فاستير_وهيسبير_توكينيزير_توكينيزير_يوت": "faster_whisper.tokenizer.Tokenizer.eot",
    "فاستير_وهيسبير_فاد_جلب_سبيتش_تيميستامبس": "faster_whisper.vad.get_speech_timestamps",
    "فاستير_وهيسبير_فاد_سبيتش_تيميستامبس_طبّق": "faster_whisper.vad.SpeechTimestampsMap",
    "فاستير_وهيسبير_فاد_سبيتش_تيميستامبس_طبّق_جلب_مقطع_فهرس": "faster_whisper.vad.SpeechTimestampsMap.get_chunk_index",
    "فاستير_وهيسبير_فاد_سبيتش_تيميستامبس_طبّق_جلب_وريجينال_وقت": "faster_whisper.vad.SpeechTimestampsMap.get_original_time",
    "فاستير_وهيسبير_فاد_سيليرو_VAD_موديل": "faster_whisper.vad.SileroVADModel",
    "فاستير_وهيسبير_فاد_فاد_خيارات": "faster_whisper.vad.VadOptions",
    "فاستير_وهيسبير_فاد_كوليكت_تشونكس": "faster_whisper.vad.collect_chunks",
    "فاستير_وهيسبير_فيتور_يكستراكتور_فيتور_يكستراكتور": "faster_whisper.feature_extractor.FeatureExtractor",
    "فاستير_وهيسبير_فيتور_يكستراكتور_فيتور_يكستراكتور_جلب_ميل_فيلتيرس": "faster_whisper.feature_extractor.FeatureExtractor.get_mel_filters",
    "فاستير_وهيسبير_فيتور_يكستراكتور_فيتور_يكستراكتور_ستفت": "faster_whisper.feature_extractor.FeatureExtractor.stft",
    "فاستير_وهيسبير_وتيلس_افيلابل_موديلس": "faster_whisper.utils.available_models",
    "فاستير_وهيسبير_وتيلس_جلب_اسيتس_مسار": "faster_whisper.utils.get_assets_path",
    "فاستير_وهيسبير_وتيلس_جلب_لوجير": "faster_whisper.utils.get_logger",
    "فاستير_وهيسبير_وتيلس_جلب_نهاية": "faster_whisper.utils.get_end",
    "فاستير_وهيسبير_وتيلس_دونلود_موديل": "faster_whisper.utils.download_model",
    "فاستير_وهيسبير_وتيلس_ديسابليد_تقدم": "faster_whisper.utils.disabled_tqdm",
    "فاستير_وهيسبير_وتيلس_فورمات_تيميستامب": "faster_whisper.utils.format_timestamp",
}

FASTER_WHISPER_CONSTS = {
}

IMPORT_MODULES = ['faster_whisper', 'faster_whisper.audio', 'faster_whisper.feature_extractor', 'faster_whisper.tokenizer', 'faster_whisper.transcribe', 'faster_whisper.utils', 'faster_whisper.vad']
IMPORT_CHECK = r"(?<![\w.])(?:faster_whisper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTER_WHISPER_HELP = [
    "# faster_whisper - مكتبة faster_whisper للغة APL",
]

_FASTER_WHISPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _faster_whisper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTER_WHISPER_CONSTS:
        return FASTER_WHISPER_CONSTS[word]
    if word in FASTER_WHISPER_FUNCS:
        return FASTER_WHISPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTER_WHISPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTER_WHISPER_TOKEN.sub(_faster_whisper_replace, text)
