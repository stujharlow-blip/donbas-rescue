# HiM Opening: The Pale Blue Drive In, v7 Photoreal
## Veo 3.1 Prompt Pack, Earth Studio Settings and Upload Plan (v1, 2026-11-26)

ONE SENTENCE: Voyager 1 turns for home, we fall the whole way back to a pale blue dot that rushes up to meet us, skim the Moon, punch through the clouds over Virginia and land at Hull's Drive In at dusk in 1986, where a dog barks at the screen just before Harlow Inc. Productions hits it.

RUNTIME: 33.0 s. MASTER: 3840x2160, 24 fps, 10 bit HEVC, stereo plus 5.1, 48 kHz.

---

## Editor-in-Chief locks before anyone generates

1. **Everything is 24 fps.** Veo 3.1 generates at 24 fps. v6 was 30 fps, and mixing 24 into 30 creates the judder you called herky-jerky. Earth Studio renders at 24 too. One frame rate, no conversion.
2. **Model:** Veo 3.1 in Google Flow, Quality mode for finals. Use Fast only for drafts to test framing.
3. **Clip length:** Veo makes 4, 6 or 8 second clips. Always generate longer than the slot. I trim to the best moment and speed ramp in the edit.
4. **Resolution:** generate at 1080p, then use Flow's 4K upscale on the take you pick. Download the 4K file.
5. **Takes:** generate 3 or 4 takes per shot. Upload the best 2. I pick in the edit.
6. **Audio on** for every shot. Veo's dog bark and drive in ambience are keepers. Space audio gets replaced by our sound design, so Veo's space audio is a guide only.
7. **Start from real images.** Where a shot lists a reference, use Flow's Frames to Video (first frame, last frame) or Ingredients (reference images). Real NASA imagery is what makes space look like footage instead of a render.
8. **Text on screen** (the sign, the countdown): Veo garbles lettering. Generate it, and if the letters are wrong I replace them in post with clean period lettering. Don't burn takes chasing perfect text.

### Global negative prompt (paste into every shot's Negative prompt field)
Veo reads negatives best as a plain list of things to avoid, without the word "no."

```
cartoon, animation, animated, 3D render, CGI look, video game graphics, illustration, anime, painting, plastic skin, waxy faces, airbrushed textures, oversaturated colors, neon glow on everything, lens flare overload, warped hands, extra fingers, morphing faces, melting cars, wobbling geometry, jittery motion, stutter, frame skipping, speed ramps, flicker, garbled text, subtitles, captions, watermark, logo, music, soundtrack, singing, narration
```

Per shot additions are listed below each prompt.

---

## Reference images to download first (all public domain NASA/JPL unless noted)

| Ref | What | Where |
|---|---|---|
| R1 | Voyager spacecraft 3D render, rear three quarter view | NASA 3D Resources (Voyager model) or JPL Voyager image gallery |
| R2 | Pale Blue Dot Revisited (2020 reprocessing of the 1990 Voyager 1 image) | NASA/JPL Photojournal, search "Pale Blue Dot Revisited" |
| R3 | Full disc Earth, Americas facing camera | NASA DSCOVR EPIC image archive (epic.gsfc.nasa.gov), pick a clear day showing North America |
| R4 | Moon limb, high resolution | NASA LRO image gallery, or the Apollo 8 Earthrise reprocessing |
| R5 | Earth Studio still at about 8 km over Virginia | You export it in Section 2, step 11 |
| R6 | Earth Studio final still over Hull's | You export it in Section 2, step 10 |
| R7, R8, R9 | Character stills: the driver, the girlfriend, the dog | Make these first with Flow's image generator using the bibles in Act 2, then use them as Ingredients so the same people and dog appear in DI03, DI04 and DI05 |

---

## Timeline at a glance

