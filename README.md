# audio-analysis-service

Audio analysis microservice extracting musical key and BPM from audio files
using [Essentia](https://essentia.upf.edu/).

## License

This service is licensed under the GNU Affero General Public License v3.0
(see LICENSE) because it links against Essentia, which is AGPL-3.0. It is
deliberately a standalone service communicating only over HTTP so that
consuming applications remain independent works.

## API

### `GET /health`

Returns `{"status": "ok"}`.

### `POST /analyze`

Request: raw audio bytes as the request body
(`Content-Type: application/octet-stream`). The optional `X-Audio-Extension`
header (e.g. `.wav`, `.mp3`) provides a decode hint.

Response `200`:

```json
{
  "key": "A",
  "scale": "minor",
  "keyConfidence": 0.82,
  "bpm": 128.0,
  "bpmConfidence": 0.74
}
```

- `key`/`scale`/`keyConfidence` come from Essentia `KeyExtractor`
- `bpm` comes from Essentia `RhythmExtractor2013` (multifeature). Its raw
  confidence range is 0-5.32; `bpmConfidence` is normalized to 0-1
- future classifiers (genre, mood, vocals) will be added as sibling fields,
  so unknown fields must be ignored by clients

Response `422`: the body could not be decoded as audio.

## Running

```
docker build -t audio-analysis .
docker run -p 8081:8081 audio-analysis
```

This service has no authentication and is intended to run on an internal
network only. Do not expose it publicly.
