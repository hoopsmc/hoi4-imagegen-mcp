<p align="center">
  <img src="https://raw.githubusercontent.com/hoopsmc/hoi4-imagegen-mcp/main/docs/images/logo.png" width="96" height="96" alt="HOI4 Imagegen">
</p>

<h1 align="center">HOI4 Imagegen</h1>

<p align="center">
  Create <em>Hearts of Iron IV</em> artwork from the command line or through an <a href="https://modelcontextprotocol.io/">MCP</a> server. Imagegen handles file names, dimensions and formats.
</p>

<p align="center">
  <a href="https://hoi4factory.app"><img src="https://hoi4factory.app/img/workshop/cards/website.gif" width="100%" alt="HOI4 Factory website · Tools, downloads and tutorials"></a>
</p>

<p align="center">
  <a href="https://github.com/hoopsmc/hoi4-imagegen-mcp/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/hoopsmc/hoi4-imagegen-mcp?label=Release&logo=github&color=2ea44f"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/hoopsmc/hoi4-imagegen-mcp"></a>
  <a href="https://discord.gg/rAXesGcT2t"><img alt="Discord" src="https://img.shields.io/badge/Discord-Join%20Community-7289da?logo=discord&logoColor=white"></a>
  <a href="https://www.youtube.com/@ChaosRedux"><img alt="YouTube" src="https://img.shields.io/badge/YouTube-Chaos%20Redux-ff0000?logo=youtube&logoColor=white"></a>
  <a href="https://ko-fi.com/hoopsmccann"><img alt="Ko-fi" src="https://img.shields.io/badge/Ko--fi-Support%20the%20Project-ff5e5b?logo=kofi&logoColor=white"></a>
  <a href="https://github.com/hoopsmc/hoi4-imagegen-mcp/issues"><img alt="Issues" src="https://img.shields.io/badge/Bugs%20%26%20Ideas-Issues-24292f?logo=github&logoColor=white"></a>
</p>

<p align="center">
  <a href="#hoi4-factory-tools">Compare tools</a> ·
  <a href="https://hoi4factory.app/wiki/tools/imagegen">Imagegen wiki</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="docs/gallery/big/README.md">Gallery</a> ·
  <a href="#mcp-tool-reference">MCP tools</a> ·
  <a href="#providers-and-the-chatgpt-login">Providers</a> ·
  <a href="#documentation">Documentation</a> ·
  <a href="docs/reference.md">Reference</a> ·
  <a href="docs/rules-and-terms.md">Rules and terms</a>
</p>

