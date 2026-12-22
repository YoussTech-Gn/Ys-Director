# Workshop reference table (working notes)

Source: `FULL-TRANSCRIPT-38f14vHSCFo.md`. Times are caption times (h:mm:ss, start of a ~40 s window).
Kind: RULE = taught as practice. DEMO = shown on screen. TRIAL = speaker is testing. FAIL = failure seen. CLAIM = stated without proof. INFO = fact about tools/offer.

| Time | Kind | Point |
| - | - | - |
| 0:34:41 | RULE | Order: script, assets, video. Script uses normal screenplay format |
| 0:36:02 | DEMO | Same prompt twice without assets gives different people |
| 0:37:22 | RULE | Separate image per asset. Any object seen more than twice in different shots needs its own sheet. Location has front AND back view |
| 0:38:02 | CLAIM | About 70% of video quality comes from images, location image most. Model does not fix bad input |
| 0:39:23 | RULE | Claude expands a short brief to a long prompt (up to ~5,000 chars), Soul Cinema for first look, Seedream 5.5 to edit |
| 0:42:46 | RULE | Fix a location defect in Seedream, then apply only the fixed area as a mask over the original |
| 0:42:46 | RULE | Location gate: always make a short video test (several angles). Objects, light, textures must not jump |
| 0:43:26 | RULE | Good location = motivated light + one prominent anchor object + three-quarter angle |
| 0:45:28 | RULE | Character sheet: neutral background, face close-up right, headless front and back body left. Reason: low-res small face gets picked in wide shots |
| 0:47:29 | RULE | Keep asymmetry and imperfection; symmetric head-on faces read as artificial |
| 0:48:50 | RULE | One sheet per state (arm, scar, hair). Video model has no story memory; "script supervisor" role |
| 0:50:55 | DEMO | Edits chained 5 times ruin texture. Always go back to the original and do ONE pass |
| 0:52:58 | RULE | Names: Leo_flamethrower or V1, V2 |
| 0:55:05 | RULE | Four shot sizes, alternate them; four angles (low, high, 3/4, long lens) |
| 0:57:09 | RULE | Shot row = size + angle + action + line + seconds. If a cell cannot be filled the shot is not ready |
| 0:58:29 | RULE | Group shots into a generation by model limit (Seedance 30 s, HappyWan 45 s); overflow goes in a second generation |
| 0:59:50 | RULE | A generation is a take. Often only a small part is used; choice happens in the edit |
| 1:01:54 | RULE | Character video ID: voice, expressions, full body, signature moves |
| 1:04:37 | DEMO | Orbiting run: grey-box Blender previs worked where prompting failed |
| 1:05:18 | DEMO | Object with a mechanism (jukebox pearls): make a video of how it operates, use it as reference. "Object video ID" |
| 1:05:59 | DEMO | Camera path on a top-down map made by Claude. ~40 prompt tries failed before it. Hand-drawn also fine |
| 1:07:21 | DEMO | 2 s wide "contact shot" at start fixes placement; costs those 2 s, rest stays consistent |
| 1:10:08 | INFO | Phone-as-camera to Blender app is his own, unreleased. Handheld previs gives a livelier camera |
| 1:10:48 | RULE | Request to Claude has a fixed order: model, number of shots, seconds per shot, tagged who/where, action, line in quotes, tone of the line |
| 1:13:32 | CLAIM | Short film of 5-7 min possible in a day; feature Hell Grind took 2 weeks with 15 people |
| 1:21:07 | RULE | Slop ladder: integrity, then logic, then cinema. Fix from the bottom up |
| 1:23:11 | RULE | Image slop signs: flat fill, plastic skin, oversharpening, mush in fine detail, everything in focus, CG look |
| 1:25:15 | CLAIM | Model fingerprints: GPT Image too crisp, Nano Banana too smooth. Barely visible in the still, visible once animated |
| 1:26:37 | RULE | Name the problem, find the root (asset, prompt, story state), change one thing at a time |
| 1:27:17 | INFO | Seedance 2.5: 480p draft 90 cr, promote chosen take to 1080p 480 cr |
| 1:27:58 | RULE | Upscale only after the timeline is locked (conflicts with 7-day draft expiry, see AUDIT) |
| 1:28:41 | INFO | HappyWan 30 s: 30 cr at 480p, 120 at 1080p. Max 1080p, 45 s |
| 1:29:23 | RULE | Use the arena leaderboard by use case to shortlist a model |
| 1:38:55 | RULE | Give the agent project context first; make folders (characters/locations/scenes, then faces/outfits) before generating |
| 1:42:58 | RULE | Casting: face only, grey bg, loose brief, 100 options, a person picks. Outfit is a SEPARATE second step, also 100 options, then combine |
| 1:47:14 | INFO | Soul: 8 images = 1 credit, so 100 = ~12.5 cr. Iterate where it is cheap (images), not in video |
| 1:52:44 | CLAIM | Prompt engineering matters less now; filmmaking skill is the bottleneck |
| 1:56:58 | FAIL | Seedance adds background noise and music even when told not to |
| 1:57:38 | CLAIM | HappyWan directs better: cuts between shots make more sense, even from a simple prompt |
| 1:59:10 | RULE | A shared skill gives the whole team the same prompt structure, so every shot matches. High effort is enough for prompting |
| 2:06:40 | RULE | Turn any repeated technical step into a skill; keep the human request for creative choices only |
| 2:07:22 | RULE | Sheet recipe: three panels, grey bg, face visible only in the close-up, Seedream 5.5 at 4K. Highest quality for sheets and locations |
| 2:12:13 | RULE | Sheet check list: cuffs, boots, trousers, hair same in all panels; same person as the cast face. Larger face wins |
| 2:12:53 | INFO | Real actor: upload own photo in place of the generated face (consent matters) |
| 2:14:14 | RULE | Voice: describe the person behind it, not pitch and speed. 4 unique options, generated from scratch, no presets (Seed Audio 1.5) |
| 2:17:01 | RULE | Real work runs in parallel (outfits of the next character while a sheet renders) |
| 2:21:06 | RULE | Video ID: two panels, speaking close-up + silent full-body turn, grey bg, face + outfit + voice as inputs, HappyWan Prime 1080p |
| 2:22:26 | DEMO | Ran A/B with and without external audio. Chose WITHOUT; Seedance 2.5 voices had grown generic, HappyWan's were fine |
| 2:23:06 | RULE | Default 4 takes per video request; 1-2 if credits are short |
| 2:24:32 | FAIL | 15-panel sheets overload the model (which face?). Two or three clear panels are enough |
| 2:30:06 | RULE | Lessons came from Seedance 2.5. Do not turn them into fixed rules; retest per model |
| 2:31:00 | RULE | Asset gate: face, layout, bg, outfit, voice all right before any scene. Then save as an element (@Selena), and verify it is the VIDEO, not the sheet |
| 2:35:52 | TRIAL | Location: grey clay layout in Seedream (20 options), texture swatches in Soul 2, combine in Seedream. "Want to see if it works" |
| 2:40:39 | RULE | New outfit = go back to the ORIGINAL face, not the finished sheet (second-generation edit adds slop) |
| 2:44:00 | RULE | Same chat per film keeps the recipe, but long chats compact. One project per film |
| 2:46:45 | RULE | Look variants saved as separate elements (image and video) |
| 2:50:10 | RULE | Three boards: characters, locations, and one mapping each scene to the exact asset versions it uses. A lead had 8+ states with distinct names |
| 2:52:18 | TRIAL | Clay + swatch result: overall look close to the grey layout; gain is dust, rust, grain on zoom |
| 2:54:20 | RULE | Location+character test: 8 s, two shots (close-up, then medium walking). Judge ONLY consistency, not directing or sound |
| 2:57:11 | RULE | Viewer challenge: why video ID, given 30 s reference limit? Needed for voice, laugh, quirks. Generic character: image sheet is enough |
| 3:00:18 | CLAIM | Start-frame-then-animate is an old workflow. Now: assets, then reference-to-video |
| 3:05:01 | FAIL | Background voices appeared that nobody asked for |
| 3:08:33 | TRIAL | Assets generated in log for grading. Called unnecessary with the newest models |
| 3:19:36 | INFO | Contest winners: 4 people, 7 days, one shared folder (guest account, not the host) |
| 3:20:18 | RULE | Everyone explores the same scene in parallel, but ONE person holds the final decision |
| 3:21:39 | CLAIM | Generating is quick; DECIDING is the slow part. The deadline forced decisions |
| 3:23:01 | RULE | Production and edit run together: a missing close-up is generated during the edit |
| 3:51:18 | INFO | Pinned chat message holds the skills used for video prompts, with instructions. Not in the transcript |
| 3:54:09 | RULE | New project: hand Claude the project name or images and make it study each element (who is who) before the first shot |
| 3:57:40 | DEMO | Small worn items (earpiece) and the rifle each get their own element |
| 3:59:05 | RULE | Think of geography first (mountain one side, speakers opposite, truck between), then write shots |
| 3:59:45-4:06:00 | DEMO | Full 7-shot list for one generation: close-up dial click, zoom to dust, same-side line "Here they come", low camera in dust, monster jump slow-mo, orbit + pullback on fire, hit |
| 4:01:49 | RULE | Cut on cause and effect: dial click drives the zoom in the next shot. The edit makes the zoom feel motivated |
| 4:06:40 | RULE | Direction words beat a "make me a cool film" request; otherwise takes are random |
| 4:09:50 | RULE | Drawings go to Claude to write the prompt, not to the video model |
| 4:12:01 | RULE | HappyWan acting: give the reason and situation, not muscle detail |
| 4:14:33 | CLAIM | Which LLM writes the prompt matters little; long projects gain from a stronger one |
| 4:19:31 | RULE | Blocking is the director's job: state left/right of the anchor and hold it across shots |
| 4:23:19 | INFO | Result: 18 s, 7 shots, close to usable on take one |
| 4:23:19 | FAIL | Asked left hand, got right in both takes. Accepted: story unaffected |
| 4:24:00 | FAIL | Information order broken: monsters already visible outside the dust BEFORE the shot that reveals them. Clean picture, wrong story |
| 4:25:23 | RULE | Build the timeline after each generation, not after all of them: shows what is missing |
| 4:26:56 | RULE | Cut dead space so the zoom starts right on the dial click |
| 4:28:18 | RULE | Reveal problem is take-dependent: same shot works in take 2 because of its neighbours. Judge a shot in sequence, not alone |
| 4:28:18-4:32:42 | DEMO | Final scene intercut from 2 takes of the same 7-shot prompt, picked PER SHOT. No regeneration needed; rejects kept aside as backup |
| 4:32:42 | FAIL | Stray extra frame at a cut (human edit too) |
| 4:34:06 | INFO | NSFW false flags happen; credits refunded (his statement) |
| 4:34:47 | RULE | Sound breaks when intercutting takes; mix comes later. After the first cut he found geography unclear and added an establishing shot BEFORE it |
| 4:36:14 | RULE | Previs (Three.js, faster for this) allows one ambitious continuous move. "Build the scene first for approval, then render" |
| 4:45:37 | DEMO | Previs v1 wrong (bike direction, slow transition, too close). Fixed in v2 for no video cost. Direct the previs, not the video model |
| 4:48:40 | RULE | Real product: photograph several angles, one image, use as reference |
| 4:58:14 | CLAIM | Muse Video 2: short prompts work best, readable on-screen text, needs few references. Grammar differs from Seedance and HappyWan |
| 5:06:58 | FAIL | Seamless opening transition confused the model in some takes; at least one take followed the previs |
| 5:07:48 | RULE | Pick the take by blocking and camera, note what is missing (face, puppy reaction) |
| 5:10:25 | FAIL | Mountain does not match the main scene. His guess: purple previs lines constrained the model. Not retested |
| 5:11:43 | DEMO | One project LUT made by a colleague, applied by Claude in Resolve |
| 5:12:23 | DEMO | Agent edit brief: cut dead space, speed ramps, sound design, music on A3 |
| 5:15:09 | CLAIM | For a short scene he would edit it himself; agent edit is worth it on large or background work |
| 5:22:37 | FAIL | Agent edit: unwanted slow motion, an extra frame, missing frames, angles off. Fixed by hand |
| 5:26:47 | RULE | After manual picture changes the sound had to be redone. Sound follows picture lock |
| 5:27:37 | FAIL | Viewer spotted the mountain mismatch; he shipped it knowingly for lack of time |
| 5:28:26 | INFO | Own voice: ~15 s sample as reference, or redub later with Seed Audio 1.5 |
| 5:29:09 | CLAIM | Scene built in about 1.5 h with little iteration |
| 5:37:16 | CLAIM | Winners spent $320 (1st), $1,600 (2nd), $1,400 (3rd). Shows a low budget can win; three winners prove no trend |
