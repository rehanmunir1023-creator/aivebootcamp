# v2 lessons: built from the Research rows in the AIVEB Lesson Bank (verified 12 Dec 2026).
from lessons import YT, L, SK, CAR, car

LESSONS = []
def add(**k): LESSONS.append(k)

add(course="01 Meet Your AI Editing Team", no=1, slug="01-1-your-ai-editing-team", build="Adapt",
 title="Meet Your AI Editing Team (Who Does What)", top=YT["nate_destroyed"], spp=3, ppp=3,
 sixty=["🤖 Your editing team is a set of AI tools, each with one job. You talk to Claude; it directs the rest.",
        "🛣️ Two routes: Claude Design (browser, no setup, fast) or Claude Code + HyperFrames (more control, real MP4s).",
        "🧠 The team gets better every edit, because you save what you liked as a skill."],
 steps=[
  ("Watch the demo", "0:00–4:44", [
    "Text on screen, subtitles, charts and moving the face are all done by describing them.",
    "Nate estimates the 23-second intro would have taken him about 2 hours by hand (0:51).",
    "The 'Sizzle' at 1:42 was animated and rendered by HyperFrames + Claude Code: HTML → browser → FFmpeg → MP4.",
    "⚠️ Mistake: expecting a perfect first render. His logo vanished in the final. Always review before sending."]),
  ("Route 1: Claude Design", "4:44–10:33", [
    "Set up a design system first (logo, colours, fonts) so every animation matches the brand.",
    "Click From template → Animation, attach your MP4, paste the Route 1 prompt and a transcript with timestamps.",
    "No MP4 export: screen-record it, or use Hand off to Claude Code and ask it to render an MP4.",
    "⚠️ Mistake: vertical video with no layout notes covers the face. Say 'face bottom half, graphics top half'."]),
  ("Route 2: HyperFrames", "10:33–15:41", [
    "HyperFrames ships ready-made blocks: notifications, post cards, transitions, 3D UI reveals.",
    "Expect to iterate: Nate rendered 60+ videos in a day while testing, and his demo was version five.",
    "Taste still matters: specific direction beats a vague one-line prompt.",
    "⚠️ Mistake: 'make me a product demo' from just a URL. Give the scene list, pacing and examples."]),
  ("Set up the studio", "15:41–18:35", [
    "Use Claude Code in VS Code (see files and renders) or the Claude desktop app (built-in preview).",
    "Paste the official repo URL with the Setup prompt. Needs Node.js 22.19+ and FFmpeg.",
    "After every round of notes: 'build up a skill for this'. That is how your studio improves.",
    "⚠️ Mistake: cloning someone's kit and expecting your style on day one. You train it with your notes."]),
  ("Live edit with feedback", "18:35–30:45", [
    "Ask Claude Code to use a video skill in plan mode; say yes to word-level transcription.",
    "Read the plan before approving: writing the HTML is where most tokens go.",
    "When the chat gets long (his hit 263K tokens), ask for a handoff summary, clear, paste it back.",
    "⚠️ Mistake: notes like 'make it better'. Give time + problem: 'at 0:12 the blur is on top of the text'."]),
  ("Know the cost and speed", "30:45–31:46", [
    "First run ~260K tokens of context, the feedback round ~125K.",
    "The whole project used about 10% of his 5-hour window on the $200/month Max plan.",
    "Render one video at a time; several at once slows your computer.",
    "⚠️ Mistake: rendering while screen-recording. His facecam glitched for exactly this reason."]),
 ],
 prompts=[
  ("Route 1: Claude Design", "I've attached a video called [FILE NAME]. Create a [vertical 9:16] animated version. Keep me on screen and add text, motion graphics and animations that sync with what I'm saying. Put my face in the bottom half and graphics in the top half. Here is the full transcript with word-level timestamps; use it to time every graphic: [PASTE TRANSCRIPT]"),
  ("Setup: Claude Code", "Here is an open-source video editing tool I want to use: https://github.com/heygen-com/hyperframes. Analyse the repo, install it and its core skills in this project, check that Node.js 22.19+ and FFmpeg are installed (install them if not), then render a 5-second test video. Explain each step in one line."),
  ("First edit (plan mode on)", "Use the HyperFrames skills to animate [FILE NAME]. First transcribe it with word-level timestamps. Then ask me: layout, full length or trimmed, captions yes or no. Show me the scene-by-scene plan and wait for my approval before writing any code."),
  ("Feedback", "Notes on v1: at [0:12] the blur sits on top of the text, put it behind. At [0:20–0:25] the text is too close to the edge, add padding. Keep everything else. Render v2."),
  ("Reset a long chat", "Give me a handoff summary of everything you've built, where every file is, and the decisions we made, so I can clear this session and continue."),
  ("Save the style", "Save what I liked in this edit (fonts, colours, layout, pacing, sounds) as a skill called [my-style] so the next video starts from it."),
 ],
 deeper=[("🧰 HyperFrames official repo (install, skills, catalog)", L["hf_repo"]),
         ("📖 HyperFrames quickstart", L["hf_docs"]),
         ("🧰 Nate Herk's free Herk Edit Kit (15 skills, 406 motion cards)", L["kit"]),
         ("✂️ video-use, the open-source trimmer", L["videouse"])],
 sell=["🏷️ Clip type: FAQ/Trust clip and Quick-Hit Transformation (talking head + synced graphics).",
       "🏪 Buyers: US local owners who already talk to camera: cosmetic dentists, med spas, realtors, gyms.",
       "💬 \"Film 30 seconds answering one question your customers always ask. I'll send it back the same day with captions, graphics and your branding.\""],
 task=["Pick your route: Claude Design today, or HyperFrames after lesson 2.",
       "Make one 20–40 second clip with the Route 1 prompt.",
       "Post it with one line: which team member surprised you most."],
 pdf_title="Your AI Editing Team")

# ---------- shared verified links (12 Dec 2026) ----------
V = {
 "quick": "https://hyperframes.heygen.com/quickstart",
 "studio_dl": "https://hyperframes.studio/download",
 "connector": "https://hyperframes.studio/tools/mcp-server-for-video",
 "sk_create": "https://support.claude.com/en/articles/12512198-how-to-create-custom-skills",
 "sk_use": "https://support.claude.com/en/articles/12512180-use-skills-in-claude",
 "adlib": "https://www.facebook.com/ads/library/",
 "ttcc": "https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en",
 "maps": "https://www.google.com/maps",
 "sav": "https://www.youtube.com/watch?v=76KH-GZZ5w4",
 "evan": "https://www.youtube.com/watch?v=DqFjak694PQ",
 "metareels": "https://www.facebook.com/business/ads-guide/update/video/instagram-reels",
 "trial": "https://help.instagram.com/1013292530224018/",
 "commons": "https://commons.wikimedia.org",
 "eleven": "https://elevenlabs.io/app/speech-synthesis/text-to-speech",
 "alici": "https://alici.ai/formulas/guide/how-to-make-videos-like-graceomalley3+8iymqunu",
 "overseer": "https://www.overseeros.com/blog/youtube-channel-blueprint-cloning",
}
SAV = ("Savannah Sanchez, The Social Savannah (Motion)", "15+ Proven UGC Ad Hooks That Are Working Right Now", V["sav"])
EVAN = ("Evan Lee, Motion", "What Is Creative Strategy? The 3 Jobs of a Hook", V["evan"])
OURS = "AI Video Editing Bootcamp"