In [HOI4 Agentic Setup](#quick-start), select **Install hoi4-imagegen**. Your coding agent can then generate artwork for the mod.

[![HOI4 artwork by family, including focus icons and national spirits](https://hoi4factory.app/img/workshop/gallery-hoi4.gif)](docs/gallery/big/README.md)

## What it does

For each asset request, HOI4 Imagegen plans the job, shows the cost, calls an image provider, fits the result to the exact HOI4 canvas, runs the family's own processing, checks the file, lets a reviewer approve it and installs a real DDS or TGA file with a sprite snippet and a provenance record.

* **Every asset has a family.** The family alone selects the canvas, frames, naming, style references, processing and checks.
* **Measured from the game.** Sizes come from the installed game (HOI4 1.19.5.0, and 1.20.1.0 for the families added in 1.0.0), not from guesses. A focus icon is 100x88, a news picture 397x153, a flag 82x52.
* **Processing cannot be skipped.** Each family has a fixed chain that the tool appends itself.
* **Install is gated.** Validation passed, a review approved this exact file, and nothing changed since. Installation stays inside the mod project and leaves existing files intact.
* **Style from your mod first.** A plan picks style references from your own pinned styles and assets, then the kit's shelf, then vanilla art. A [style pack](docs/reference.md#style-packs) carries a mod's own house style across every family it restyles.

## Examples

Every image below was made by the tool on the ChatGPT login, then processed and validated by it and passed by its check against the game's own art. They are shown on a dark tile, enlarged by whole numbers when small, and are not retouched.

| Focus icon (100x88) | Leader portrait (156x210) | Faction logo (two frames) |
|:---:|:---:|:---:|
| <img src="docs/gallery/focus.webp" alt="Focus icon" width="200"> | <img src="docs/gallery/leader_portrait.webp" alt="Leader portrait" width="156"> | <img src="docs/gallery/faction_logo.webp" alt="Faction logo" width="200"> |

| News event picture (397x153) | Report event card (210x176) | Technology picture (146x54) |
|:---:|:---:|:---:|
| <img src="docs/gallery/news_event.webp" alt="News event picture" width="397"> | <img src="docs/gallery/report_event.webp" alt="Report event card" width="210"> | <img src="docs/gallery/technology.webp" alt="Technology picture" width="292"> |

See many more in the [gallery](docs/gallery/big/README.md): every family beside vanilla references from the game, plus sections in the style of *The New Order* and *The Fire Rises*. It grows as more runs finish. The [documentation](docs/families.md) covers the 52 still families, each with its canvas, the names the game looks up, the processing chain, the checks, an example call and a current example, and the 4 animated sprites.

[![Four sprite animations showing a cog, frame, lamp and chevrons](https://hoi4factory.app/blog/hoi4-imagegen/loop-sprites.jpg)](https://hoi4factory.app/blog/hoi4-imagegen/loop-sprites.mp4)

<p align="center">
  <a href="https://discord.gg/rAXesGcT2t"><img src="https://hoi4factory.app/img/workshop/cards/discord.gif" width="100%" alt="Join the HOI4 Factory Discord"></a>
</p>

## Quick start

1. **Install Imagegen.** Use the desktop version of [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup/releases/latest) 0.9.2 or later. Tick **Install hoi4-imagegen** on the image step. Setup downloads the [latest release](https://github.com/hoopsmc/hoi4-imagegen-mcp/releases/latest) (<!-- latest-release -->v1.0.3<!-- /latest-release -->) for your computer, checks its SHA-256, installs it in your mod and opens the ChatGPT sign-in page. Other backends are under **Use another backend**. To install by hand, download the archive for your platform from the [releases](https://github.com/hoopsmc/hoi4-imagegen-mcp/releases) (Windows, macOS and Linux, `SHA256SUMS` included) and follow the [by-hand steps](docs/reference.md#by-hand) to unpack it and add it to your `PATH`.
2. **Sign in** with your ChatGPT account. This option requires no API key. For a manual installation, open the sign-in page with this command:

   ```sh
   hoi4-imagegen login
   ```

3. **Check the setup** from your mod folder:

   ```sh
   hoi4-imagegen --project-root . doctor
   ```

4. **Connect your agent.** Setup writes this for you. By hand, put it in `.mcp.json` for Claude Code (Codex uses `.codex/config.toml`, see [the reference](docs/reference.md#by-hand)):

   ```json
   {
     "mcpServers": {
       "hoi4_imagegen": {
         "command": "hoi4-imagegen-mcp",
         "args": ["--project-root", "."]
       }
     }
   }
   ```

5. **Ask for an image**, for example "make a 156x210 portrait for the Atlantis focus". Your agent names itself in `made_by` when it generates, and another agent or you approve the picture. The tools are named `hoi4.image_*`. The [how-to](docs/how-to.md) walks through one asset from the plan to the install, and the [recipes](examples/recipes.md) cover sets, flags, report pictures and buildings with a ruined frame.

The binaries are unsigned, so Windows SmartScreen and macOS Gatekeeper may warn. Check a download with `SHA256SUMS`, and releases after 1.0.1 also with `gh attestation verify`, as the [reference](docs/reference.md#install) describes. On macOS, clear the browser's quarantine mark afterwards (`xattr -d com.apple.quarantine hoi4-imagegen hoi4-imagegen-mcp`), or Gatekeeper stops both programs with `killed`. The macOS sign-in storage changed in 0.4.0 (a private file instead of the Keychain) and has not yet been run on a Mac, so if the MCP server asks for the login keychain password there, please [open an issue](https://github.com/hoopsmc/hoi4-imagegen-mcp/issues).

<p align="center">
  <a href="https://www.youtube.com/watch?v=4ko6f-icwDc"><img src="docs/images/imagegen-trailer-thumbnail.png" alt="Watch the HOI4 Imagegen trailer"></a>
</p>

## MCP tool reference

There are 26 tools. Seven plan families by group, and each takes a required `family` whose schema lists only that group's families.

| Tool | What it does |
|---|---|
| `hoi4.image_icon` | 23 icon families: focus, idea spirits, decisions, traits, medals, doctrines, game rules, text icons, equipment modules and more |
| `hoi4.image_picture` | 12 picture families: report and news events, category and operation pictures, technology, achievements, loading screens, and the equipment designer's blueprints, hulls and ship parts |
| `hoi4.image_portrait` | 6 portrait families: leaders, commanders, operatives, scientists, advisor cards, aces |
| `hoi4.image_flag` | The country flag in its three sizes |
| `hoi4.image_unit` | Counters, division emblems, buildings, faction and agency logos |
| `hoi4.image_interface` | Modifier icons, GUI textures, window skin pieces, super events |
| `hoi4.image_animation` | 4 animated sprite families (`frameAnimatedSpriteType`): a pulsing blend glow, blended key frames, a scrolling strip and a turning icon. One base frame is generated and the other frames are derived from it, so they stay consistent |
| `hoi4.image_status`, `hoi4.image_families`, `hoi4.image_references` | Providers and setup, the family catalogue, reference images, style profiles and style packs |
| `hoi4.image_generate`, `hoi4.image_edit` | Run a stored plan, refine a candidate |
| `hoi4.image_process`, `hoi4.image_validate`, `hoi4.image_preview`, `hoi4.image_review` | Processing chain, checks, contact sheet, visual review |
| `hoi4.image_install`, `hoi4.image_ledger`, `hoi4.image_cancel` | The gated install, provenance, cancel and recover |
| `hoi4.image_batch`, `hoi4.image_pick`, `hoi4.image_regenerate` | A batch's manifest for a review page, recording a pick, making a candidate again with a stated reason |
| `hoi4.image_login` | Opens the ChatGPT sign-in in the browser, for an agent or a setup tool |
| `hoi4.image_audit` | A read-only audit of the whole mod: sprite reuse across families, missing textures, undefined sprites, wrong canvas sizes |
| `hoi4.image_set` | Every icon of one focus tree file as one set: one shared style, one asset per distinct sprite, briefs from the focus names |
| `hoi4.image_reskin` | The game's window skin as one set: window tiles, tooltips, buttons, tabs and scrollbars at vanilla's size and frames, installed over vanilla's textures, with a 9-slice and palette check of the set |

Every tool is also on the command line: `hoi4-imagegen call <tool> '<json>'`. The [reference](docs/reference.md#tools) has the full table.

## Providers and the ChatGPT login

| Provider | Needs |
|---|---|
| **ChatGPT login (the default)** | `hoi4-imagegen login` once. Uses your own ChatGPT plan, no API key. OpenAI says Codex sign-in is [included across ChatGPT plans, Free and Go too](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan), and image generation counts toward the plan's usage allowance. Prices are on [chatgpt.com/pricing](https://chatgpt.com/pricing) |
| OpenAI API | `OPENAI_API_KEY` |
| Google Gemini API | `GEMINI_API_KEY` or `GOOGLE_API_KEY` |
| fal | `FAL_KEY` |
| ComfyUI on your computer | `hoi4-imagegen comfy use local`, or an endpoint in the project config |
| ComfyUI on a RunPod Pod (`comfy batch`, verified on real RunPod) | `RUNPOD_API_KEY`. Portraits for a list on one Pod that is terminated at the end. No RunPod account yet? Open one through [a referral link](https://runpod.io/?ref=9t44ghaf). See [the how-to](docs/how-to.md#portraits-for-a-whole-list) |

Once you have signed in, the ChatGPT login is the default provider on your machine. A provider named in a plan, a style profile or the project config wins. Keys come from the environment, or from the credential store where [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup) saved them, and are never written into a project file.

**Which image model.** The ChatGPT sign-in route uses ChatGPT's current image model, and the backend picks it. The OpenAI API route defaults to GPT-Image 2.6 Flare for icons and small sprites and GPT-Image 2.6 Sunburst for edits, larger images, portraits, animations and model references. A model you name always wins.

Before you use the login, know that it calls a ChatGPT backend that OpenAI does not document for other tools, so it can change or be blocked without notice. Heavy use counts against your plan, and the consequences are yours. The route starts at 3 requests at once and 24 per 10 minutes, widens while the server does not ask it to slow down (to at most 8 at once and 60 per 10 minutes), halves on every rate limit and never retries into one. A number above 8 is refused. Every sign-out by the server lowers the number at once by one until you reset it with `hoi4-imagegen reset-concurrency`, and `hoi4-imagegen login` opens no page while you are signed in and only waiting. After a sign-out by the server the MCP server opens the sign-in page once and waits up to an hour for you to finish it (it never types or stores credentials). The risk note is shown as information at sign-in, and signing in accepts it. How the route picks the reasoning effort, how many requests it sends at once and when it slows down are in [docs/chatgpt-login.md](docs/chatgpt-login.md).

## HOI4 Factory tools

| Tool | What it does | How to get it |
| --- | --- | --- |
| [HOI4 Agentic Setup](https://github.com/hoopsmc/HOI4-Mod-Setup) | Prepares a new or existing mod for AI agents, installs the tools and keeps them updated. | [Desktop app](https://hoi4factory.app/downloads) or [browser ZIP export](https://hoi4factory.app/setup/) |
| [Agentic HOI4 Modding](https://github.com/hoopsmc/Agentic-HOI4-Modding) | Teaches a coding agent to plan, build and test a whole mod, with skills, specialist agents, an offline wiki and checks. | [Desktop](https://hoi4factory.app/downloads) or [browser Setup](https://hoi4factory.app/setup/) |
| [HOI4 Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) | Looks up script, finds errors, edits and draws maps, focus trees, technologies, windows and events, and tests mechanics. | [Desktop Setup](https://hoi4factory.app/downloads) |
| [HOI4 Imagegen](https://github.com/hoopsmc/hoi4-imagegen-mcp) | Makes all the art of a mod: icons, portraits, flags, event pictures, unit counters, buildings, interface skins and animated sprites. | [Desktop Setup](https://hoi4factory.app/downloads) |
| [HOI4 Portraits for ComfyUI](https://github.com/hoopsmc/comfyui-hoi4-portraits) | Makes painted leader portraits from photos or descriptions, restores old photos and exports single pictures or whole folders. | [Desktop Setup](https://hoi4factory.app/downloads) with ComfyUI or RunPod |
| [HOI4 Blender Tools](https://github.com/hoopsmc/hoi4-blender-tools) | Opens, edits, checks, previews and exports the game’s 3D models and animations. | [Desktop Setup](https://hoi4factory.app/downloads)’s 3D workflow or separate add-on |
| [HOI4 Live Tools](https://github.com/hoopsmc/HOI4-Live-Tools) | Lets an agent use the running game: test a mod, read the campaign, give orders like a player and play whole campaigns. | [Desktop Setup](https://hoi4factory.app/downloads) on Windows and macOS. Separate Linux reader |
| [HOI4 Script Extender](https://github.com/hoopsmc/hoi4-script-extender) | Gives mods abilities the game’s own script does not have: new moments to react to, map changes, light and weather, camera scenes, windows and rules. | [Downloads and supported platforms](https://github.com/hoopsmc/hoi4-script-extender/releases/latest) |
| [HOI4 Engine Accelerator](https://github.com/hoopsmc/hoi4-engine-accelerator) | Explores a faster game simulation for test campaigns with the same outcome. | Experimental, no release yet |
| [ChaosX Bot](https://github.com/hoopsmc/chaosx-discord-bot) | Answers questions about Chaos Redux and Factory tools in Discord. | Separate Discord bot |

The kit’s art skills call the `hoi4.image_*` tools. Imagegen uses the [Agent Tools](https://github.com/hoopsmc/hoi4-agent-tools) engine to trace sprite references during an audit.

## Documentation

<p align="center">
  <a href="https://docs.hoi4factory.app/hoi4-imagegen/"><img src="https://hoi4factory.app/img/workshop/cards/docs.gif" width="100%" alt="Open the hoi4-imagegen documentation"></a>
</p>

* [How-to](docs/how-to.md): sign in, make a first image, fix problems, make a style pack
* [Family catalogue](docs/families.md): the still families with real examples, and the [animated sprites](docs/families.md#animated-sprites)
* [Reference](docs/reference.md): families, processing chains, names the game looks up, style references, validation, install and project config
* [ChatGPT login](docs/chatgpt-login.md), [rules and terms](docs/rules-and-terms.md), [kit integration](docs/kit-integration.md), [test layers](docs/testing.md), [recipes](examples/recipes.md), [agent skill](skill/hoi4-imagegen/SKILL.md)
* [Gallery](docs/gallery/big/README.md)
* [docs.hoi4factory.app](https://docs.hoi4factory.app): docs for all [HOI4 Factory](https://hoi4factory.app) tools

AI-generated art in a mod: disclosing it is recommended, the ledger records provider, model, date and prompt for every asset, and portraits of real people raise personal-rights questions. Read [rules and terms](docs/rules-and-terms.md).

## Upstream and license

`hoi4-imagegen-mcp` is a Rust rewrite of [Connected-Mate/gptimage](https://github.com/Connected-Mate/gptimage) (MIT). See [UPSTREAM.md](UPSTREAM.md) and [NOTICE](NOTICE). The sprite audit and `.gfx` registration link the shared HOI4 engine of [hoi4-agent-tools](https://github.com/hoopsmc/hoi4-agent-tools) (Apache License 2.0).

MIT. See [LICENSE](LICENSE), [NOTICE](NOTICE) and [UPSTREAM.md](UPSTREAM.md).
