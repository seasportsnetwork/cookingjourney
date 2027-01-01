# Cooking Journey

A time-management cooking game. Start with a burger cart on Main Street and cook your way up to a five-star hotel.

| # | Kitchen | Menu |
|---|---|---|
| 1 | Burger Cart | Burgers, fries, lemonade |
| 2 | Taco Truck | Tacos, churros, limeade |
| 3 | Pasta Trattoria | Pasta, garlic bread, iced tea |
| 4 | Sushi House | Nigiri, tempura, miso soup, green tea |
| 5 | Garden Catering | Steak dinners, cupcakes, punch |
| 6 | Sky Hotel | Pancake brunch, croissants, coffee |

Plays in portrait or landscape; turn the phone to switch.

**Belt Rush** (on the town map) is an endless conveyor puzzle: send food round the belt and clear every order before it jams.

26 different guests, plus VIPs and a food critic.

Each kitchen has 10 levels, 8 upgrades and a Slice Rush bonus round after levels 5 and 10. No ads, no purchases, plays offline.

## Install
Every push to `main` builds an unsigned `CookingJourney.ipa` under **Releases**. Sign it with SideStore, LiveContainer or Feather.
If the repo is public, SideStore can also add `releases/latest/download/source.json` as a source and update by itself.
On a Mac: open `CookingJourney.xcodeproj` and run, or use `./build_ipa.sh`.

## Where things are
- `CookingJourney/www/` – the game (plain JavaScript + canvas; will also run in an Android wrapper)
  - `js/data.js` – food, recipes, levels, prices and upgrades. Tune the game here.
  - `js/kitchen.js` – cooking gameplay. `js/slice.js` – bonus round. `js/belt.js` – Belt Rush. `js/ui.js` – menus. `js/core.js` – saves and sound.
- `CookingJourney/CookingJourneyApp.swift` – iOS shell: saves, haptics, audio.
- `art/` – Blender Python scripts that render all artwork. `pip install bpy pillow`, then
  `python food.py OUT/food2; python props.py OUT/props; python people.py OUT/people; python items.py OUT/items; python scenes.py OUT/final; python pack.py OUT ../CookingJourney/www`

Open `CookingJourney/www/index.html` through a local web server to play in a browser. `?demo=2,8` auto-plays kitchen 3, level 9.

Fonts: Baloo 2 and Lilita One (SIL Open Font License).
