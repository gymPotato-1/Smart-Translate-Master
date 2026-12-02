"""Azure mappings matching the five languages in the original prototype."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Language:
    name: str
    speech: str
    translate: str
    voice: str
    male_voice: str = ""

    def get_voice(self, voice_type):
        if voice_type == "male" and self.male_voice:
            return self.male_voice

        return self.voice

# Female and male voices are available for each language
LANGUAGES = {
    language.name: language for language in (
        Language(
            "English", "en-US", "en",
            "en-US-JennyNeural",
            "en-US-GuyNeural"
        ),
        Language(
            "中文", "zh-CN", "zh-Hans",
            "zh-CN-XiaoxiaoNeural",
            "zh-CN-YunxiNeural"
        ),
        Language(
            "Spanish", "es-ES", "es",
            "es-ES-ElviraNeural",
            "es-ES-AlvaroNeural"
        ),
        Language(
            "French", "fr-FR", "fr",
            "fr-FR-DeniseNeural",
            "fr-FR-HenriNeural"
        ),
        Language(
            "Japanese", "ja-JP", "ja",
            "ja-JP-NanamiNeural",
            "ja-JP-KeitaNeural"
        ),
        Language(
            "German", "de-DE", "de",
            "de-DE-KatjaNeural",
            "de-DE-ConradNeural"
        ),
    )
}