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

**240 kitchen levels.** Each kitchen has four areas of ten levels (home, sunset, an away location, the carnival), each with its own twist.

**A living kitchen**
- Flip food at the right moment and serve it in the green zone for a perfect dish.
- The Chaos meter fills as you get busy. Tap it for 15 seconds of Frenzy.
- Trouble: fires, jams, power cuts, empty trays, surprise deliveries, health inspectors, and Gus the food-stealing pigeon.
- Guests have personalities, and each kitchen has a regular with a story.
- Tap a locked station to buy it mid-shift.

**Around it:** secret recipes in the Lab, decorations, staff, daily missions, awards, reputation, the Slice Rush bonus round, and **Belt Rush**, an endless conveyor puzzle.

**My Restaurant:** a tycoon mode on the town map. Place tables and decor, pick floors and walls, hire and train staff with their own traits, set menu prices, choose a supplier, run ads, and open for the day. Guests, staff and your chef walk the floor, and each day ends with a profit report and reviews. It shares coins with the kitchens, and dishes unlocked there can go on your menu. Six stages, from Street Stand to Restaurant Empire.

## Install
Every push to `main` builds an unsigned `CookingJourney.ipa` under **Releases**. Sign it with SideStore, LiveContainer or Feather.
If the repo is public, SideStore can also add `releases/latest/download/source.json` as a source and update by itself.
On a Mac: open `CookingJourney.xcodeproj` and run, or use `./build_ipa.sh`.

## Where things are
- `CookingJourney/www/` – the game (plain JavaScript + canvas; will also run in an Android wrapper)
  - `js/data.js` – food, recipes, levels, prices and upgrades. Tune the game here.
  - `js/kitchen.js` – cooking gameplay. `js/slice.js` – bonus round. `js/belt.js` – Belt Rush. `js/tycoon.js` and `js/tyui.js` – My Restaurant. `js/ui.js` – menus. `js/core.js` – saves and sound.
- `CookingJourney/CookingJourneyApp.swift` – iOS shell: saves, haptics, audio.
- `art/balance.py` – a bot plays all 240 levels and sets the star goals. Run it after changing recipes, prices or levels.
- `art/` – Blender Python scripts that render all artwork. `pip install bpy pillow`, then
  `python food.py OUT/food2; python props.py OUT/props; python people.py OUT/people; python items.py OUT/items; python scenes.py OUT/final; python pack.py OUT ../CookingJourney/www`

Open `CookingJourney/www/index.html` through a local web server to play in a browser. `?demo=2,8` auto-plays kitchen 3, level 9.

Fonts: Baloo 2 and Lilita One (SIL Open Font License).