| Time | Shot | Source | Veo length |
|---|---|---|---|
| 0:00.0 to 0:04.0 | S01 Voyager in interstellar dark | Veo, R1 | 8 s |
| 0:04.0 to 0:07.0 | S02 The pale blue dot | Veo, R1 + R2 | 6 s |
| 0:07.0 to 0:10.5 | S03 The build, dot to disc | Veo, last frame R3 | 8 s |
| 0:10.5 to 0:12.5 | S04 Skip past the Moon | Veo, R4 + R3 | 6 s |
| 0:12.5 to 0:18.0 | E01 Orbit down to Hull's | Google Earth Studio | render 8 s |
| 0:15.0 to 0:16.0 | C01 Cloud punch (composited over E01) | Veo, last frame R5 | 4 s |
| 0:18.0 to 0:18.5 | FLIP: map still flips into live scene | Edit, R6 | none |
| 0:18.5 to 0:21.5 | DI01 Crane down to the sign and lot | Veo, first frame R6 | 6 s |
| 0:21.5 to 0:23.0 | DI02 Rows of cars, couples in windshields | Veo | 6 s |
| 0:23.0 to 0:24.5 | DI03 The dog barks twice | Veo, R9 | 4 s |
| 0:24.5 to 0:26.5 | DI04 The couple through the windshield | Veo, R7 + R8 | 6 s |
| 0:26.5 to 0:28.0 | DI05 POV push into the screen | Veo | 4 s |
| 0:28.0 to 0:28.5 | Black. Dead silence | Edit | none |
| 0:28.5 | SLAM: HiM emblem, HARLOW INC. PRODUCTIONS | Edit | none |
| 0:29.3 | "presents" | Edit | none |
| 0:30.1 | Movie title (changes per film) | Edit | none |
| 0:32.0 to 0:33.0 | Fade to scene one | Edit | none |

MOTION RULE: one continuous flight that only accelerates, from S01 to the end of the cloud punch, then the landing decelerates into E01's final frame. No stops, no hesitate and pop.

---

## ACT 1: THE LONG WAY HOME

### S01. Voyager in interstellar dark
**Slot:** 0:00.0 to 0:04.0 (generate 8 s). **Mode:** Ingredients with R1.
**Camera:** very slow orbit from rear three quarters around the probe, 10 degrees over 8 s, locked focus.
**Lighting:** one hard point source, the distant Sun as a single bright star frame left. Deep true black. Faint Milky Way band. No fill light.
**Sound (Veo guide):** near silence, a faint low electrical hum, soft irregular telemetry chirps.

```
Documentary IMAX footage of the Voyager 1 spacecraft drifting alone in interstellar space, 24 billion kilometers from home. The large white high gain dish antenna, gold foil bus, long magnetometer boom and RTG power arm are exactly as in the reference. The dish slowly turns toward a tiny bright star at frame left, which is our Sun. Single hard light source from that star, crisp shadows across the dish, everything else falls into deep black. A faint band of the Milky Way behind. Camera performs a very slow, smooth orbit around the probe from the rear three quarter angle. Physically accurate lighting, real metal and foil textures with dust and micrometeorite pitting, shot on a large format digital cinema camera, 24 fps, natural motion blur. Audio: near silence, a faint low electrical hum and soft irregular telemetry chirps.
```
**Negative additions:** `stars streaking, nebula colors, bright fill light, sci fi spaceship, glowing engines, thrusters firing`

### S02. The pale blue dot
**Slot:** 0:04.0 to 0:07.0 (generate 6 s). **Mode:** Ingredients with R1 and R2.
**Camera:** over the dish rim, a slow push past Voyager toward a tiny blue point. Speed builds gently.
**Lighting:** scattered sunlight forms faint diagonal light bands, the look of the famous 1990 photo. Earth is one pale blue pixel inside a band.
**Sound (Veo guide):** hum fades, a low wind like rising tone begins.

```
Continuous shot moving past the rim of Voyager 1's white dish antenna and leaving the spacecraft behind. Ahead in deep black space, faint diagonal bands of scattered sunlight cross the frame, and inside one band sits a single tiny pale blue point of light: Earth, seen from the edge of the solar system, exactly like the reference photograph. The camera pushes slowly and smoothly toward the blue point, gently gaining speed. Photoreal, documentary realism, true black, subtle sensor grain, 24 fps. Audio: the probe hum fades away and a low airy rising tone begins.
```
**Negative additions:** `large visible planet, cartoon star field, colorful nebula, spaceship`

### S03. The build: dot to disc
**Slot:** 0:07.0 to 0:10.5 (generate 8 s, I speed ramp it). **Mode:** Frames to Video. First frame: a frame grab from the end of your best S02 take (or R2). Last frame: R3.
**Camera:** straight ahead, constant acceleration. The point becomes a tiny sphere, then a crescent lit from the side, then fills to a full disc.
**Lighting:** sunlight from frame left, real terminator line, thin blue atmosphere glow on the limb.
**Sound (Veo guide):** a deep rushing rise.

