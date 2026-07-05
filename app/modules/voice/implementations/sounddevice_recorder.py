from pathlib import Path

import sounddevice as sd
from scipy.io.wavfile import write

from app.core.config import settings
from app.modules.voice.interfaces.recorder import RecorderInterface

class SoundDeviceRecorder(RecorderInterface):
    def record_audio(self, output_path: Path) -> None:
        audio = sd.rec(
            int(settings.RECORD_DURATION * settings.SAMPLE_RATE),
            samplerate=settings.SAMPLE_RATE,
            channels=1,
            dtype='int16'
        )

        sd.wait()

        write(
            str(output_path),
            settings.SAMPLE_RATE,
            audio
        )