import essentia.standard as es

# documented ceiling of RhythmExtractor2013 multifeature confidence
RHYTHM_CONFIDENCE_MAX = 5.32


class AudioDecodeError(Exception):
    pass


def analyze(path: str) -> dict:
    try:
        audio = es.MonoLoader(filename=path, sampleRate=44100)()
    except RuntimeError as error:
        raise AudioDecodeError(str(error)) from error

    if len(audio) == 0:
        raise AudioDecodeError("decoded audio is empty")

    key, scale, strength = es.KeyExtractor()(audio)
    bpm, _, confidence, _, _ = es.RhythmExtractor2013(method="multifeature")(audio)

    return {
        "key": key,
        "scale": scale,
        "keyConfidence": float(strength),
        "bpm": float(bpm),
        "bpmConfidence": min(float(confidence) / RHYTHM_CONFIDENCE_MAX, 1.0),
    }
