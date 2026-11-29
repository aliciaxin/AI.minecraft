# One-zombie test

Each trial starts with Tester at full health, holding an iron sword, five blocks from one adult zombie.

## Set up

1. Use Minecraft Java Edition 1.21.1 world with commands enabled. The setup changes world rules and builds a room near (0, 200, 0). Each trial clears Tester's inventory.
2. Copy the whole `arena` folder from here into the world's `datapacks` folder.
3. Enter the Overworld as the human operator. Run the following commands chat commands.

   /gamemode spectator
   /tp @s 6.5 203 7 180 25
   /function arena:setup

4. The existing bot expects a server on the same computer at port 60410, which can be either by selecting 'open-to-LAN' and entering that port, or on a dedicated minecraft server by setting `server-port=60410` in server.properties.
5. In a terminal opened in the project folder containing `index.js`, run `node index.js`, and keep terminal open.

## Running a trial

1. In game chat, run `/function arena:start`. This removes the previous trial zombie, resets Tester and spawns a new zombie. Start a 30-second timer at the trial-start message.
2. Record the first outcome you observe. A loss is Tester's death. A win is the trial zombie dying while Tester is alive.  timeout means both are still alive at 30 seconds.

3. WORK IN PROGRESS:A row will be appended to:`results.csv` in the project file.

4. Run `/function arena:start` again. Check that Tester starts on blue with a fresh sword, with one zombie on red. Log the second result.

If Minecraft reports an unknown function, run `/datapack list enabled` 