add(course="01 Meet Your AI Editing Team", no=2, slug="01-2-install-hyperframes", build="Adapt",
 title="Install HyperFrames and Connect Claude", top=YT["kacper"], spp=3, ppp=3, next="Your First Edit by Chatting (15 minutes)",
 sixty=["🧩 HyperFrames turns video into code: you describe it, Claude writes HTML, HyperFrames renders a real MP4.",
        "🆓 Free and open source (Apache 2.0), renders on your computer. You only pay for your AI plan.",
        "🔌 Three ways in: the Studio app (easiest), Claude Code (most control) or the Claude chat connector (no install)."],
 steps=[
  ("Know what you're installing", "1:00–2:30", [
    "Claude writes the HTML; HyperFrames renders it to MP4. You never write code.",
    "Any agent works, but models with small context windows struggle.",
    "No per-render fee and no subscription for the tool itself.",
    "⚠️ Mistake: thinking 'free' means zero cost. The tokens Claude spends writing your video are not free."]),
  ("Pick your way in and install", "2:30–3:45", [
    "Studio app: hyperframes.studio/download → install → sign in with a free HeyGen account → pick Claude Code in the agent menu.",
    "Claude Code: run `npx skills add heygen-com/hyperframes`, choose Core Skills. Needs Node.js 22.19+ and FFmpeg.",
    "Claude chat: switch on the HyperFrames connector (by HeyGen, beta). Describe the video, get the MP4 back.",
    "⚠️ Mistake: the chat connector for 4K, custom frame rates or MOV. It renders default MP4 only."]),
  ("Learn the loop", "3:45–5:29", [
    "Doctor: `npx hyperframes doctor` checks Node and FFmpeg the first time.",
    "Author → Preview gate → Lint + validate → Render. Everything stays on your computer except your prompts.",
    "Approve the preview before any render.",
    "⚠️ Mistake: skipping lint/validate. One missing logo and the whole render fails."]),
  ("Make your first video", "5:30–12:30", [
    "Type /hyperframes and describe the video. Claude researches, scaffolds, adds narration and music, then lints.",
    "Draft render first, let Claude check frames from every scene, then the final render. His 88-second video took 3–4 minutes.",
    "Render workers: he uses 3 while working, up to 12 when away from the computer.",
    "⚠️ Mistake: trusting facts the AI researched. Kacper found errors in his own one-shot video. Check facts first."]),
  ("Know the token cost", "18:20–19:37", [
    "Five sessions used a little over 1 million tokens.",
    "He estimates about $15–18 at API prices; on his subscription it was 22% of his weekly limit.",
    "More templates and skills = fewer tokens.",
    "⚠️ Mistake: one huge 'make everything' prompt. Steer in small rounds."]),
  ("Avoid the 5 beginner mistakes", "19:37–20:57", [
    "Never animate the video's width or height directly, and never call video.play() in a script.",
    "Check timeline length matches source length, or you get frozen, choppy frames.",
    "Every clip needs class=\"clip\". Go easy on backdrop-filter blur; it's expensive.",
    "💡 You don't need to remember these: paste the Guardrails prompt and Claude checks them."]),
 ],
 prompts=[
  ("Install (Claude Code)", "Set this folder up for HyperFrames. Check I have Node.js 22.19 or newer and FFmpeg; install them if missing. Install the core skills with `npx skills add heygen-com/hyperframes`. Run `npx hyperframes doctor` and fix anything it flags. Explain each step in one line."),
  ("First video", "Using /hyperframes, make a 10-second vertical (1080×1920) intro for [BUSINESS NAME] using their website [URL]. Use their logo and colours. Show me the preview, then wait for my notes before rendering. Tell me the project folder."),
  ("Guardrails (once per project)", "Before every render: never animate the video's width or height, never call video.play(), check every clip's timeline duration matches its source, make sure every clip has class=\"clip\", avoid backdrop-filter blur unless I ask. Lint and validate, do a draft render, check frames from every scene, then render with 3 workers."),
  ("Chat connector", "Make a 15-second vertical intro video for [BUSINESS NAME]: dark background, their name animates in, then the line '[OFFER LINE]', ending on their phone number. Keep the composition ID so we can revise it."),
 ],
 deeper=[("📘 Official quickstart (all three ways)", V["quick"]), ("⬇️ HyperFrames Studio app download", V["studio_dl"]),
         ("🔌 The Claude chat connector", V["connector"]), ("🧰 Starter workspace: Herk Edit Kit", L["kit"])],
 sell=["🏷️ Clip type: Offer/CTA Clip and Behind-the-Brand (logo intro, branded opener).",
       "🏪 Buyers: US local businesses with a logo and a website but no video.",
       "💬 \"I'll turn your website into a 10-second branded intro you can put at the start of every Reel.\""],
 task=["Install with one of the three ways.", "Make the 10-second intro for any local business with the First video prompt.", "Post the MP4 with which way you used and how long it took."],
 pdf_title="Install HyperFrames")

add(course="01 Meet Your AI Editing Team", no=4, slug="01-4-teach-your-style", build="Adapt",
 title="Teach the AI Your Style (Turn a Video You Love Into a Skill)", top=YT["nate_opus"], spp=3, ppp=3,
 sixty=["❤️ You don't need editing words. Find one video whose style you love and hand it to Claude.",
        "🔬 Claude works out why it works, then writes that into a skill: a reusable style file.",
        "🔁 After every use, say what you liked and didn't, and update the skill."],
 steps=[
  ("Pick the reference video", "4:24–5:31", [
    "One finished video (5–60 s) in the exact style you want to sell. Nate used a showreel he saw on X.",
    "Save it as an MP4 in your project, e.g. references/style-ref.mp4 (your own work or a client's ad).",
    "Can't describe the style? Describe the feeling you want it to create.",
    "⚠️ Mistake: a reference that mixes three styles. One clear style per skill."]),
  ("Ask why it's good", "5:24–5:39", [
    "Paste the Analyse prompt: pacing, type, colours, transitions, sound, layout.",
    "Read the breakdown and correct anything wrong before it becomes a skill.",
    "Ask for numbers: scene length in seconds, font sizes, hex colours.",
    "⚠️ Mistake: skipping straight to 'make a skill'. Misreadings get baked into every video."]),
  ("Turn it into a skill", "5:39–6:28", [
    "Say 'turn that into a skill'. Nate's became motion-showreel, saved in his skills folder.",
    "Give it a clear name and one line on when to use it.",
    "Check the file: .claude/skills/<name>/SKILL.md (or Customize › Skills in the Claude app).",
    "⚠️ Mistake: one giant 'my style' skill. Make one skill per format: reel, ad, course video."]),
  ("Use it on new footage", "5:48–6:58", [
    "'Use the [skill] skill to make a showreel about [topic].' Ask for B-roll, images and assets.",
    "The agent can grab screenshots, generate images, turn them into clips and assemble it all.",
    "Compare the result side by side with your reference.",
    "⚠️ Mistake: expecting a perfect match first time. This is version 1 of your style."]),
  ("Feed back into the skill", "17:42–18:14", [
    "After each render: 'I liked X, didn't like Y. Update the skill and run it again.'",
    "Nate's rule: if you ever repeat yourself, put it in the skill.",
    "After 3–5 rounds it should give client-ready work first try.",
    "⚠️ Mistake: fixing in chat but not saving to the skill. Next week you'll type it again."]),
  ("Use the 5-step frame", "16:12–19:01", [
    "Transcribe → Cut mistakes and dead space → Plan the beats.",
    "Use skills → Let the agent verify its own render before you see it.",
    "ElevenLabs transcription is faster and pay-per-use; Whisper is free but slower.",
    "⚠️ Mistake: skipping the transcript. Graphics then land at random moments, not on the word."]),
 ],
 prompts=[
  ("Analyse", "Analyse the video at references/style-ref.mp4. I love this style and want to reproduce it. Break down exactly why it works: pacing (average scene length in seconds), typography (fonts, sizes, how text enters and exits), colour palette (hex), layout (face position, text position, 9:16 safe margins), transitions, camera moves, sound and music sync. Use numbers. Don't build anything yet."),
  ("Make the skill", "Turn that analysis into a reusable skill called [style-name]. Include: when to use it (one line), the design rules with exact numbers, a scene structure, a checklist to verify each render, and a 'don't do' list. Save it in this project's skills folder and show me the file."),
  ("Use it", "Use the [style-name] skill to edit [new-clip.mp4]. Transcribe it first with word-level timestamps, cut mistakes and dead space, plan the beats and show me the plan before building. Check frames from every scene against the skill's checklist before you show me."),
  ("Improve it", "In this version I liked [X] and didn't like [Y]. Update the [style-name] skill so it always does [X] and never does [Y], then render again."),
 ],
 deeper=[("🧰 Herk Edit Kit (15 free editing skills)", L["kit"]), ("🎨 HyperFrames style-sampling skills", L["hf_repo"]), ("🎥 Nate's full Claude + HyperFrames walkthrough", YT["nate_destroyed"][2])],
 sell=["🏷️ Makes all 8 clip types consistent; best for Review Reel and Process Clip series.",
       "🏪 Buyers: restaurants, med spas, fitness studios that want one recognisable look.",
       "💬 \"Show me one video you wish was yours. I'll build your brand's version of that style and use it on every clip.\""],
 task=["Build your first style skill with the Analyse + Make the skill prompts.", "Use it on one of your own clips.", "Post reference and result side by side, plus one line you added to the skill."],
 pdf_title="Teach the AI Your Style")

