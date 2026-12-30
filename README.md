# EuroLeague Manager 2.7

Play it at https://viliusjaz.github.io/euroleague-manager/ or open `index.html` in a browser. It runs offline. Saves live in that browser; use Club > Export save for a file.
Older versions (local folders, not in the repository) are in `v1/` (own saves), `v2/`, `v2.1/`, `v2.2/`, `v2.3/`, `v2.4/` and `v2.5/` (these cannot read a career once this version has saved it).

## Change it
`src/` holds the source: `engine.js` (possessions, tactics), `gel.js` (how players fit), `know.js` (how players learn the system), `world.js` (calendar, season),
`market.js` (European transfers, NBA cap rules), `people.js` (local-player rules, characters, locker room, fans, coach dismissals, college pull, freshness forecast), `life.js` (practice, growth, moods, coaches, sponsors), `college.js` (NCAA, undrafted players, upgrade of older saves), `leagues.js` (all leagues, flags, calendars), `plan.js` (how every club prepares for every opponent), `office.js` (log of moves, retirements, the assistant's checklist), `desk.js` (Today page, moves feed), `ui.js`, `ui2.js`, `rota.js` (rotation screen), `style.css`, `data.json`.
Run `python3 src/build.py` to rebuild `index.html`.

`src/data-build/` has the scripts that produced `data.json` (they need the raw downloads, which are not included).
`src/tests/` has headless season runs for macOS `jsc`.

## What is estimated or invented
- Sponsor fees are assumptions. Sponsors without a public source are fictional local businesses.
- Salaries, contract lengths, payrolls and heights marked "est." had no public figure. About 1,000 deep-bench overalls come from thin data.
- Characters: a published description is used where one exists. Everybody else, real players included, has a character invented for the game (big ego, hot-headed and so on). It says nothing about the real person and is marked "made up".
- Freshmen from the second season on, academy players and owners of smaller clubs are fictional.
- Each NBA team owns its own picks (real past pick trades are not included).
- Portraits are generated shapes in club colours, not likenesses.

## Added in version 2.1
- Australian NBL and Japanese B.League: real squads and season stats (basketball.com.au, bleague.jp, 27 to 29 December 2026), coaches and arenas from Wikipedia. Overalls are calculated on the European scale. Club budgets, salaries, fixtures and some birth dates are estimates.
- 424 real college players with stats from ESPN. Exact birth dates of most are not public, so ages follow their class.
- Lithuanian budgets: Zalgiris, Rytas (BasketNews) and Neptunas (3.3M, club plan in the media) are reported. Nevezis is set to 800K. The others are estimates between 850K and 2.7M. BasketNews' full table is behind a paywall and was not used.
- Import limits in Australia and Japan are simplified to a number of roster places.

## Added in version 2.2
- Two roles per player, local-player rules, big egos and clashes, fan pressure, dismissals during the season, a new-coach lift, a practice planner that follows freshness, and the pull of American college money.
- Local-player rules follow what was published for 2025-26 or 2026-27. Simplified: Israel (sources conflict, 5 foreigners per game with one Israeli on the floor is used), France (at most 5 from outside Europe, reported in the press), Australia and Japan (a number of roster places). The EuroLeague, EuroCup, ABA League and NBA have no such rule.
- 426 players had no nationality in the source data. It was inferred from names and general knowledge and is marked "est." on the player page. Some will be wrong.
- Surplus non-EU players at smaller Spanish clubs are assumed to have a second passport, because the real clubs do comply.
- Larkin and Wilbekin count as Turkish; Tavares, Balcerowski, Sedekerskis and the Kurucs brothers count as trained in Spain (general knowledge, not a registry).
- Eleven players who appeared twice under two spellings were merged.
- College offers, how many leave, how much pressure each city creates and how much a new coach helps are design choices, not measured from real seasons.

## Added in version 2.3
- 28 more leagues, 363 more clubs: Poland, Hungary, Czechia, Belgium-Netherlands, Latvia-Estonia, Croatia, Serbia, Finland, Sweden, Great Britain, Portugal, Georgia, the second divisions of Spain, Italy, Germany and Lithuania, China, Philippines, Taiwan, Indonesia, New Zealand, Africa (BAL), Canada, Puerto Rico, Brazil, Argentina, Uruguay, Mexico. Second divisions of Spain, Italy, Germany and Lithuania have promotion and relegation.
- Sources: public pages of the leagues or their stats provider (Genius Sports, plk.pl, kls.rs, 2basketballbundesliga.de, baloncestoenvivo.feb.es, legapallacanestro.com, hunbasket.hu, nkl.lt, fpb.pt, lnbp.mx, pleagueofficial.com, pba.ph) and Wikipedia.
- Estimates in the new leagues: budgets, salaries, fixtures, season windows, all overalls, limits on foreigners (the exact rules were not checked), and the skill profile of players without published stats. 83 bench players are invented because the club publishes too few names. Coaches are invented where the league page lists none. All of this is marked in the game.
- Not included: Korea, Iceland, Denmark, Romania, Bulgaria, Austria, Slovakia and others, because no usable public data was found or the site does not allow automated reading.
- Every club plans for every opponent: offense, pick and roll defense, matchups, practice days, minutes. Better coaches read opponents better. In tests a plan was worth about 1 point per game. Your next opponent also tries its plans in 120 simulated games.
- Players retire: most announce it between January and April. How likely it is at a given age is a design choice.
- The assistant's checklist: mandatory items stop the calendar, or he settles them himself. Switch on the Today page.
- `src/tests/`: put `tw.js`, a link to `src` and a link to `data.json` in one folder, then run `jsc wo.js` (whole season), `jsc ag.js -- E-ZAL` (checklist), `jsc mig5.js -- 60 E-ZAL` (old saves), `jsc fz.js -- N-OKC` (random play).

## Added in version 2.4
- Before the first season other clubs make no moves: Europe from 28 September, NBA from its roster deadline. You can still sign and buy.
- AI clubs only sign, buy, borrow and trade for players who fit their system and coverage. A player's fit is his percentile among players of his position. Thin squads accept a worse fit. NBA teams can always re-sign their own free agents.
- Overalls rechecked for every team (`data-build/fix_ratings.py`): production this season and last, league strength, minutes. Salary counts for little. NBA players with few games this season are rated on last season. Haliburton (90) is set by hand. Clubs in leagues without published stats keep estimates.
- Starting free agents checked on 30 December 2026 (`data-build/fix_fa.py`): retired players, players at US colleges and players at clubs outside the game are out; duplicates merged.
- Portraits in Squad > Roster.
- `jsc tt.js` measures the simulation, `jsc mvt.js -- new 2` lists the moves of two seasons (`old` needs a copy of the previous source).

## Added in version 2.5
- One overall scale for every league (`data-build/fix_scale.py`). Players who played 120+ minutes in both leagues score about 25% less in the NBA, stars lose the most. Outside the NBA everything above 66 is pulled in: 82 became 76, 75 became 72. The exact amount is a judgement based on 19 comparisons. European wages and club prestige still use the wider range internally.
- Out of the game: Taiwan, Philippines, New Zealand, Indonesia, Basketball Africa League, Uruguay, Puerto Rico, Mexico, German ProA, Georgia (124 clubs). Section 2.3 above describes the game before that. Without ProA nobody is relegated from the German league.
- `jsc sc.js` puts Vezenkov on an NBA team for a season, `jsc ovt.js` follows the scale over three seasons.

## Added in version 2.6
- Learning the system (`know.js`). Every player has his own knowledge of his club's system. A signing starts at about 23 to 38 of 100 (up to about 70 if he knows the system from another club) and improves with practice, minutes, IQ, work ethic, mood and a good coach.
- What he executes = what he understands x how much he believes in it. Skills set a ceiling for every action and coverage: practice above it gives almost nothing, and a player asked for a coverage far beyond his skills costs points on every pick and roll.
- Chemistry scales how much of the rehearsed system shows up in a game. Two players in a feud lower it when both are on the floor.
- The same rules apply to all clubs. Coaches plan with what their first eight can really do.
- Changing the system costs knowledge. The summer washes some of it away.
- Learning speed, starting values and the size of all effects are design choices, not measured from real players. Knowledge at the start of a career is estimated from whether a player was in the same league last season.
- `jsc eff.js` measures the effects in points, `jsc wk.js -- E-ZAL` compares the estimated with the real number of weeks, `jsc kn.js` follows a season.
- Lineups fixed: fit was measured against the average of the five, so a superstar made his team-mates look worse and coaches benched stars. The level now ignores most of a superstar's lead, fit levels off at the extremes and is compared with NBA or European fives, and automatic lineups weigh talent almost three times as much as fit (`jsc cal.js -- N`, `jsc lu2.js -- 0`, `jsc sea3.js -- new`).

## Added in version 2.7
- Contracts (`deals.js`). A club that releases a player keeps paying him until the contract ends, inside its wage limit. When he signs elsewhere it pays only the difference between the two contracts, and you get a message with the room you gained. The same holds for the other European clubs. Agreed terminations: one payment, nothing afterwards.
- A player who demands his release gives up the rest of his contract. Reasons: mood, no minutes, a club below his level, far from home, on the transfer list without a buyer. You can let him go, talk, put him up for sale or refuse.
- NBA: waived players stay as dead money, and the club saves half of what the new club pays above the one-year veteran minimum (set-off).
- For sale: choose one of three prices. Several clubs can bid, each at most once in 45 days.
- Coaches: dismissed coaches are paid with the same rule, unless the contract has a termination clause (three months' wage once). You agree on the clause when you hire; the clauses of the coaches already in the game are invented.
- Level: a step up raises a player's interest and lowers his demand, a step down does the opposite. Age, a bad mood, a bigger role and time without a club soften it.
- Home: players prefer clubs of their own country and leave them less easily, and those clubs pay 5 to 13% more for them. Nobody is blocked from leaving. All sizes here are design choices.
- `jsc cs.js` checks the money rules, `jsc dl.js` follows one club, `jsc dm.js -- E-ZAL` counts the demands, `jsc loc.js -- new` shows how many players stay at home.
