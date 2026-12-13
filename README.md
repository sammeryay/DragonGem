# DragonHearts

A Paper plugin (1.21.2+, and 1.21.7+ for the config menu) with three custom items, a void "Dragon Realm" and the Dragon Wisp.

| Item | What it does | How to get it |
|---|---|---|
| **The Heart of The Dragon** | Right click: it disappears, you get "The Heart becomes a part of you." (purple) and your max health and health become 15 hearts. When you die you drop a fragment, lose one permanent heart, and keep the Heart. | `/dragonhearts give dragon_heart` (only names in `give-restricted-to`, default `Lunar`) |
| **A fragment of something tainted..** | Right click: teleports you to the Dragon Realm (right click again to go back). Talk to the Dragon Wisp there. | Dropped when a Heart of The Dragon holder dies |
| **Heart of the innocent.** | Right click: 12 warden heartbeats getting faster, then a warden roar, then +1 heart (cap 20 hearts). Only works for someone who has the Heart of The Dragon. | Dropped when a Heart of The Dragon holder kills any player |

Commands (permission `dragonhearts.admin`): `/dragonhearts give <item> [player] [amount]`, `wisp <set|clear|list> [player]`, `realm [lock|unlock]`, `config`, `status [player]`, `cooldown reset [player]`, `reload`, `reset [player]`. Everyone can use `trust`, `untrust` and `trusted`.

## Hearts

All health numbers are in **hearts**: 1 heart = 2 health points, and the normal health bar is 10 hearts. The Heart of The Dragon gives 15 hearts, each Heart of the innocent adds 1 heart up to 20, and each death costs a holder 1 heart. Change any of them in `config.yml` or the config menu.

A holder's hearts are saved in two places: on the player and in `plugins/DragonHearts/holders.yml`. On join the plugin restores them, and checks again a few seconds later in case another plugin resets health on join. `/dragonhearts status [player]` shows what is stored, which helps when something looks wrong after a relog. The console also logs a line when a holder is restored.

## Config menu

`/dragonhearts config` opens a dialog menu (needs Paper 1.21.7 or newer) with pages for Hearts, Wisp look, Speech and Realm & access. Pressing Save writes `config.yml` and applies it immediately. Only the names in `give-restricted-to` can open it (empty list = any admin), since that page also edits that list.

Saving from the menu rewrites `config.yml`, so some comments may move.

## The Dragon Gem

`/dh give dragon_gem [player]` gives the gem (same name restriction as the other items). It is **soulbound**: it can't be dropped, put in chests, item frames or armor stands, and it comes back when you respawn. Turn that off with `dragon-gem.soulbound: false`.

| Slot | How to use it | Default name | What it does |
|---|---|---|---|
| Left | Gem in main hand, double left click in the air | Void Breath | A burst of black and purple particles in front of you; players the burst touches take 5 hearts. Nobody behind you is hit. |
| Middle | Gem in offhand, double right click | Devouring Maw | Drags everyone nearby toward you and keeps them from walking away. When someone touches you, you explode for 7 hearts. |
| Right | Gem in main hand, right click | Dread Roar | Warden roar heard by everyone; everyone within 10 blocks takes 4 hearts plus Slowness 3 and Weakness 1 for 12 seconds. |

Passives (while the gem is in your hotbar or offhand): end crystals within 7 blocks beam to you, heal you and mend your armor by 2 every second, you get autocrit only in the End, and the ender dragon's breath can't hurt you (Dragon's Breath immunity, `dragon-gem.passives.dragon-breath-immunity`).

Trusted players are never affected by the abilities: `/dh trust <player>`, `/dh trust remove <player>` (or `/dh untrust <player>`), `/dh trust list`. Everyone has their own list. Abilities show "You have activated <name>" in chat to the holder only, and the action bar shows green **Ready!**, red **Active**, or the blue time left (`9s`, `1m 30s`).

Names, damage, cooldowns, particles and icons are in the `dragon-gem:` section of `config.yml`, or in `/dh config`. The icons for the action bar and tooltip headings are empty text for now (`dragon-gem.icons`); put a font glyph there when you have the icons. `/dh cooldown reset [player]` clears timers for testing.

The gem texture is `resourcepack/assets/dragonhearts/textures/item/dragon_gem.png`. The resource pack needs Minecraft 1.21.4+.

## Dragon Realm lock

`/dragonhearts realm lock` seals the realm: the fragment can no longer be used to enter, and anyone inside is sent back out. `/dragonhearts realm unlock` opens it again. Admins can still go in and out with `/dragonhearts realm`. The state is saved in `config.yml` (`realm.locked`).

## The Dragon Wisp

The Wisp is drawn with particles: a black disc, a white square spiral on it, and a white square in the middle. It turns to face each viewer. The same look is used for the Wisp in the Dragon Realm and for a player who becomes the Wisp.

Whenever the Wisp talks, the words appear above the hotbar as purple to light purple gradient text, one letter at a time.

**Becoming the Wisp:** `/dragonhearts wisp set <player>` hides the player from everyone and replaces them with the particle body. It is saved, so it survives relogs. `/dragonhearts wisp clear <player>` turns them back.

- **Normal chat** from the Wisp is cancelled and shows above *everyone's* hotbar.
- **`/msg`, `/tell`, `/w`, `/whisper` and `/r`** from the Wisp show only above the Wisp's and the target's hotbar.
- Long messages are split into lines, because the action bar does not wrap.
- The Wisp's words are logged to the console as `[Wisp] ...`.

Speed, hold time, size and particle rate are in the `speech:` and `wisp:` sections of `config.yml`.

Everything (items, messages, health numbers, wisp size, realm) is in `plugins/DragonHearts/config.yml`.

## Building on GitHub

1. Create an empty repository on GitHub and push this folder to it:
   ```
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/<you>/<repo>.git
   git push -u origin main
   ```
2. Open the **Actions** tab. The *Build* workflow runs on every push. When it finishes, open the run and download the artifacts:
   - `DragonHearts-plugin` - the plugin `.jar`, put it in your server's `plugins/` folder
   - `DragonHearts-ResourcePack` - the resource pack `.zip`
3. To publish a release with both files attached, push a tag: `git tag v1.0.0 && git push origin v1.0.0`.

Building locally instead: `mvn package` (Java 21), the jar ends up in `target/`.

## Server version

The Paper API version is the `paper.version` property in `pom.xml` (default `1.21.4-R0.1-SNAPSHOT`). Change it to match your server. Tooltip styles need Minecraft 1.21.2 or newer.

## Resource pack (gradient tooltips)

The tooltips only show the purple/black gradient for players who have the pack. Either:

- host `DragonHearts-ResourcePack.zip` somewhere with a direct download link, then fill in `resource-pack.url` and `resource-pack.sha1` in `config.yml` so the plugin sends it on join, or
- set `resource-pack`, `resource-pack-sha1` and `require-resource-pack` in `server.properties`.

Get the SHA-1 with `sha1sum DragonHearts-ResourcePack.zip`. Without the pack the items still work and just use the normal tooltip.

To restyle the tooltips, edit the colours in `tools/make_textures.py` and run it (`pip install pillow`), or edit the PNGs in `resourcepack/` directly. Each style is a 9-slice, so keep the images 16x16.