add(course="01 Meet Your AI Editing Team", no=5, slug="01-5-what-skills-are", build="Adapt",
 title="What Skills Are (Your AI's Playbooks)", top=YT["greg"], spp=3, ppp=3,
 sixty=["📓 A skill is a playbook Claude opens when the job matches: a folder with a SKILL.md file.",
        "👷 Think of each skill as a specialist who already knows how you work.",
        "🎬 One skill per edit style or clip type keeps every client video consistent."],
 steps=[
  ("Know what a skill is", "0:00–0:40", [
    "A folder with SKILL.md. Two required fields: name (max 64 characters) and description (max 200).",
    "The description is how Claude decides when to use it, so it's the most important line.",
    "Built-in skills (Excel, Word, PowerPoint, PDF) run automatically when file creation is on.",
    "⚠️ Mistake: 'helps with videos'. Write what it does + when: 'Edits 20–40 s dental talking clips into 9:16 trust reels.'"]),
  ("Skills vs Projects", "6:34–7:49", [
    "A Project fits work with a start and an end (Greg's example: a Christmas campaign).",
    "A skill fits work you repeat: your editing style, caption rules, delivery checklist.",
    "Skills keep context the same in every chat.",
    "⚠️ Mistake: pasting your rules into every new chat. Typed it twice? It belongs in a skill."]),
  ("Plan your skills first", "5:40–6:04", [
    "Greg's tip: tell Claude what your business does and ask which 10 skills to create.",
    "Good first skills: caption style, one per clip type, client brand kits, delivery checklist.",
    "One workflow per skill.",
    "⚠️ Mistake: one mega-skill for your whole agency. It loads at the wrong times."]),
  ("Create one with Claude", "1:21–6:34", [
    "Ask Claude to use its skill-creator skill, then brief it like an employee.",
    "Answer its scoping questions concretely: what you make, how you share material, what good looks like.",
    "It builds SKILL.md plus reference files (Greg's had frameworks and guidelines files).",
    "⚠️ Mistake: 'all of the above' to every question. Give real examples and numbers."]),
  ("Review what it built", "7:49–10:34", [
    "Read SKILL.md top to bottom before installing.",
    "Check: when to use it, an output template, specific rules with numbers.",
    "Edit in plain words: 'Add: captions never cover the face; max 5 words per line.'",
    "⚠️ Mistake: installing without reading. A wrong rule repeats in every video."]),
 ],
 prompts=[
  ("Plan your skill set", "I'm an AI video editor making short vertical videos for US local businesses (dental offices, restaurants, med spas) with Claude and HyperFrames. What 10 skills should I create? For each: a name, the one-line description Claude would use to decide when to load it, and what goes inside."),
  ("Create a skill together", "Use the skill-creator skill to help me build a new skill. The skill: [turns a raw 20–40 second talking-head clip from a dental office into a captioned 9:16 FAQ/Trust reel]. Ask your scoping questions one at a time. Show me the full SKILL.md before packaging it."),
  ("Starter SKILL.md", "name: dental-trust-reel / description: Edit a 20–40 s talking-head clip from a dental office into a captioned 9:16 FAQ/Trust reel. Rules: 1080×1920, 30 fps; face in the lower 60%; captions max 5 words per line, never over the face; 2-second hook card; soft tap sounds, no cinematic hits; end card with practice name, phone, 'Book your visit'."),
 ],
 deeper=[("📘 How to create custom skills (Anthropic)", V["sk_create"]), ("📘 Use skills in Claude (Anthropic)", V["sk_use"]), ("🧰 Real editing skills to study: Herk Edit Kit", L["kit"])],
 sell=["🏷️ All 8 clip types: skills deliver the same quality on clip #50 as clip #1.",
       "🏪 Buyers: owners burned by inconsistent freelancers.",
       "💬 \"Your brand rules are written into my system once. Every video follows them.\""],
 task=["Run the Plan prompt and pick your first skill.", "Create it with the skill-creator prompt and read the SKILL.md.", "Post its name and description line in the thread."],
 pdf_title="What Skills Are")

add(course="01 Meet Your AI Editing Team", no=6, slug="01-6-install-skills", build="Adapt",
 title="Install Skills: Upload, Turn On, Test", top=YT["greg"], spp=3, ppp=3,
 sixty=["🔛 Switch on file creation once, then add skills in Customize › Skills (or the new Plugins page).",
        "📦 A skill you upload is a ZIP of the skill folder.",
        "🧪 Test it on a real job, read the result, improve the skill. That loop is where the value is."],
 steps=[
  ("Switch skills on (once)", None, [
    "Free, Pro, Max, Ultra: Settings › Capabilities → turn on Code execution and file creation ('Create and edit files').",
    "Team/Enterprise: an owner checks Organization settings › Plugins & skills › Policy.",
    "Open Customize › Skills to see and toggle the built-in skills.",
    "⚠️ Mistake: looking for the old 'Skills preview' toggle from the video. It's gone."]),
  ("Package your skill", None, [
    "Your skill is a folder with SKILL.md inside, plus any reference files.",
    "Zip the folder itself (Mac: right-click › Compress).",
    "If Claude built it in chat, use its 'Copy to your skills' button if you see it (10:51–11:22).",
    "⚠️ Mistake: zipping loose files, or a SKILL.md with no name/description header."]),
  ("Upload it", "10:34–11:28", [
    "New layout: Plugins in the sidebar → Add → Upload plugin → choose the ZIP.",
    "Older layout: Customize › Skills → + → Create skill → Upload a skill.",
    "Mac (Pro, Max, Ultra, Team): Customize › Skills › Add › Record your screen, and Claude proposes a skill.",
    "⚠️ Mistake: two copies of the same skill under different names. Claude may load the old one."]),
  ("Test it on a real job", "11:28–16:14", [
    "Start a new chat so nothing from the build chat leaks in.",
    "Name the skill in your first message, then give real material.",
    "Judge the output against the skill's own template. Greg's scored an app's copy 3/10 with before/after rewrites.",
    "⚠️ Mistake: testing in the build chat. You can't tell if the skill or the history did the work."]),
  ("Improve it over time", "16:14–18:49", [
    "Greg cites a 10-step loop: problem → where Claude fails → research → principles → draft → critique → iterate → test → finalise.",
    "Aim: Claude thinks like an expert and produces finished output, not notes.",
    "After each real use: 'update the skill with what I liked and didn't'.",
    "⚠️ Mistake: editing your local copy and not re-uploading it."]),
  ("Use the same skills in Claude Code", "18:49–19:15", [
    "Skills in your Claude account also load in Claude Code when you sign in with the same account.",
    "They sync when a session starts, then about every 10 minutes (one-way).",
    "So the style skill you test in chat is the one your HyperFrames edits use.",
    "⚠️ Mistake: expecting a change to show instantly in an open session. Start a new one."]),
 ],
 prompts=[
  ("Test (new chat)", "Use the [skill-name] skill on this. [Attach the clip or paste the material.] Before you start, tell me in one line which skill and which reference files you're loading."),
  ("Self-critique", "Review the output you just gave against the [skill-name] skill's own checklist. List every rule you followed and every rule you broke, then fix the broken ones."),
  ("Improve", "Based on this test: I liked [X], I didn't like [Y], and it missed [Z]. Rewrite the [skill-name] SKILL.md so it always does X, never does Y, and covers Z. Keep it under 500 lines. Give me the updated folder as a ZIP to re-upload."),
  ("Audit my skills", "List every skill you can see in my account with its description. Flag any two whose descriptions overlap so you might pick the wrong one, and suggest sharper descriptions."),
 ],
 deeper=[("📘 Use skills in Claude (enable, upload, share, Claude Code)", V["sk_use"]), ("📘 How to create custom skills", V["sk_create"]), ("🧰 HyperFrames' own installable skills", L["hf_repo"])],
 sell=["🏷️ All 8 clip types, delivered faster.",
       "🏪 Buyers: monthly-plan clients who expect 8–12 clips a month.",
       "💬 \"Every clip goes through the same tested checklist. You never send a correction twice.\""],
 task=["Upload the skill you made in lesson 5.", "Test it in a new chat on one real clip.", "Post before/after: first output, the line you added, second output."],
 pdf_title="Install Skills")