```
Continuous forward flight through deep space toward Earth, accelerating the whole time. The pale blue point grows into a small sphere, then a sharp sunlit crescent, then swells into the full disc of Earth with real white cloud systems, deep blue oceans and the continents of North America, matching the reference image. Sunlight from frame left, a crisp day night terminator, a thin blue atmospheric glow along the edge. Smooth, physically real acceleration, no pauses. NASA documentary realism, true black space, 24 fps. Audio: a deep rushing rise that keeps climbing.
```
**Negative additions:** `fake continents, cartoon clouds, glowing outline, city lights on day side, stars streaking`

### S04. Skip past the Moon
**Slot:** 0:10.5 to 0:12.5 (generate 6 s). **Mode:** Ingredients with R4 and R3.
**Camera:** fast skim low over the Moon's limb, gray cratered horizon whips under the lens left to right with a slight bank, then Earth fills the view ahead. The Earthrise nod.
**Lighting:** hard raking sunlight, long black crater shadows, Earth bright and blue ahead.
**Sound (Veo guide):** a heavy low pass by that drops in pitch, a dusty rumble.

```
High speed camera flight skimming just above the cratered gray horizon of the Moon. The lunar surface whips under the lens from left to right with a slight banking roll, craters and boulders with long black shadows under hard raking sunlight. Earth rises over the lunar horizon ahead, a bright blue and white globe against black space, growing as we rush toward it. Continuous accelerating motion, real Apollo and LRO photographic texture, documentary realism, 24 fps, natural motion blur on the near surface. Audio: a heavy low rumble that sweeps past and drops in pitch.
```
**Negative additions:** `green or brown moon surface, atmosphere on the Moon, astronauts, flags, lunar base, stars streaking`

### C01. Cloud punch over Virginia (composite plate)
**Slot:** 0:15.0 to 0:16.0 over E01 (generate 4 s). **Mode:** Frames to Video, last frame R5.
**Why:** Google Earth imagery has no real clouds. This plate gives us the dive through them, and its last frame matches Earth Studio exactly so I can blend straight back into E01.
**Camera:** straight down, fast dive through a layer of puffy cumulus, ending in clear air above green Blue Ridge ridges.
**Lighting:** golden hour, warm side light on the cloud tops, cool blue shadow inside.
**Sound (Veo guide):** a big airy roar that rushes over and behind us.

```
Aerial camera diving straight down at high speed through a layer of thick white cumulus clouds at golden hour over Virginia. Warm low sunlight on the cloud tops, cool blue shadows inside the cloud, wisps streaking past the lens. The camera bursts out the bottom of the clouds into clear air, revealing green forested Blue Ridge ridges, farm fields and a two lane highway far below, matching the reference image. Real aerial footage, shot from a high altitude drone, 24 fps, natural motion blur. Audio: a huge airy wind roar that rushes over the camera and away behind it.
```
**Negative additions:** `airplane wing, propeller, cockpit, birds, storm, lightning, fog filling the whole frame at the end`

---

## ACT 2: HULL'S DRIVE IN, SUMMER 1986, DUSK

### Character bibles (use these words every time)
* **THE DRIVER:** about 28, feathered brown hair, light stubble, denim jacket over a faded concert tee, easy grin. Relaxed, happy, in love. Never looks at camera. Never speaks.
* **THE GIRLFRIEND:** about 26, big permed curls, jean jacket, gold hoop earrings, leaning into him. Never looks at camera. Never speaks.
* **THE DOG:** scruffy golden retriever mix, shaggy coat, red bandana around the neck. Real dog behavior only: ears up, weight forward, barks. Never cartoon behavior, never human expressions.
* **THE TRUCK:** 1984 square body Chevy pickup, two tone tan and cream, a little rust, window speaker hooked on the driver door.
* **THE LOT:** about 20 cars from 1978 to 1986: Camaro Z28, Pontiac Trans Am, Monte Carlo SS, Ford Bronco, Cutlass Supreme, a wood paneled station wagon. Grass and gravel rows facing a big white screen. Blue Ridge foothills behind, last light in the sky.

Background people are life, not story: popcorn, beer cans, cigarette smoke, a couple leaning together, kids on a hood. None of them get focus.

**Act 2 negative additions (add to every DI shot):** `modern cars, LED headlights, smartphones, modern clothing, people looking at camera, waving at camera, crowd posing, clean showroom cars, wet road reflections`

