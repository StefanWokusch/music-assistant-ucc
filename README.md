# UCC Party Bridge

UCC Party Bridge is a Music Assistant community plugin for lights that follow the music.
It gives UCC Party Mode a read-only preview of the selected player's beats, downbeats,
energy and mood. The browser uses that timing to drive the light effects.

The plugin runs inside Music Assistant. UCC initiates the connection using the existing
authenticated Music Assistant WebSocket. The plugin opens no additional port and makes
no outbound requests. It sends no audio, file paths or stream URLs. It does not start
playback or control lights.

## Installation

The plugin only appears in the community catalog **after admission**. Publishing a GitHub
release alone does not install it. See the [Music Assistant community catalog](https://github.com/music-assistant/community-catalog)
for admission and update details.

1. Once listed, enable the community catalog as an administrator in Music Assistant's
   Marketplace. Search for **UCC Party Bridge** and add it under **Plugins**.
2. Use **Settings → Profile → Security** in Music Assistant to create a personal
   access token. The UCC account needs read access to players and queues and
   permission for the desired players.
3. In UCC, enable **Party Music Assistant**. Set `url` to the Music Assistant WebSocket
   endpoint (for example `wss://music.example.org/ws`) and `token` to the personal token.
   Store the token only in the UCC server configuration. Apply the server settings.
4. Open **Party → Musiksynchronisation** in UCC, select **Music Assistant** and choose
   the playback device. Enable synchronization. Adjust **Lichtversatz** in the browser.
   Positive values delay the lights. Enable **Zufallswechsel** for intensity-based
   preset selection. Keep the Party page open while the lights run.

The plugin uses analysis already available to Music Assistant. Smart Fades supplies
beat timing and Sonic Analysis can supply mood. The remote worker fork is optional.
Unanalysed sources, including live radio, may have no preview. During crossfades
the preview follows the current item reported by Music Assistant.

## Read-only WebSocket API

After [authentication](https://www.music-assistant.io/api/), use these commands.

| Command | Scope | Arguments | Result |
| --- | --- | --- | --- |
| `ucc_party_bridge/outputs` | `PLAYERS_READ` | none | Available, permitted player IDs and names |
| `ucc_party_bridge/preview` | `QUEUES_READ` | `player_id` from outputs | Current playback state and timing for that player, including grouped playback |

The version 1 preview uses media milliseconds. Request it every five seconds and on
playback changes. Replace the previous window with each new response. A playing window
covers up to ten seconds ahead and includes recent history for timing adjustments.
`positionMs`, `speed` and `processingMs` let the client compensate for transport time.
`untilMs` bounds the preview. `character` and individual bands can be incomplete.
Retry `changed` after a track change. Clear the preview on `paused`, `idle` or `missing`.

## Development

The checks run on an isolated Music Assistant 2.11.2 server with temporary storage,
synthetic analysis and no audio playback. With the MA server package, pytest and
pytest-asyncio available, run `python -m unittest discover -s tests -v`.
The GitHub workflow also runs the official catalog checks on 2.11, beta and nightly.
Pushing a semantic version tag such as `v1.0.0` publishes a GitHub release once all
checks pass. Report issues [here](https://github.com/StefanWokusch/music-assistant-ucc/issues)
without credentials or private server details.

## License

[Apache License 2.0](LICENSE)