C2 = "02 7-Day Ad Challenge"
add(course=C2, no=0, slug="02-0-day0-mission", build="Reuse",
 title="Day 0: Your Mission (One Real Local Business)", top=(OURS, "Clone Any Reel: Start Here, Your Challenge Mission", car("mission")), spp=2, ppp=3,
 sixty=["🎯 In 7 days you'll make one ad for one real local business by cloning an ad that already works.",
        "🧠 You copy the structure of a proven ad, then swap in the business's offer, footage and voice.",
        "🏁 Day 7 ends with a premium ad, two hook versions and a portfolio piece for that exact business."],
 steps=[
  ("Set up your AI team (once)", None, [
    "Builder: Claude inside HyperFrames. It plans and builds every version.",
    "Quality Checker: a critic in GrokBot that only scores and gives 3 fixes, never builds.",
    "Coordinator: a Claude Project that keeps your Notion board (goal, decisions, versions, scores).",
    "⚠️ Mistake: one long chat for everything. Split builder and checker so the critic stays honest."]),
  ("Pick ONE real local business", None, [
    "Google Maps: search a niche + a US city, e.g. 'cosmetic dentist Austin TX'.",
    "Good target (our rule of thumb): 4.5★+, 50+ reviews, and no Reels in the last 30 days.",
    "Save name, city, website, Instagram, phone, main service and 3 review quotes word for word.",
    "⚠️ Mistake: a big chain with its own video team. Pick an owner-run place."]),
  ("Find ONE proven reference ad", None, [
    "Meta Ad Library: All ads → United States → search the niche. Look for video ads running for weeks (a good sign, not a guarantee).",
    "Or TikTok Creative Center → Top Ads, filter by industry. Savannah Sanchez recommends it for UGC-style ideas (3:03–3:28 in her talk).",
    "Pick 15–45 seconds, vertical 9:16, simple enough to rebuild.",
    "⚠️ Mistake: a celebrity or big-production reference you can't rebuild with AI."]),
  ("Write the mission on your board", None, [
    "Goal: 'A 30 s Instagram ad for [Business] that gets people to [call / book / visit]'.",
    "Add the reference link, the business facts, and empty Versions and Scores sections.",
    "Rules: one goal per step · draft before any full render · none of the original creator's footage in the final.",
    "⚠️ Mistake: no written goal. Day 4's call to action becomes guesswork."]),
 ],
 prompts=[
  ("Coordinator (first message)", "You are the Coordinator for my 7-Day Ad Challenge. Keep a board with: Goal, Reference ad, Business facts, Decisions, Versions, Scores. When I paste an update, add it to the right section and reply with the board in under 10 lines. Never build or edit video yourself."),
  ("Shortlist businesses", "Here are 5 local businesses with rating, review count, website and Instagram: [paste]. Rank them by how much one great 30-second ad would help them: strong reviews, weak or no recent video, one clear service to promote. One line of reasoning each."),
  ("Check your reference", "Is this ad a good reference to clone for a local [niche] business? Tell me its length, format, number of scenes, what's on screen in the first 3 seconds, the call to action, and what I'd need to replace. Rate how hard it is to rebuild with Claude + HyperFrames from 1 to 5."),
 ],
 deeper=[("🔎 Meta Ad Library", V["adlib"]), ("🎵 TikTok Creative Center, Top Ads", V["ttcc"]), ("🎥 Savannah Sanchez: where she finds hook ideas", V["sav"])],
 sell=["🏷️ Clip type: Offer/CTA Clip, with a Review Reel from their real reviews as a bonus later.",
       "🏪 Buyer: the exact business you pick. This is a free sample for a real prospect.",
       "💬 Day 7 pitch: \"I made this ad for you on a format already running in your industry. Want two more versions to test?\""],
 task=["Post the business (name, city, niche), the reference ad link and one line on why you picked it."],
 pdf_title="Your Mission")

add(course=C2, no=1, slug="02-1-day1-business-brief", build="New",
 title="Day 1: Write the Business Brief", top=SAV, spp=3, ppp=3,
 sixty=["📝 A one-page brief for your business: who they serve, the one offer, proof, and the action you want.",
        "🪝 Then 10 hooks for the first 3 seconds, using formats working in real ad accounts right now.",
        "🗂️ Every later day pulls from this brief, so the ad never drifts off-message."],
 steps=[
  ("Gather the raw facts", None, [
    "Website: services, prices if shown, location, hours, how to book.",
    "Google Maps: 3–5 review quotes word for word, plus what people praise most.",
    "Instagram: colours, logo, and whether the owner appears on camera.",
    "⚠️ Mistake: writing from imagination. Every claim must come from their site or real reviews."]),
  ("Write the brief with Claude", None, [
    "Paste the facts into the Brief prompt.",
    "Make Claude pick ONE offer and ONE action. One ad, one job.",
    "Name the buyer precisely, e.g. 'adults 35–60 who've put off fixing a missing tooth'.",
    "⚠️ Mistake: listing every service. It gives the viewer no reason to act."]),
  ("Steal hook formats, not words", "7:27–17:45", [
    "Yapper (8:00): talking to camera; Savannah calls these rebranded UGC and very popular now.",
    "Self-skit (9:48), text exchange (13:40), 'As I've gotten older…' (14:46), car chats (16:06), which she says perform very well.",
    "Translate each to your business, e.g. a car chat on 'the drive home after my first med-spa visit'.",
    "⚠️ Mistake: opening straight into a testimonial. She warns against it (13:25)."]),
  ("Write 10 hooks, keep a hook bank", "5:01–7:27", [
    "10 hooks across 5+ formats, each with on-screen text and the first visual.",
    "Savannah keeps every tested hook in a database, plus a shorter list of winners.",
    "Keep on-screen hooks under ~8 words so they read in under 2 seconds.",
    "⚠️ Mistake: generic AI hooks. She sees many ads looking the same from the same ChatGPT scripts (22:16)."]),
  ("Plan the test now", "18:05–21:06", [
    "Her framework for brands under $100k/month: 2 ad ideas × 2 written hooks × 2 visual hooks a week.",
    "Buyer test: a broad opener vs one that calls out a specific buyer or benefit.",
    "Mark your best pair on the board: one broad, one specific. You build both on Day 5.",
    "⚠️ Mistake: only one version. She says don't limit a promising concept to one (19:21)."]),
 ],
 prompts=[
  ("Brief", "Write a one-page ad brief for a 30-second vertical Instagram ad for this local business. Use only my facts; write MISSING if something is missing. Facts: [paste]. Reviews (verbatim): [paste]. Format: 1 Business + city 2 The ONE offer 3 The ONE action 4 Primary buyer 5 Their biggest fear, in customer words 6 Three proof points 7 Brand look 8 Claims to avoid."),
  ("Hooks", "Using the brief, write 10 hooks for the first 3 seconds. Use at least 5 formats: yapper, 'OMG what is that' discovery, self-skit, text exchange, 'As I've gotten older, I've realized…', car chat, text effect, before/after. For each: format · on-screen text (max 8 words) · what we see · first spoken line. Use review phrases. Mark 1 broad and 1 specific hook as the best pair."),
  ("Hook bank row", "Date · Business · Hook text · Format · Visual · Reference link · Result (fill in after posting)"),
 ],
 deeper=[("🎥 Evan Lee: the 3 jobs of a hook (Day 5)", V["evan"]), ("🎵 TikTok Creative Center, Top Ads", V["ttcc"]), ("🔎 Meta Ad Library: what competitors run", V["adlib"])],
 sell=["🏷️ Clip type: Offer/CTA; the brief also feeds FAQ/Trust and Myth-Buster clips.",
       "🏪 Buyer: your Day 0 business.",
       "💬 \"I read all your reviews. Your customers keep saying '[quote]'. I built an ad around that exact phrase.\""],
 task=["Post your brief's offer, action and buyer.", "Post your broad hook and your specific hook."],
 pdf_title="The Business Brief")

