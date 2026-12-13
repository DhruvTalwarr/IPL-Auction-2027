# IPL 2027 Auction Simulator

Room-based IPL auction simulator with an authoritative Node.js server, browser dashboard, and persistent room storage (local JSON or PostgreSQL on Render).

## Run

- Install Node.js 20 or newer.
- Run `npm start` and open http://localhost:3000.
- For friends on your network, share `http://<host-lan-ip>:3000` and the room code. For internet play, deploy behind HTTPS with a public URL.
- Room state is persisted at `data/rooms.json`.

## Deploy for friends on Render Free

The app uses a single Node server and PostgreSQL when `DATABASE_URL` is set. Keep one web-service instance; this version is not designed for horizontal scaling. PostgreSQL preserves room state through free-service sleep/restarts; local development continues to use `data/rooms.json`.

1. Push this folder to a GitHub repository. A private repo is recommended. Include `data/seed.json`; do not commit `.env` or `data/rooms.json`.
2. In Render, create a **PostgreSQL** database on the **Free** plan. Choose a region and note it.
3. Create a **Web Service** from the GitHub repo in that same region. Set build command to `npm install`, start command to `npm start`, and health check path to `/api/health`. Select the **Free** instance type.
4. In the web service's **Environment** settings, add `DATABASE_URL` using the database's **Internal Database URL** (or link the database to the service through Render's environment variable picker). Keep the web service and database in the same region.
5. Deploy. Open the service's `onrender.com` HTTPS URL, create a room, and share the invitation link/code with friends.

Render Free web services sleep after 15 minutes without incoming traffic and can take about a minute to wake. Free Postgres databases expire 30 days after creation, so create it near the start of your play window and export anything you want to keep before it expires. Keep one web instance. See [Render's free-tier limits](https://render.com/docs/free) and [Postgres connection instructions](https://render.com/docs/postgresql-creating-connecting).

Rooms currently stored in your local `data/rooms.json` are not automatically copied to Render. Create fresh rooms on the deployed site unless you explicitly migrate the existing room data.

### When to upgrade the storage architecture

For larger groups or multiple server instances, add a shared realtime transport and coordinate writes across processes before scaling out. The current app synchronizes participants by polling the single server process.

## Included source data

New rooms load the 10 retained squads from the supplied franchise graphics and all 282 player records from `TATA_IPL_2027_Auction_List_3rd_December.pdf`. The PDF's 39 set codes, player ordering, reserve prices (converted from lakh to crore), nationality, playing styles, roles, and 2026 IPL entries are retained. The server generates one shuffled sequence within each set when it creates the room. That sequence is shared by everyone in the room.

Retained names, team assignments, traded markers, and overseas flags are transcribed from the graphics into `data/seed.json`. The graphics do not specify player roles, exact nationalities for overseas players, or retention prices; those fields remain marked as not listed in the source. The supplied purse and open-slot figures seed the franchise balances and capacity. No retention cost is deducted from those remaining purse amounts.

The host can optionally replace the player database from JSON or CSV before the auction begins. JSON player records use `name,nationality,role,battingStyle,bowlingStyle,experience,basePrice,overseas,set,retained,team,traded,retentionPrice`; amounts are in crore. Retained players are excluded from the auction pool.

## Architecture and limitations

The server validates bids and transitions, persists room state (JSON locally or PostgreSQL when `DATABASE_URL` is set), and synchronizes clients through HTTP polling. It uses one authoritative server process rather than Socket.IO; keep one instance unless the realtime transport and shared state handling are upgraded. The default auction mode is Mini; Mega settings are distinct. Maximum squad size is 25 and max overseas count is constrained by the supplied open overseas slots. Minimum squad size is treated as a final completion target.

When the host starts an auction, each franchise not selected by a human is assigned an automatic auction bot. This lets one person start a full ten-franchise auction. Bots bid on the authoritative server, observe the same purse and squad eligibility checks, and may pass depending on roster needs and affordability. The lobby shows which unclaimed franchises will be bot-controlled.
