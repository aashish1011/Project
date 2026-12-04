# Brag Plan: Build & Win — Private Football Rooms

## What is this app?
Build & Win is a multiplayer football transfer auction, squad builder, and knockout tournament simulator where 2 or 4 friends get EUR 300.0M each to bid on 99 elite EA Sports FC players under a 10-second clock, lock in an 11+5 squad, and simulate the semi-finals and grand final.

## The angle
Every football group chat argues about who would build the best club on an equal budget. Build & Win turns that argument into a high-stakes private transfer room: EUR 300.0M fixed budget, Fisher-Yates randomized lot order so 91-OVR superstars and 85-OVR gems drop unannounced, a 10-second bid countdown that resets on every bid, and a position-adjusted knockout engine that settles the room once and for all.

## Hook (first 2-3 seconds)
`"€300M. 99 ELITE PLAYERS. 10 SECONDS ON THE CLOCK."` slams in over the dark champagne-gold war-room canvas alongside the live `10 9 8 7 6 5 4 3 2 1` countdown bar and `ROOM: FC-4092` badge, immediately followed by the hero headline `"Build your team. Win the room."`

## Key moments (the middle)
- **Private Match Lobby (`FC-4092`):** Creating a 4-player `Player Auction PVP` room with `EUR 300.0M (Fixed Rule)` starting budget per owner and clicking `Start Auction Now`.
- **Live Auction Arena (`LOT #1 / 100`):** The gold EA Sports FC card for `Kylian Mbappe` (`91 OVR · ST · FRA · Real Madrid · PAC 96 / SHO 91 / DRI 92`) on the block while four owner consoles fire live bids (`EUR 20.0M` → `EUR 45.0M` → `EUR 65.0M`), resetting the `10-Second Auction Countdown` until `SOLD` hits in emerald green.
- **Build Your 11 & Knockout Predictor (`4-3-3 Attack` → `Grand Final`):** Starters snapping into the `#0f3d23` tactical pitch (`XI: 11/11 | Extras: 5/5`, `Avg XI Rating: 89.4`) and the `Semi-Finals & Final Prediction` bracket simulating the winner.

## Outro / punchline
`"Three clear steps. One champion."` resolves into the `BUILD & WIN — PRIVATE FOOTBALL ROOMS` brand mark with the three signature pillars (`99 elite players · €300M starting budget · 10s bid timer`) and CTA `"Create a room. Invite your friends."`

## User flow worth showing
1. **Entry (Private Match Lobby):** Select `Player Auction PVP`, `4 players (Two semi-finals + final)`, copy room ID `FC-4092` with `EUR 300.0M (Fixed Rule)`, and press `Start Auction Now`.
2. **Key Action (Live Auction Arena):** `LOT #1 / 100 (RANDOM ORDER)` presents `Kylian Mbappe (91 OVR ST, Base: EUR 20.0M)` with the `Transfer Desk Scouting Report`; owners click `+5M` / `+10M` bid buttons as the `10-Second Auction Countdown` ticks down (`3 → 2 → 1`) and stamps `SOLD: Kylian Mbappe (91) joined Owner 1 FC for EUR 65.0M`.
3. **Result (Squad Pitch & Knockout Bracket):** `4-3-3 Attack` pitch fills to `XI: 11/11 | Extras: 5/5` (`Mbappe 91`, `Haaland 91`, `Bellingham 90`, `Rodri 91`, `Vini Jr. 89`, `Van Dijk 89`, `Alisson 89`) and `Simulate Full Knockout Tournament` advances through the Semi-Finals to crown the Grand Final champion.

## Tone
- Preset: `cinematic`
- Creative direction: High-stakes transfer deadline war room meets matchday broadcast trailer
- Interpretation: Crisp, high-contrast dark slate and champagne-gold UI panels driven by tabular-numeral JetBrains Mono telemetry, fast-in arrivals with rock-solid readable holds, and tactile bidding/card motion.

## Format: landscape — 1920x1080
## Duration: 20s

## Visual identity (from the project)
- Background: `#11100e` (`--ink`), `#1b1a17` (`--surface`), `#24221d` (`--surface-2`), `#0b0d10` (dark console wells)
- Accent: `#d0b986` (`--blue` / champagne gold), `#b2935e` (`.primary-action`), `#c59b27` (`.fc-card` gold), `#f59e0b` (live bid amber), `#10b981` (sold / budget emerald), `#0f3d23` (`.pitch-grid` turf)
- Text: `#f0eadf` (primary warm ivory), `#d6d0c5` (hero copy), `#b8b09f` (`--muted`)
- Display font: `Inter` (700/800/900, uppercase tracking & tight display headlines)
- Body font: `Inter` (400/600) + `JetBrains Mono` (`font-mono-num`, 700/800 tabular numerals for ratings, budgets, room codes, and countdowns)
- Strongest visual element: The gold `.fc-card` (`91 OVR ST Kylian Mbappe` with 6 face stats `PAC 96, SHO 91, PAS 80, DRI 92, DEF 29, PHY 76`) next to the `10-Second Auction Countdown` sequence bar (`10 9 8 7 6 5 4 3 2 1`) and 4-owner live bid consoles.