add(course=C2, no=2, slug="02-2-day2-clone-proven-ad", build="Reuse",
 title="Day 2: Clone a Proven Ad", top=(OURS, "Clone Any Reel: Watch, Step 1 Clone the Structure", car("w1")), spp=3, ppp=3,
 sixty=["🦴 Today is structure only: same scenes, same timing, same words as the reference ad.",
        "⌨️ It can be one prompt. In our demo it gave 22 scenes synced to the original voice.",
        "💳 Aim for zero generation credits. Version 1 is bones, not beauty."],
 steps=[
  ("Put the reference in the project", None, [
    "Add your Day 0 reference MP4 to your HyperFrames project.",
    "Start the chat with 'Read my board first' so it knows the goal and rules.",
    "Note the ad's length and scene count on your board.",
    "⚠️ Mistake: a screen-recording with the phone UI visible. Use the cleanest 9:16 copy."]),
  ("Get the breakdown first", None, [
    "Ask for length, format, pace, script with times and every part: backgrounds, props, text, numbers, transitions, sound.",
    "Check 3 random timestamps against the real ad.",
    "Paste the breakdown onto your board.",
    "⚠️ Mistake: skipping it. Scenes go missing later."]),
  ("Build the first 10 seconds", None, [
    "Only 0:00–0:10, scene for scene on the original's cuts, original voice kept for timing.",
    "You can set brand colours and font, but don't redesign layouts.",
    "Watch the draft next to the original.",
    "⚠️ Mistake: going straight to the full ad. If it's slow or breaks, do 10 seconds first."]),
  ("Build the whole ad", None, [
    "One prompt: 'Rebuild this reel scene by scene with the same words and the same timing.'",
    "Graphics can come from the video (temporary stand-ins), the internet, or code.",
    "Ask for a list of everything still borrowed, with times; Day 6 replaces it all. Export 1080×1920.",
    "⚠️ Mistake: the builder redesigns the look. Say 'Same words, same timing. Looks come later.'"]),
  ("Get an honest first score", None, [
    "Send the export to your Quality Checker with the Score prompt.",
    "You want a score out of 10, 3 fixes with scene + second, 1 thing to keep.",
    "Log Version 1 and its score on your board.",
    "⚠️ Mistake: the checker suggests a new script. Today the only goal is the clone."]),
 ],
 prompts=[
  ("One prompt (attach the reference)", "Rebuild this reel scene by scene with the same words and the same timing."),
  ("Breakdown", "Break this reel down before building anything. Give me its length, format and pace, the script with times, and a list of its parts: backgrounds, people and props, text styles, number moments, transitions and sound. Don't build yet."),
  ("First 10 seconds", "Build only the first 10 seconds, scene for scene on the original's cuts, in my brand look: [your colours and font]. Keep the original's voice for timing. Show me a draft."),
  ("Whole ad", "Clone the complete video, every scene on the original's timing. Use graphics from the video itself, from the internet, or drawn in code. Then list everything that's still borrowed from the original."),
  ("Score (Quality Checker)", "Score this out of 10 against the reference. Give 3 fixes with the scene and the second, and 1 thing to keep. Don't suggest a new topic or script: the only goal is to clone the template."),
  ("If scenes drift", "Cut every scene on the original's timing. List each scene with its start and end time."),
 ],
 deeper=[("🎨 HyperFrames clone skills (/reverse-any-video)", L["hf_repo"]), ("📘 HyperFrames quickstart", V["quick"]), ("🧰 Free motion cards: Herk Edit Kit", L["kit"])],
 sell=["🏷️ Clip type: Offer/CTA Clip on a proven ad structure.",
       "🏪 Buyer: your Day 0 business; the structure then works for others in the niche.",
       "💬 \"Not a guess: the structure comes from an ad format already running in your industry.\""],
 task=["Post Version 1 with its score out of 10.", "Add your 'still borrowed' list to your board."],
 pdf_title="Clone a Proven Ad")

add(course=C2, no=3, slug="02-3-day3-compare-fix", build="Reuse",
 title="Day 3: Compare and Fix", top=(OURS, "Clone Any Reel: Watch, Step 2 Compare and Fix", car("w2")), spp=3, ppp=3,
 sixty=["🔍 Put Version 1 next to the reference and find differences frame by frame, not by feel.",
        "✍️ Each fix has four parts: time, what the original shows, what yours shows, one change.",
        "☝️ Three fixes per round, then prove each one. Sending 40 at once broke a beat in our demo."],
 steps=[
  ("Compare", None, [
    "Keep the reference and your export in the same HyperFrames project.",
    "Start a new chat: 'Read my board first'.",
    "Watch both once at normal speed, sound on.",
    "⚠️ Mistake: comparing from memory. Always both videos, same second."]),
  ("Score: pass or fail", None, [
    "Our 10 ad checks: hook text by 0:01 · same scene count · cuts on timing · readable captions · text sizes · transitions · numbers on the word · audio balance · CTA on time · nothing under Instagram's buttons.",
    "Get a second score from your Quality Checker, frame by frame.",
    "Ask for frames, not impressions: a quick look scored our V2 3/11, a frame review 5/11.",
    "⚠️ Mistake: 'make it better'. The AI has to guess what better means."]),
  ("Ask for the list, change nothing", None, [
    "Ten differences, each with time, reference, yours and one fix, ranked.",
    "Keep the line 'Don't change anything yet.'",
    "Save the list to your board.",
    "⚠️ Mistake: applying 40 fixes at once. Ours took 32 minutes and broke a correct counter."]),
  ("Verify each fix", None, [
    "Drag both playheads to the fix's exact second.",
    "Cross out wrong fixes (ours said 'change the 3 to a 2' when the original says 3).",
    "Keep the true ones and pick the top three.",
    "⚠️ Mistake: trusting the AI's list. It can be confidently wrong."]),
  ("Send three, then prove", None, [
    "The Fix prompt includes 'Never paste reference footage': the AI once 'matched' shots by pasting the original.",
    "Original / before / after side by side: closer? YES. Anything else changed? NO. Keep. Otherwise undo.",
    "Undo one thing: 'Put the [element] back. Change nothing else.'",
    "⚠️ Mistake: not asking 'did anything else change?'. That's how the broken counter slipped through."]),
 ],
 prompts=[
  ("A good fix (example)", "At 0:04, the original's bills fill the frame. Mine leave a dark gap on top. Enlarge the fan to fill the frame. Keep the timing."),
  ("The list", "Compare my export with the reference, frame by frame. List ten differences. For each one, give the time, what the reference shows, what mine shows, and one fix. Rank them. Don't change anything yet."),
  ("The fix", "Fix only these three: [paste your three]. Keep all other scenes and timing the same. Rebuild everything. Never paste reference footage. Show me a draft first."),
  ("Second score", "Score this against the ten ad checks, frame by frame: [paste the checks]. Pass or fail each, with the time you checked."),
  ("Undo one thing", "Put the [element] back. Change nothing else."),
 ],
 deeper=[("📐 Meta's Instagram Reels ad specs and safe zone", V["metareels"]), ("🎥 Evan Lee: judge hooks by data", V["evan"]), ("📘 HyperFrames preview and lint loop", V["quick"])],
 sell=["🏷️ Clip type: Offer/CTA Clip.",
       "🏪 Buyers: clients burned by 'almost right' freelancer edits.",
       "💬 \"Every revision is checked frame by frame. You get the change you asked for, and nothing else moves.\""],
 task=["Post 3 moments: original / before / after.", "Post your score before and after the round."],
 pdf_title="Compare and Fix")

