class FasterWhisper:
    def __init__(self, model_path):
        from faster_whisper import WhisperModel
        self.model = WhisperModel(model_path)

    def transcribe_audio(self, audio_file):
        transcription = self.model.transcribe(audio_file)
        return transcription

    def get_transcription_results(self, transcription):
        return transcription['text'] if 'text' in transcription else None