## Share copy (draft)
Built Build & Win — Private Football Rooms. Spin up a private room code, give every friend €300M, battle through a 10-second live transfer auction for 99 elite EA FC players, set your 4-3-3 Playing XI, and simulate the knockout bracket to crown the room champion.

## Audio direction
- Role: Cinematic rhythmic support with crisp UI interaction accents
- Music: `happy-beats-business-moves-vol-1-by-ende-dot-app.mp3` (upbeat 120.19 BPM pulse that drives the 10-second auction clock and card reveals)
- Music treatment: Start at `0.0s` at `data-volume="0.34"` with `data-fade-in="0.4"` and `data-fade-out="1.2"` so the final brand payoff rings cleanly.
- Music cue guidance: Bundled preset read (`happy-beats-business-moves-vol-1-by-ende-dot-app.music-cues.md`, 120.19 BPM). Strong cues in window: `16.02s`, `17.02s`, `18.52s`, `20.02s`; steady 0.50s beat grid from `3.02s` (`3.02, 3.52, 4.02, 4.53, 5.03, ...`). Lock the Scene 2 Lobby-to-Auction launch at `~3.02s`, the Scene 3 SOLD hammer payoff at `~11.02s`, and the Scene 5 final brand reveal at `~17.02s`.
- Audio-reactive treatment: Subtle; use extracted per-frame music bass/treble energy (`extract-audio-data.py`) to gently modulate the champagne-gold hero glow and `.fc-card` box-shadow presence (3–5% scale/glow breathing at build time, no waveform bars).
- SFX posture: Moderate, motion-matched, low high-frequency risk (`sfx-analysis.md` safest picks).
- Audio-coupled moments:
  - Scene 1 stat pills (`99 elite players`, `€300M starting budget`, `10s bid timer`) and Scene 2 `Start Auction Now` button click (`interface/click_003.ogg`)
  - Scene 3 live bid increments (`interface/click_002.ogg`, `interface/click_005.ogg`) and `SOLD: EUR 65.0M` confirmation (`impact/impactBell_heavy_000.ogg`)
  - Scene 4 tactical pitch card placements (`casino/card-slide-1.ogg`) and knockout champion reveal (`impact/impactSoft_medium_001.ogg`)
  - Scene 5 final `BUILD & WIN` lockup (`impact/impactBell_heavy_003.ogg`)
- Restraint rule: Never stack harsh high-frequency clicks on every timer tick; keep repeated UI clicks soft and low-HF-risk so the music pulse and major reveal hits stay clean.

## Storyboard

### Scene 1 — The Hook & Room Callout — 3.0s (0.0s–3.0s)
Dark `#11100e` arena frame with `#1b1a17` hero panel and subtle radial gold glow. Top bar shows `BUILD & WIN · PRIVATE FOOTBALL ROOMS` and `ROOM: FC-4092`. Kicker `"BUILD YOUR CLUB. OWN THE MOMENT."` leads into giant headline `"Build your team. Win the room."` Below, the three real stat badges lock in: `99 elite players`, `€300M starting budget`, `10s bid timer`.
Sequential/interaction: yes — the 3 hero stat pillars (`99 elite players`, `€300M starting budget`, `10s bid timer`) snap in sequentially and hold settled for 1.6s.
Audio intent: Immediate authority and competitive matchday anticipation.
Audio-coupled idea: Soft low-end thud on headline arrival; subtle UI tick as the stat pillars lock in.
Music: `happy-beats-business-moves-vol-1-by-ende-dot-app.mp3` (120.19 BPM)
Transition mood: Clean whip/zoom through the `Create a room` action → Scene 2

### Scene 2 — Step 01: Private Match Lobby — 4.0s (3.0s–7.0s)
Recreates `#view-lobby`: left panel shows `Private match lobby — Create or join a room` with `Player Auction PVP` active (`Bid for players together`), `4 players` (`Two semi-finals + final`), Room ID `FC-4092`, and `EUR 300.0M (Fixed Rule)`. Right panel shows `4 Active Owners` (`Real Madrid CF`, `Man City Blue`, `North London XI`, `Bavaria FC` — each at `EUR 300.0M · 0/16 Players`) and a simulated cursor clicking `Start Auction Now`.
Sequential/interaction: yes — the 4 owner cards populate the lobby grid, then the `Start Auction Now` button depresses at `6.2s` to launch the live draft.
Audio intent: Crisp setup rhythm that turns setup into a live multiplayer session.
Audio-coupled idea: Beat-aligned arrival at `3.02s`; clean button click (`interface/click_003.ogg`) on `Start Auction Now`.
Transition mood: Hard match-cut on button press → Scene 3

