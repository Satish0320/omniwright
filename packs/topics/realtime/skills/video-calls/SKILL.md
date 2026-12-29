---
name: video-calls
description: How to add video or voice calls and live streaming: service or own WebRTC, TURN, permissions, bad networks, recording and consent. Use for calls, webinars, telemedicine or live video.
---

# Video calls and live streams

| Need | Usual way |
|---|---|
| 1 to 1 or small groups, talking | WebRTC |
| Many watch, a few speak | WebRTC for speakers, HLS for viewers, delay 5 to 20 seconds |
| Recorded video | `omni-images-video` |

**Suggest a service** (LiveKit, Daily, Twilio, Agora, 100ms) unless the user has people for running media servers. Compare price for each minute and person, countries, recording, and law for health or children. LiveKit, mediasoup and Jitsi can be run on own servers.

## If you use WebRTC directly

- You need signalling (a WebSocket), STUN, and a **TURN** server. Without TURN about one in ten calls does not connect, mostly in companies and mobile networks. TURN costs data, and its passwords must be short-lived, made by the server.
- Direct connection only for two people. From three or four use a media server (SFU).
- Access tokens for a room are made on the server after checking the right, short-lived, for one room and role.

## Before the call

Preview with own picture, choice of camera and microphone, level meter, test sound. Permission is asked by a click, with an explanation. Handle: refused, no camera, camera used by another program, and how to allow it again.

## During

- Speech before picture: lower the picture first in a bad network. Say it when the network is weak.
- Reconnect after changing from Wi-Fi to mobile.
- Mute and camera are clear and true. Leaving switches the camera light off: stop all tracks.
- iPhones: `playsinline`, a call comes in, screen locks.
- Captions if possible, keyboard control, no important thing only as sound.

## Recording

Everyone is told before, sees it during, and agrees where the law asks for it. Where is it stored, who sees it, when is it deleted? The user decides and confirms the law.

## Check

Two real devices in two networks, one mobile. Block UDP to test TURN. Weak network in the browser tools. A 30 minute call: heat, battery, memory.