add(course=C2, no=4, slug="02-4-day4-offer-cta", build="Reuse",
 title="Day 4: The Offer and the Call to Action", top=(OURS, "Clone Any Reel: Watch, Step 3 Your Ending, Your Voice", car("w3")), spp=3, ppp=4,
 sixty=["📣 The clone's last line still sends people to the creator you copied. Today it becomes your business's offer.",
        "🧮 Fit the slot: a calm voice says about 2.5 words a second (5.5 s ≈ 13 words).",
        "🎙️ Voice only the new line, drop it in where the old line started, change nothing else."],
 steps=[
  ("Find the slot", None, [
    "Find where the last line starts and where the ad ends. Demo: 41.6 s to 47.1 s = 5.5 s.",
    "The old line's start is your start.",
    "No clear line? Start where the last voice starts.",
    "⚠️ Mistake: making the ad longer for a long CTA. Keep the reference's length."]),
  ("Write a line that fits", None, [
    "Words = slot seconds × 2.5. Too long? Cut words, don't speed up the voice.",
    "Three parts: where to go + what it is + what they get, from your Day 1 brief.",
    "Example (13 words): 'Call Bright Smile Dental today. Free implant consult. New patients seen this week.'",
    "⚠️ Mistake: 'Follow for more.' No place, no reason."]),
  ("Voice only what changed", None, [
    "ElevenLabs Text to Speech: pick a voice that matches the reference, paste only the new line.",
    "Make 2–3 takes, keep the one that fits (demo: 5.6 s ✗ · 5.2 s ✓ · 5.9 s ✗).",
    "Place it exactly where the old line started.",
    "⚠️ Mistake: re-voicing the whole ad. Everything else is already timed."]),
  ("Swap the words, keep the world", None, [
    "Stays: background, props, motion, timing. Changes: words, phone screen, number or link.",
    "Read the builder's first line; if it misunderstood, stop it there.",
    "Read the change list before you watch (demo: fixing words had moved the phone).",
    "⚠️ Mistake: watching before reading the change list."]),
  ("Fix in short rounds, check it shipped", None, [
    "One change per message, and name what stays. Short, typo-filled messages worked in the demo.",
    "Expect several builds: the demo took 4 builds (~37 min) for 5.5 seconds.",
    "Before sharing: board saved, share link shows the newest version.",
    "⚠️ Mistake: trusting a tick. The builder ticked 'jitter' but the phone shook too much."]),
 ],
 prompts=[
  ("Plan", "My ending runs from [start] to [end]. Write three call-to-action lines of about [seconds × 2.5] words: where to go, what it is, what they get. Use only this offer and action from my brief: [paste]."),
  ("Swap", "Replace the ending with my own invitation: [line]. Use [voice file], starting where the old line starts. Keep the background, props, motion and timing. Change only the words. Show me a draft first."),
  ("Fix (one per round)", "[What you see]. Change only [one thing]. Keep [what stays]."),
  ("Check", "Score only the ending against the ten ad checks, with one reason each. Then list anything outside the ending you changed."),
 ],
 deeper=[("🎙️ ElevenLabs Text to Speech", V["eleven"]), ("🎥 Savannah Sanchez on scripting for authenticity", V["sav"]), ("📐 Meta Reels specs: keep the bottom 35% clear", V["metareels"])],
 sell=["🏷️ Clip type: Offer/CTA Clip.",
       "🏪 Buyers: businesses with seasonal offers (new-patient special, happy hour, first visit).",
       "💬 \"When your offer changes, I swap just the last 5 seconds. New line, same voice, same ad.\""],
 task=["Post your last 5 seconds, before and after.", "Write your line's word count and slot length."],
 pdf_title="Offer and Call to Action")

add(course=C2, no=5, slug="02-5-day5-two-openings", build="New",
 title="Day 5: Two Openings, Same Ad", top=EVAN, spp=3, ppp=3,
 sixty=["🪝 Build two openings for the same ad: one broad, one specific. Everything after second 3 stays the same.",
        "🧠 A hook has 3 jobs and 3 layers (Evan Lee). Check each opening before you build.",
        "📊 A good hook isn't taste: you'll measure it with Thumbstop and Hold Rate."],
 steps=[
  ("Check the 3 jobs", "13:03–13:59", [
    "Job 1: an emotional reaction, in language that's familiar to the customer.",
    "Job 2: target and disqualify, by calling out who it's for.",
    "Job 3: connect naturally to the story, or it's 'hook slop' (a makeup ad opening with a gunshot).",
    "⚠️ Mistake: a shocking opener with no link to the business. People stop, then leave."]),
  ("Design the 3 layers", "13:59–18:01", [
    "Visual: why would someone stop?",
    "Audio + text: does it reinforce the visual or add what the visual can't say?",
    "Psychological: call out a pain directly, or sell with subtlety?",
    "⚠️ Mistake: on-screen text that repeats what we already see."]),
  ("Write broad vs specific", "18:01–27:07", [
    "Broad speaks to the whole market: 'Hate going to the dentist?'",
    "Specific calls out one buyer: 'Missing a back tooth? Here's what an implant consult looks like.'",
    "Change only the first ~3 seconds: text, first visual, first line.",
    "⚠️ Mistake: changing the body too. Then you can't tell which opening worked."]),
  ("Fit in, then stand out", "47:07–50:40", [
    "First learn the vibe of your buyer's feed, then stand out inside it.",
    "Not every product needs shock: for a vibes purchase, light, setting and hands do the work.",
    "For local businesses, a calm hands-on shot can beat a gimmick.",
    "⚠️ Mistake: a loud ecommerce hook for a premium local service."]),
  ("Know how to judge them", "27:51–31:21", [
    "Spend → Thumbstop (3-second views ÷ impressions) → Hold Rate → outbound CTR → conversion.",
    "Evan: about 80% of your analysis should be on hooks (28:11).",
    "His team starts deciding at around $300 spend per ad (35:02); tiny tests say little.",
    "⚠️ Mistake: picking the winner by gut. A good hook is measurable."]),
 ],
 prompts=[
  ("Hook check", "Here are two openings for the same ad: A [broad] and B [specific]. Score each 1–5 on Evan Lee's 3 jobs of a hook: emotional reaction in the customer's language; targets and disqualifies; connects naturally to the ad. Describe each one's visual, audio/text and psychological layer in one line, and suggest one improvement each."),
  ("Two openings (HyperFrames)", "Duplicate my current version into two. Keep everything after 0:03 exactly the same. Version A: on-screen text '[broad hook]', first visual [describe], first line '[line]'. Version B: on-screen text '[specific hook]', first visual [describe], first line '[line]'. Show me a draft of 0:00–0:05 for each before rendering."),
  ("Feed-fit check", "My buyer is [describe]. Describe what their Instagram feed probably looks like. Then tell me whether opening A or B fits in and stands out better, and why."),
 ],
 deeper=[("🎥 Savannah Sanchez: broad vs specific hook test (19:50)", V["sav"]), ("🔎 Meta Ad Library: how competitors open", V["adlib"]), ("🎵 TikTok Creative Center, Top Ads", V["ttcc"])],
 sell=["🏷️ Clip type: Offer/CTA Clip in two versions (an A/B pack).",
       "🏪 Buyers: owners already boosting posts or running Meta ads.",
       "💬 \"Same ad, two openings. Run both for a week and the numbers tell us where to put the money.\""],
 task=["Post the first 5 seconds of version A and version B.", "Under each, one line: who it calls out."],
 pdf_title="Two Openings")

