# Alfred Workflows

Shared Alfred workflows for Evan's Mac.

## Apple Music

`workflows/apple-music/` is one Alfred workflow with these keywords:

- `mrepeat` — cycle Music.app repeat through off, all, one, off.
- `mshuffle` — toggle Music.app shuffle.
- `mlesssuggest` or `mless-suggest` — suggest less for the current track.
- `mmoresuggest` or `mmore-suggest` — suggest more for the current track.

The suggestion commands set Music.app's `favorited` and `disliked` track flags and verify the result. They do not skip to the next track.

### Requirements

- macOS with Alfred 5
- Music.app running
- Automation permission for Alfred
- The current track must be in your Music library. Music.app can ignore recommendation writes for streaming-only tracks; the workflow reports that case instead of claiming success.

### Install

Zip the `workflows/apple-music/` directory and import the zip in Alfred, or copy the directory into Alfred's user workflows directory. The workflow's bundle ID is `com.evan.alfred.applemusic`.

Each command also has an external trigger with the same name for automation and testing.

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The test checks that the repo contains exactly one workflow, that every keyword and external trigger is connected to an existing script, and that the expected Music.app properties are present.