### FLIP: map still to live scene
**Slot:** 0:18.0 to 0:18.5. Done in the edit. E01 lands on R6, the still turns over on its horizontal axis like a card, and DI01 starts on the same framing underneath. Sound: a paper snap plus a low whoosh. Nothing to generate.

### DI01. Crane down onto the sign and the lot
**Slot:** 0:18.5 to 0:21.5 (generate 6 s). **Mode:** Frames to Video, first frame R6.
**Camera:** starts on the overhead framing of R6, tilts up from straight down to an oblique angle while descending like a crane, settling at the tall roadside sign with the lot and screen beyond.
**Lighting:** dusk, deep blue sky with an orange band on the horizon, the sign's neon just switched on, headlights going off one by one.
**Sound (Veo guide):** crickets, distant highway, car doors, a faint neon buzz, muffled movie sound from window speakers.

```
Real 35mm film footage, summer 1986. Starting from an overhead aerial view of a small rural drive in movie theater, the camera smoothly tilts up and descends like a crane shot to a tall vintage roadside neon sign reading "HULL'S DRIVE IN" in red and white letters, the neon just flickering on. Beyond it, about twenty late 1970s and early 1980s American cars park in rows on grass and gravel facing a huge white outdoor movie screen, with green Blue Ridge foothills behind. Dusk: deep blue sky, a band of orange on the horizon, a few headlights switching off. Warm Kodak film stock look, fine grain, gentle halation around the neon, natural documentary realism, 24 fps. Audio: crickets, a car passing on the highway, a car door shutting, faint neon buzz and muffled movie sound from window speakers.
```
**Negative additions:** `modern LED sign, misspelled sign, city skyline, parking lot asphalt with lines, daytime sun`

### DI02. Rows of cars, couples in windshields
**Slot:** 0:21.5 to 0:23.0 (generate 6 s). **Mode:** text, optional Ingredients with a lot reference frame from DI01.
**Camera:** slow lateral dolly along a row at windshield height, shallow depth of field.
**Lighting:** cool blue projector light flickering across windshields, warm dome lights in a couple of cars, the last glow of dusk.
**Sound (Veo guide):** window speaker movie audio, a laugh, a pop can opening, crickets.

```
Real 35mm film footage, 1986 drive in movie theater at dusk. A slow sideways dolly along a row of parked cars at windshield height: a black Pontiac Trans Am, a red Camaro Z28, a wood paneled station wagon, a Monte Carlo. Inside each windshield, couples sit close together, faces softly lit by flickering blue light from the movie screen. A metal window speaker hangs on each driver door. Someone eats popcorn, cigarette smoke curls out of an open window, two teenagers sit on a car hood sharing a soda. Everyone watches the screen, nobody looks at the camera. Shallow depth of field, warm film grain, natural skin texture, documentary realism, 24 fps. Audio: tinny movie sound from window speakers, a soft laugh, a can popping open, crickets.
```
**Negative additions:** `faces in sharp focus staring at lens, kissing close up, glamour lighting`

### DI03. The dog barks twice
**Slot:** 0:23.0 to 0:24.5 (generate 4 s). **Mode:** Ingredients with R9 (dog) and a truck reference.
**Camera:** low angle from the tailgate, locked off with a slight handheld drift, the dog large in frame with the glowing screen behind.
**Lighting:** cool screen light rimming the dog's fur, warm dusk sky.
**Sound (Veo guide):** two sharp, deep barks synced to the dog's mouth. Hard cut on the second bark.

```
Real 35mm film footage, 1986 drive in at dusk. A scruffy golden retriever mix wearing a red bandana stands in the bed of a tan and cream 1984 Chevy pickup truck, front paws on the edge of the bed, ears up, staring at the giant glowing movie screen in the distance. The dog barks twice, two sharp deep woofs, mouth and chest moving in sync with each bark, then holds its stare. Low angle from the tailgate, slight natural handheld drift. Cool screen light rims its shaggy fur, the dusk sky glows behind. Natural animal behavior, real fur detail, warm film grain, 24 fps. Audio: exactly two loud, deep dog barks, crickets and faint movie sound underneath.
```
**Negative additions:** `cartoon dog, talking dog, human expressions on dog, more than two barks, howling, growling, dog jumping out`