add(course=C2, no=6, slug="02-6-day6-make-it-real", build="Reuse",
 title="Day 6: Make It Real, Then Post Both", top=(OURS, "Clone Any Reel: Watch, Step 5 Make It Feel Real", car("w5")), spp=3, ppp=3,
 sixty=["🔒 Nothing from the original ad stays: footage, pictures, voice, music. It must be theirs or yours.",
        "📸 Make it feel real with the business's own photos or licensed ones, real textures and one signature transition.",
        "📱 Check every frame against Instagram's buttons, then post both versions so the numbers pick a winner."],
 steps=[
  ("Audit what's still borrowed", None, [
    "Ask for every second that still shows the original's footage, pictures, sound or text. Change nothing yet.",
    "Trust the audit over a guess: our checker guessed ~25 s borrowed; the audit found 18 of 47.",
    "'Make everything editable' switched our own hidden scenes back on (11 clips removed).",
    "⚠️ Mistake: keeping 'close enough' footage. Their footage is their rights."]),
  ("Replace with pieces you own", None, [
    "Best: the business's own photos and video, used with their OK when you pitch. Else free-licence photos or Higgsfield images.",
    "It looks flatter first, then better. Mac: right-click an image → Quick Actions → Remove Background.",
    "Replace the original voice too: your Day 4 voice, or the owner's own.",
    "⚠️ Mistake: words baked into images. Keep every word as editable text."]),
  ("Make it feel real", None, [
    "Kill the digital tells: fake white outlines and hard black shadows.",
    "Show, don't describe: screen-record an effect you like (Mac: Cmd + Shift + 5) and drop it in the chat.",
    "One signature transition at story turns, 0.2 s before the cut to 0.5 s after; re-check every scene under 1 s.",
    "⚠️ Mistake: a transition on every cut. Big moves only where the story turns."]),
  ("Check it like a phone", None, [
    "Ads (Meta's official spec): keep the top 14%, bottom 35% and 6% each side clear of key text. On 1080×1920: ~270 / 670 / 65 px.",
    "Organic posts (our lighter check): top 220 px, right 140 px, bottom 380 px.",
    "Export one frame per scene, lay an Instagram screenshot over it, move what's covered.",
    "⚠️ Mistake: the phone number in the bottom strip. Use Meta's numbers if it might run as an ad."]),
  ("Post both versions", None, [
    "Post A and B as trial reels on your own portfolio account: new reel → tap Trial → Next → Share.",
    "Instagram Help: needs a public account with 200+ followers (professional) or 1,000+ (personal).",
    "Insights arrive within 24 hours: compare views, likes, comments, shares. Never post on the business's account without written OK.",
    "⚠️ Mistake: posting the same file twice. Change only the opening."]),
 ],
 prompts=[
  ("Audit", "Is everything editable now? List every second that still shows the original's footage, pictures, sound or text, with the time and the scene. Don't change anything yet."),
  ("Own it", "Make everything editable. Remove all of the original's footage and switch our own scenes back on, with their captions. Show me a draft."),
  ("Upgrade", "Compare it with the reference and list 20 improvements, most important first. Use the business's own photos in /assets first, then free-licence photos. Check each item against the real frame before you fix it."),
  ("Feel real", "Make every cut-out look like a real photo, not a sticker: add texture, a slightly darker edge and a soft lifted shadow. No white outline, no hard black shadow. Show me one scene as a draft before changing the rest."),
  ("Safe zone (ad)", "Check every scene against Meta's Reels ad safe zone on 1080×1920: keep the top 270 px, bottom 670 px and 65 px each side free of text, logos and the phone number. List what's covered, with the time, and move it."),
  ("Re-check short scenes", "Re-check every scene shorter than 1 second after the new transition. Fix anything covered before it can be read. Show each fix with its before and after time."),
 ],
 deeper=[("📐 Meta Ads Guide: Instagram Reels specs", V["metareels"]), ("🧪 Instagram Help: About trial reels", V["trial"]), ("🖼️ Wikimedia Commons (check each licence)", V["commons"])],
 sell=["🏷️ Clip type: Offer/CTA Clip, A/B tested.",
       "🏪 Buyer: your Day 0 business, now with proof of which opening works better.",
       "💬 \"I tested two openings with real viewers. This one got more views and shares. It's ready to run.\""],
 task=["Post your borrowed list before and after (it should end at zero).", "Post both versions with their 24-hour numbers."],
 pdf_title="Make It Real")

add(course=C2, no=7, slug="02-7-day7-premium-portfolio", build="Reuse",
 title="Day 7: The Premium Pass and Your Portfolio", top=(OURS, "Clone Any Reel: Watch, Step 6 The Premium Pass", car("w6")), spp=3, ppp=4,
 sixty=["✨ Premium is a hundred small decisions: depth, shadows, one colour grade, a prop kit, quiet sound.",
        "🖼️ Ask for a list, see it as a storyboard, then build in checked steps.",
        "💼 Save the look as a skill, package V1 → V7 as a portfolio piece and send it to your business."],
 steps=[
  ("Ask for upgrades, not changes", None, [
    "'Make it premium' makes Claude guess. Ask for 10 upgrades, most impact first, and 'don't change anything yet'.",
    "Our demo's 10 split into look (depth, shadows, texture, print dots, torn headlines) and feel (big moves at turns, grade + light, prop kit, quiet sound, brand ending).",
    "Translate for the business: a prop kit of their real items; a brand ending with logo, phone, offer.",
    "⚠️ Mistake: applying all ten blindly. You'll drop some on purpose."]),
  ("Storyboard before you build", None, [
    "Scene by scene: time, what's on screen, what changes, build order, credit cost.",
    "Reading the plan took 39 seconds; a wrong build takes 6–12 minutes to make and undo.",
    "Order: shadows, depth and grade first; sound last.",
    "⚠️ Mistake: approving a storyboard you skimmed."]),
  ("Build in checked steps", None, [
    "Let Claude group the upgrades (ours: 5 steps in 3 builds) with a preview after each.",
    "Higgsfield for images only; every word stays editable text.",
    "Sound last and quiet: our demo used 51 effects (37 soft paper taps) and no whooshes.",
    "⚠️ Mistake: loud cinematic hits. Quiet ASMR sound feels premium."]),
  ("Pin fixes, rebuild the weakest scene", None, [
    "Pause on the frame and pin a comment on the element: 'Change only this element.'",
    "Name your weakest scene bluntly; in ours it was the CTA, rebuilt beat by beat.",
    "Drop any upgrade that hurts reading (we dropped the loop ending).",
    "⚠️ Mistake: keeping an effect because it looks cool. Reading always wins."]),
  ("Save it as a skill", None, [
    "'Save this version and every technique as a skill, so the next video starts from here.'",
    "To use it in the Claude app too: zip the folder and upload it (lesson 01-6).",
    "Name it for the niche, e.g. dental-offer-ad-premium.",
    "⚠️ Mistake: skipping the save. Next week you rebuild premium from V1."]),
  ("Package and pitch", None, [
    "Export a 10–15 s V1-vs-V7 side-by-side plus the full V7 ad.",
    "Add your Day 6 numbers as one line of proof.",
    "Send the business a short message: a sample made for them, theirs to use, one yes/no question.",
    "⚠️ Mistake: sending a file with no ask."]),
 ],
 prompts=[
  ("Upgrades", "Give me 10 advanced upgrades that would make this video look premium, most impact first, one line each. Don't change anything yet."),
  ("Storyboard", "Show the upgrades as a storyboard, scene by scene: time, what's on screen now, what changes. Add the build order and anything that costs credits. Don't build yet."),
  ("Build", "Go. Build it in that order, in steps. Check each step and show me a preview before the next. Use Higgsfield for images only; keep all words as editable text."),
  ("Save", "Save this version and every technique as a skill, so the next video starts from here."),
  ("Side-by-side", "Make a 9:16 side-by-side: Version 1 left, Version 7 right, same timecode, 12 seconds from the most improved moment. Label them 'Before' and 'After' at the top, inside the safe zone."),
  ("Pitch message", "Write a 70-word message to [owner name] at [business]. I made a 30-second Instagram ad for them as a free sample, built on an ad format already running in their industry, and tested two openings with real viewers ([numbers]). Link: [link]. Friendly, no hype. End with one yes/no question: would they like two more versions for their current offer?"),
 ],
 deeper=[("📘 Use skills in Claude: upload your saved skill", V["sk_use"]), ("🎥 Nate Herk: turn a video you love into a skill", YT["nate_opus"][2]), ("🔎 Meta Ad Library: show the format you used", V["adlib"])],
 sell=["🏷️ Clip type: premium Offer/CTA Clip, with your saved skill as a niche template.",
       "🏪 Buyers: your Day 0 business first, then every similar business in the niche.",
       "💬 \"I made this ad for you as a sample and tested two openings. I can make two more versions for your offer each month.\""],
 task=["Post your V1 vs V7 side-by-side.", "Post your saved skill's name and description.", "Send the pitch and post 'sent ✅'."],
 pdf_title="Premium Pass and Portfolio")