### Scene 3 — Step 02: Live 10-Second Transfer Auction — 5.0s (7.0s–12.0s)
Centerpiece working-app scene recreating `#view-auction`. Top bar displays `LIVE AUCTION · LOT #1 / 100 (RANDOM ORDER)` and the explicit `10-Second Auction Countdown` (`10 9 8 7 6 5 4 3 2 1` boxes). Left column shows the authentic gold `.fc-card` (`#c59b27`): `EA SPORTS FC · 91 OVR · ST · FRA · Real Madrid · KYLIAN MBAPPE` with `PAC 96 | SHO 91 | PAS 80 | DRI 92 | DEF 29 | PHY 76` and `Transfer Desk Scouting Report`. Right column shows the 4 Owner Bid Consoles firing bids: `EUR 20.0M` → `EUR 45.0M` → `EUR 65.0M` (at `8.02s`, `9.02s`, `10.02s`), resetting and ticking the clock down until the green `SOLD · EUR 65.0M` banner locks in at `11.02s` and holds.
Sequential/interaction: yes — three live bid jumps across owner consoles with button highlights, followed by the emerald `SOLD` stamp at `11.02s`.
Audio intent: Escalating bidding tension culminating in a decisive transfer gavel/bell payoff.
Audio-coupled idea: Low-risk UI clicks on the 3 bids (`8.02s`, `9.02s`, `10.02s`) and a resonant bell (`impactBell_heavy_000.ogg`) on `SOLD` at `11.02s`.
Transition mood: Smooth slide across to the tactical pitch → Scene 4

### Scene 4 — Step 03: Playing XI Pitch & Knockout Predictor — 5.0s (12.0s–17.0s)
Split working-app view combining `#view-squads` and `#view-tournament`. Left side: `#active-squad-pitch` (`#0f3d23` turf) in `4-3-3 Attack` formation with `XI: 11/11 | Extras: 5/5` and `Avg XI Rating: 89.4`, showing gold-rimmed player slots (`Mbappe 91 ST`, `Vini Jr. 89 LW`, `Salah 89 RW`, `Bellingham 90 CAM`, `Rodri 91 CDM`, `De Bruyne 90 CM`, `Van Dijk 89 CB`, `Saliba 87 CB`, `Theo 87 LB`, `Hakimi 86 RB`, `Alisson 89 GK`). Right side: `Multiplayer Knockout Bracket: Semi-Finals & Final Prediction` evaluates Attack, Midfield, Defense, GK & Chemistry, advancing through Semi-Final 1 (`2–1`) and Semi-Final 2 (`3–1`) into the `Grand Final` (`2–0`) to crown the `ROOM CHAMPION`.
Sequential/interaction: yes — forward line slots lock onto the pitch on the beat grid (`12.52s`, `13.01s`, `13.51s`), then the Knockout Bracket connectors light up into the `CHAMPION` trophy card at `14.52s` and hold settled for 2.2s.
Audio intent: Tactical satisfaction and tournament payoff.
Audio-coupled idea: Card-slide accent on pitch lock-in and warm reveal thud (`impactSoft_medium_001.ogg`) when the Grand Final champion banner lights up.
Transition mood: Dramatic crossfade/scale into the final title lockup → Scene 5

### Scene 5 — Outro: Build Your Team. Win The Room. — 3.0s (17.0s–20.0s)
Full-bleed dark `#11100e` hero lockup with champagne-gold border frame. The `BUILD & WIN` brand mark and `"Three clear steps. One champion."` eyebrow frame the final headline `"Build your team. Win the room."` Below: `Private rooms · 2 or 4 players · 99 elite players · €300M budget · 10s bid timer` and the gold primary pill `"Create a room — Invite your friends"`. Holds dead still from `17.4s` to `20.0s` (2.6s settled hold).
Sequential/interaction: none — fast 0.35s entrance locked to the `17.02s` strong cue, then a rock-solid 2.6s hold.
Audio intent: Confident championship closer with music fading smoothly underneath.
Audio-coupled idea: Resonant bell hit (`impactBell_heavy_003.ogg`) locked to `17.02s` strong cue as the final card lands.

**Music mood for this video:** upbeat / cinematic competitive pulse (`happy-beats-business-moves-vol-1-by-ende-dot-app.mp3`)
**Audio summary:** A 120.19 BPM rhythmic bed carries the viewer from the private lobby into a ticking 10-second transfer war room, punctuated by crisp low-risk bid clicks, a resonant SOLD bell, tactical card slides, and a clean championship closer.