### DI04. The couple through the windshield
**Slot:** 0:24.5 to 0:26.5 (generate 6 s). **Mode:** Ingredients with R7, R8 and the truck.
**Camera:** from the hood looking in through the windshield, locked off, slow push in 5 percent.
**Lighting:** flickering screen light on their faces, dash glow, reflections of the screen faint on the glass.
**Performance:** he has his arm around her. He glances back over his shoulder toward the dog through the rear window, grins, then turns back to the screen. She keeps watching.

```
Real 35mm film footage, 1986, view from the hood looking in through the windshield of a 1984 Chevy pickup at a drive in movie. A man about 28 with feathered brown hair and a denim jacket over a faded concert tee sits with his arm around his girlfriend, about 26, with big permed curls, a jean jacket and gold hoop earrings, leaning into him. Flickering blue and white light from the movie screen plays across their faces, faint reflections of the screen slide across the glass. He glances back over his shoulder toward the truck bed, grins, then turns back to watch the screen. She keeps watching, smiling. Neither looks at the camera. Slow gentle push in. Natural skin texture, warm film grain, documentary realism, 24 fps. Audio: muffled movie sound from the window speaker, a quiet chuckle from him, crickets outside.
```
**Negative additions:** `talking, dialogue, kissing, looking into lens, beauty filter, smooth skin`

### DI05. POV push into the screen
**Slot:** 0:26.5 to 0:28.0 (generate 4 s). **Mode:** text, optional first frame from a DI04 frame grab.
**Camera:** driver's point of view from the seat, dashboard and steering wheel in the foreground, the giant screen beyond. Smooth forward push through the windshield glass until the bright screen fills the frame.
**Lighting:** the screen is a bright blank glowing white. I composite a real style film leader countdown (5, 4, 3, 2) onto it in the edit so the numbers are clean.
**Sound (Veo guide):** projector hum rising, window speaker sound swelling.

```
Real 35mm film footage, 1986, point of view from the driver's seat of a pickup truck at a drive in. The dashboard, a vintage steering wheel and a hanging window speaker sit in the dark foreground. Through the windshield, the huge outdoor movie screen glows bright white against the dusk sky, cars silhouetted in front of it. The camera pushes smoothly forward through the windshield glass and across the lot toward the screen until its bright white surface fills the entire frame. Warm film grain, gentle halation, 24 fps. Audio: a rising projector hum and swelling speaker sound.
```
**Negative additions:** `numbers on screen, movie scene on screen, text on screen, dashboard GPS, modern interior`

---

## ACT 3: THE HIT (built in the edit, nothing to generate)
0:28.0 black and dead silence. 0:28.5 SLAM, gold HiM emblem and HARLOW INC. PRODUCTIONS with settle zoom and slight shake. 0:29.3 "presents." 0:30.1 movie title. 0:32.0 fade to scene one. Same design as v5.

---

## SOUND PLAN (Sound Designer)
* **Space:** replace Veo audio with our design. Voyager carrier hum and telemetry chirps, a rising airy tone through S02 and S03, Doppler pass bys with sub weight on the Moon skim, the atmospheric roar on C01 moving front to rear in 5.1.
* **Drive in:** keep Veo ambience as the bed, layer real crickets, distant US 11 traffic, window speaker murmur, neon buzz on DI01.
* **The dog:** use Veo's two barks if clean and in sync. Layer a real recorded bark under each (Sonniss GDC library) for weight. Hard cut on bark two.
* **Slam:** struck anvil, crash, sub drop, saturated low brass braam. Half a second of silence before it.

## MUSIC PLAN (Composer)
Theme in one sentence: a lonely pad that becomes a homecoming. Key D, tempo 70 BPM rising to 92 at the hit. Space: deep D pad that builds. Moon skim: rising fifth horn line. Drive in: the score dips under a warm 1980s synth and guitar texture coming from the screen speakers. Hit: full D major brass stab and horn call, chime on "presents," lift to E major with timpani on the title, resolve to D. All original, stems exported.

## MIX AND MASTER
48 kHz, 24 bit. Stereo at about minus 16 LUFS, true peak minus 1 dBTP. 5.1 Dolby Digital in the file. Slam is the loudest moment. Picture: 3840x2160, 24 fps, 10 bit HEVC, plus a 1080p review copy.