add(course="06 Creator Formula Library", no=0, slug="06-0-read-a-formula", build="New",
 title="How to Read a Creator Formula (Clone the Blueprint, Not the Creator)", top=YT["nate_opus"], spp=3, ppp=3,
 sixty=["🧬 A creator formula is the repeatable recipe behind their videos: hook, structure, pacing, look, sound.",
        "🔍 Read it across several videos, not one viral hit, and write it as a 10-field card.",
        "💰 Every formula ends in who to sell it to: a local niche and a one-line pitch."],
 steps=[
  ("Clone the logic, not the artifact", None, [
    "The artifact is the finished title, thumbnail, script or video. The logic is why it worked (OverseerOS).",
    "Copying scripts, thumbnails, visual identity or an exact format risks trust, copyright and brand problems.",
    "Same psychological structure, new promise. Same retention structure, new argument.",
    "⚠️ Mistake: recreating a creator's signature character, catchphrase or logo."]),
  ("Pick creators with a pattern", None, [
    "Consistent performance and several winners, not one viral video.",
    "Collect 5–10 top and recent videos; Alici checked its graceomalley3 formula across 5.",
    "One folder per creator.",
    "⚠️ Mistake: a formula from one video. You can't tell formula from luck."]),
  ("Break it into parts", None, [
    "Alici's example has 4 parts: clear archetype, story-rich setting, controlled camera pacing, mood-first sound.",
    "Per video: first 3 seconds, scene count and length, text style, camera, transitions, sound, ending.",
    "What repeats in 4 of 5 videos is the formula.",
    "⚠️ Mistake: describing a vibe. Write numbers: 'cut every 1.2 s'."]),
  ("Mark what you can't know", None, [
    "Tools are guesses from the videos; prompts are reverse-engineered approximations (Alici).",
    "Retakes and failed generations aren't visible, so a formula is a planning baseline.",
    "Add 'Not verifiable: tools, prompts, takes' to every card.",
    "⚠️ Mistake: telling people 'this creator uses X tool' as fact."]),
  ("Turn it into a skill", "4:24–6:28", [
    "Nate downloads a video he likes, asks Claude why it works, then says 'turn that into a skill'.",
    "Your formula card becomes the skill's rules and checklist.",
    "Use it, compare with the creator's videos, update the skill.",
    "⚠️ Mistake: a skill that copies the creator's words or assets. Structure only."]),
  ("End with the sale", None, [
    "Match the formula to one local niche where the structure makes sense.",
    "Name which of our 8 clip types it makes.",
    "Write the one-line pitch and a first deliverable: one 20–40 s sample.",
    "⚠️ Mistake: a formula with no buyer. It isn't ready for this library."]),
 ],
 prompts=[
  ("Breakdown (5 videos, one creator)", "Here are 5 videos by [creator]. Don't build anything. For each: first 3 seconds (visual, text, first line), number of scenes and average scene length, text style, camera moves, transitions, sound and music, ending. Then list only the patterns in at least 4 of the 5."),
  ("Formula card", "Using only the repeating patterns, fill this card: 1 Creator/format 2 Audience promise 3 Hook type 4 Structure (beats with times) 5 Pacing (numbers) 6 Visual style 7 Sound 8 Not verifiable 9 Build it (scene list + prompt scaffold) 10 Sell it to (one US local niche, clip type, one-line pitch). Never copy the creator's script, name, face, logo or catchphrases."),
  ("Formula to skill", "Turn this Creator Formula card into a skill called [formula-name]. Include when to use it, the structure and pacing rules with numbers, a render checklist, and a 'never copy' list (script, face, logo, catchphrases, characters)."),
 ],
 deeper=[("🧬 Example formula guide (Alici, graceomalley3)", V["alici"]), ("📺 OverseerOS: clone the logic, not the artifact", V["overseer"]), ("🎨 HyperFrames style-sampling skills", L["hf_repo"])],
 sell=["🏷️ Any of the 8 clip types; each formula card names its own.",
       "🏪 Buyers: owners who see a trend and ask 'can we do one of those?'",
       "💬 \"This format is working right now. I built the same structure for your business, with your offer and your voice.\""],
 task=["Pick one creator with 5+ videos in the same format.", "Fill the 10-field card with the prompts.", "Post your card's audience promise, hook type and 'sell it to'."],
 pdf_title="Read a Creator Formula")

add(course="01 Meet Your AI Editing Team", no=7, slug="01-7-skills-library", build="New",
 title="Skills Library: Free Skill Packs for Your AI Team", top=YT["nate_opus"], spp=3, ppp=3, next="Proof Post: Your First Video",
 sixty=["🧰 You don't have to write every skill yourself. Three free, public skill packs give your AI team a head start.",
        "🎬 HeyGen's HyperFrames skills, Nate Herk's Herk Edit Kit and Anthropic's own skills.",
        "🔁 Install, test on one clip, keep what helps, then make them yours."],
 steps=[
  ("Install the HyperFrames skills", None, [
    "In your project folder: `npx skills add heygen-com/hyperframes`, pick Core Skills (or use the plugin, lesson 2).",
    "Test: 'Use /reverse-any-video on [reference.mp4]. Break it down, don't build yet.'",
    "style-sampling copies a look from a reference; media-use handles your footage and assets.",
    "⚠️ Mistake: installing in one folder and opening Claude Code in another."]),
  ("Add the Herk Edit Kit", "4:20–6:58", [
    "github.com/nateherkai/herk-edit-kit → Use this template, or give the URL to Claude Code to set up.",
    "Read the README and .env.example first: services, API keys and free transcription options.",
    "Try the motion-showreel skill on 10–15 s of your own footage.",
    "⚠️ Mistake: skipping .env.example. Without transcription, graphics can't sync to speech."]),
  ("Study Anthropic's skills", None, [
    "github.com/anthropics/skills: every skill is a folder with SKILL.md; the template folder is a minimal start.",
    "Copy the template when you write your own style or client skill (lesson 5).",
    "The Word, PDF and PowerPoint skills are handy for client reports and proposals.",
    "⚠️ Mistake: uploading a whole repo as one skill. One folder at a time."]),
  ("Test, keep what helps", None, [
    "Run each skill on the same 20–40 s clip so you can compare.",
    "Keep it if it saves a step or improves the result; remove it if Claude picks it at the wrong time.",
    "One line per skill on your board: what it's for, when you'd use it.",
    "⚠️ Mistake: installing everything at once. Overlaps confuse Claude."]),
  ("Make them yours", None, [
    "After each client job: 'Update [skill] with what I liked and didn't' (lesson 4).",
    "Rename copies you change (e.g. dental-showreel) so pack updates don't overwrite them.",
    "To use a skill in the Claude app too, zip its folder and upload it (lesson 6).",
    "⚠️ Mistake: editing someone else's skill in place and losing your changes on update."]),
 ],
 prompts=[
  ("Set up the kit", "Set up the Herk Edit Kit from https://github.com/nateherkai/herk-edit-kit in a new folder called herk-kit. Read its README and .env.example, tell me which keys I need and the free alternatives, install what's needed, and run one example so I know it works."),
  ("Skill tour", "List every skill you can load in this project with a one-line description each. Then tell me which 3 I should use for a 30-second talking-head reel for a local dentist, and why."),
  ("Compare two skills", "Edit [clip.mp4] twice: once with [skill A], once with [skill B]. Same length, same captions. Tell me the 3 biggest differences and which suits a [niche] client better."),
 ],
 deeper=[("🧰 HyperFrames skills folder", "https://github.com/heygen-com/hyperframes/tree/main/skills"), ("🧰 Herk Edit Kit by Nate Herk", L["kit"]), ("📚 Anthropic's skills repo", "https://github.com/anthropics/skills")],
 sell=["🏷️ All 8 clip types, faster from day one.",
       "🏪 Buyers: your first clients, before your own style skills exist.",
       "💬 \"I use a tested editing system, so your first video is consistent from the start.\""],
 task=["Install the HyperFrames skills and one more pack.", "Run two skills on the same clip.", "Post both results and which skill you're keeping."],
 pdf_title="Skills Library")
