# Transcript

The main post and its article contain only images. All seven videos are attached to linked posts, and all seven have an audio stream.

Each video was checked with faster-whisper twice: small.en without voice-activity filtering, and medium.en with voice-activity filtering. Both machine outputs are in [raw/transcript-whisper.json](raw/transcript-whisper.json). Automatic transcripts may contain errors.

## post-media/embedded-2134406108261605439-video-01.mp4

12.58 seconds; audio stream present.

Speech (medium.en):

- [0–0.84 s] Are you nervous?
- [0.84–1.66 s] I am so nervous.
- [1.66–3.16 s] Like just talking about it, I'm shaking.
- [3.16–4 s] Really?
- [4–4.82 s] Yeah.

The small.en pass rendered the middle as: "I am so nervous, just talking about it. I'm shaking."

## post-media/embedded-2137250763890192756-video-01.mp4

17.53 seconds; audio stream present.

Uncertain speech. The small.en pass returned "What an R.K.O. by R.U." with low confidence (average log probability -0.79). The medium.en pass with voice-activity filtering returned nothing. The exact wording of any commentary could not be determined.

## post-media/embedded-2137214749595324881-video-01.mp4

48.00 seconds; audio stream present.

No reliable speech found. Low-confidence outputs: small.en returned "Thank you."; medium.en returned nothing. These are treated as transcription artifacts.

## post-media/embedded-2137914947170685301-video-01.mp4

48.95 seconds; audio stream present.

No reliable speech found. Low-confidence outputs: small.en returned "the"; medium.en returned nothing. These are treated as transcription artifacts.

## post-media/nested-2134630859353522610-video-01.mp4

10.70 seconds; audio stream present.

No reliable speech found. Low-confidence outputs: small.en returned "Thanks for watching!"; medium.en returned "You". These are treated as transcription artifacts.

## post-media/nested-2136195033225462181-video-01.mp4

17.68 seconds; audio stream present.

No reliable speech found. Low-confidence outputs: small.en returned "Thanks for watching!"; medium.en returned nothing. These are treated as transcription artifacts.

## post-media/nested-2134486204766990632-video-01.mp4

10.81 seconds; audio stream present.

Speech (medium.en):

- [0–1.5 s] Focus, Conan.
- [1.5–4 s] You didn't think I was gonna look down there?

Only the opening contains intelligible speech. The small.en pass also returned repeated "Oh" sounds later in the clip, treated as non-speech.

On-screen text in all images and videos is in [media-text.md](media-text.md).