## CREDITS
Voyager, Pale Blue Dot, EPIC Earth and Moon imagery courtesy NASA/JPL, NASA GSFC and LRO. Earth zoom imagery: Google Earth plus the data providers shown on screen (attribution stays visible during E01, as Google requires). Video shots generated with Google Veo 3.1. No NASA logo, no implied endorsement.

---

## SECTION 2: GOOGLE EARTH STUDIO, ORBIT TO HULL'S (shot E01)

Earth Studio runs only in Chrome on a Mac or PC. It will not work on the iPad.

1. Go to earth.google.com/studio in Chrome and sign in with your Google account.
2. **New Project > Quick Start > Zoom-To.** Earth Studio turns on Logarithmic Altitude for Quick Starts, which makes the fall from space read as one smooth, even move instead of speeding up at the end. Confirm it under **Animation > Advanced** before you touch any keyframes.
3. **End framing (set this first):** search `37.829085, -79.382471`. Look straight down (tilt 0), altitude about 400 m, the whole lot and screen in frame. Rotate the heading so the screen sits at the top of frame and the rows of cars face up. This is the frame that flips into DI01.
4. **Start framing:** pull back until the full Earth disc fills about 70 percent of the frame with Virginia near center, still looking straight down. This matches the end of S04.
5. **Project Settings (press P):** Dimensions 3840 x 2160. Frame rate 24. Duration 8 seconds (192 frames). I retime it to 5.5 s in the edit, the extra frames give me room.
6. **Keep two keyframes only** (start and end). Earth Studio warns that three or more keyframes on a space to ground move can cause stops or bumps.
7. **Easing, in the Curve Editor:** start keyframe linear, no ease out, so we arrive at full speed from the Moon skip. End keyframe ease in, a long soft landing over the last 2 seconds. Altitude shows on a log scale there, so a straight line is what looks smooth.
8. **A little life:** keyframe heading to rotate about 30 degrees across the move. Leave tilt at 0 the whole way so nothing wobbles.
9. **Light:** add the Time of Day attribute and set a summer evening, around 7:30 pm local, so the ground still reads. I grade it down to dusk to match the drive in. Leave atmosphere on. Earth Studio has no real clouds, that's what plate C01 is for.
10. **Final still (R6):** go to the last frame and click the snapshot button. Name it `HiM_PBDI_v7_E01_end_still.jpg`.
11. **Cloud handoff still (R5):** scrub to the frame where altitude reads about 8 km, take a snapshot, name it `HiM_PBDI_v7_E01_cloud_handoff_8km.jpg`, and write down the frame number.
12. **Render:** click Render, choose local render, JPEG at max quality, file name `HiM_PBDI_v7_E01_EarthZoom`. Leave attribution on, bottom right. Google requires "Google Earth" and the imagery providers to stay visible. It downloads a zip of 192 frames.
13. **Save the project:** File > Export (press E) to get `HiM_PBDI_v7_E01_EarthZoom.esp`, so I can reproduce or tweak the move.

---

## SECTION 3: WHERE TO UPLOAD

**Folder:** github.com/stujharlow-blip/donbas-rescue, branch **him-productions**, folder **HiM/PaleBlueDriveIn/v7/clips/** (already created, with this shot list inside as README.md).

**File names** (take number at the end):
`HiM_PBDI_v7_S01_take1.mp4`, `..._S02_take1.mp4`, `..._S03_`, `..._S04_`, `..._C01_`, `..._DI01_` through `..._DI05_`, plus `HiM_PBDI_v7_E01_EarthZoom.zip`, `HiM_PBDI_v7_E01_EarthZoom.esp`, and the two Earth Studio stills.

**Files under 25 MB** (GitHub's limit for browser uploads):
1. In Safari open the repo, tap the branch menu, pick **him-productions**.
2. Open HiM > PaleBlueDriveIn > v7 > clips.
3. Tap **Add file > Upload files**, pick the clips from Files or Photos.
4. Commit message `v7 clips`, commit directly to him-productions.

**Files over 25 MB** (most 4K clips and the Earth Studio zip):
1. In the repo tap **Releases > Draft a new release**.
2. Tag `pbdi-v7-clips`, target branch **him-productions**, title `PaleBlueDriveIn v7 clips`.
3. Attach the files (each can be up to 2 GB) and tap **Publish release**.

Then tell me "clips are up." I pull them, cut, color match, score, mix stereo and 5.1, master at 4K, and post the master as a release with the link in the spec.
