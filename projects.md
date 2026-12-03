# Projects

Source of truth for portfolio project pages. Media and download links get filled in as assets are hosted.

---

## Slot Siege

- **Role:** Art director and one of 3 lead engineers — all modelling, texturing, and animating; also combat mechanics, difficulty systems, and cosmetics
- **Engine & tools:** Godot, Maya, Blender, Substance Painter
- **Size:** 1 year · 3 developers · 2 music artists
- **Pitch:** Keep the machine spinning and the walls standing. Gamble your gold for gear and upgrades, fight off hordes, scavenge resources, and try to survive 10 days of RNG-fueled madness with your friends.
- **Links:** https://store.steampowered.com/app/4301510/Slot_Siege/
- **Media:** See Media Folder
- **Status:** Playable demo

### Rough notes

I personally implemented the magical staffs (fire staff, ice staff, life staff). They each spawn a projectlie which is a separate scene and each has their own different velocity, cast cooldown, damage radius, damage value, special effects, etc. I also defined how these values change when the weapons are upgraded. I made the fire staff burn enemies in a specified radius. After burned, they receive extra damage in a few ticks that go off once every second. The ice staff slows enemies in a specified radius and multiplies their walk speed by a fraction. The life staff was my favorite. I made it place a green circle on the ground. It heals players in the circle and saps health from enemies in the circle. The life staff was too overpowered at first, it could destroy even the biggest enemies super fast. So I had to nerf it by making only one circle cast at a time and capping how much life can be sapped. But I nerfed it too much. I had to buff it again later and make two circles allowed out and make the circles heal structures and defenses as well. I didn't know how to implement things like vfx or multiplayer network syncing, so I had AI do most of that and through some iterations, it did a great job.

I can get you a shot gameplay clip to show the staffs in action.

---

## Pikmin Evolution

- **Role:** Sole developer — all models, texturing, and animation; player controller and enemy AI
- **Engine & tools:** Godot, Maya, Blender, Substance Painter
- **Size:** ~4 months (school project) · solo
- **Pitch:** In this large-scale hack-and-slash game, play as a small bulborb and eat as many Pikmin as you can in order to grow, evolve, and unlock more abilities. The bigger you get, the bigger you eat.
- **Links:** Download link to be added
- **Media:** See Media Folder
- **Status:** Playable slice

---

## Mistborn Game

- **Role:** Gameplay programmer — player controller and slash mechanic with hitboxes (WIP)
- **Engine & tools:** Unreal Engine (Blueprints and C++)
- **Size:** 4 months · class of ~20–30 (individual projects; shared models/mechanics allowed)
- **Pitch:** Play as Vin the Mistborn in this small slice of an action platformer game based off of Brandon Sanderson's Mistborn Series
- **Links:** To be added
- **Media:** see Media Folder
- **Status:** In development

### Rough notes

the slash hitbox spawns a box trace for objects and checks for distructible actors (barrels and chests) and other pawns (enemies). If it detects any of these actors it will spawn a damage system. Making the slash feel good involved getting an animation, timing the startup, active frames, and cooldown frames so they feel nice, not too fast, and not sluggish. I also added sound effects and vfx to make the slash more satisfying. I plan to continue to tune and iterate on how the slash feels and make it feel better. Originally I used smash bros frame data for the slash, but that was suprisingly very fast, so I ended up slowing it down to match my animation.

I worked side by side with AI to implement the enemy behavior. We made the base, controller, and attack function in cpp, then we made a behavior tree that makes the enemy wait until it sees the player in its movement volume, then it moves to the player and executes the attack event that we made to attack the player.

at first the slash could only hit one object at a time. this felt odd for how big the slash is. So, I implemented a multiboxtraceforobjects and made an array of hit actors and iterated through it to spawn the damage system for each hit actor but made sure to then add them to a checked actors array to make sure I didn't apply double or more damage to the same actors. I tested this out on the slash first hit and it felt too over powered, so I instead made only the second hit of the slash combo have the multi hit effect so it felt more rewarding to combo into it and it felt like a sweep.

---

## Flappy Bird Copy

- **Role:** Sole developer
- **Engine & tools:** Unity
- **Size:** 1 month · solo
- **Pitch:** Flappy Bird!
- **Links:** To be added
- **Media:** To be added
- **Status:** Playable


## About me

This is about me, choose what you want to include. I'm a student at Brigham Young University in the Computer Science: Animation & Game Design emphasis. I love consuming and creating games in equal ammounts. my consumming helps me be a better creater and my creating helps me notice more of the details of what I consume. My favorite games include Legend of Zelda: Windwaker, Bloodborne, and Pikmin 2. I'm from Maryland, I'm a middle child of 5. When I'm not consuming or creating, I also like cooking, walks, and lifting weights. I love creating games because it feels like I'm sharing a part of myself with other people. I put a portion of my soul into the games that I make and it is a way that I hope to share joy and meaning with others.

email: heath.woodruff5@gmail.com
github: https://github.com/heathcw
linkedin: https://www.linkedin.com/in/heath-woodruff-041608330/