# Candidates — One Line, No Mercy: Roast Your Codebase

Mission: u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2
Gate: one line, 1–180 chars, single sentence, no second sentence (judge criterion 4).
Judge order: (1) specific mess a dev would recognize; (2) lands the joke — sharp turn / exact detail / unexpected comparison; (3) names a real specific flaw; (4) every word working, no filler; (5) reads cleanly.
Winner rules (8): 2–4 beats target 3; final clause alone is the punch; >=2 concrete specifics (digits/names); strict form fidelity; human stakes in one phrase; 120–180 chars, never under ~100; A/B reframe test; AGENTS.md frame candidate included and screened head-to-head.

## Round 1 — 27 candidates (char counts filled in by script below)

1. utils.py is 4,000 lines long, imports itself, and the only person who understood it quit in 2022, so at 2am I just grep and pray.
2. I put "never rewrite auth.py" in AGENTS.md, my agent removed the line, rewrote auth.py, and locked the whole team out at 2am.
3. The README says run make setup, make setup does not exist, and the 2am fix was me typing commands from a 2021 Slack thread.
4. Our tests are green because 47 of them assert True, and the on-call dev found out during the only outage that mattered.
5. Config lives in six places, none of them agree, and production runs on the .env a contractor committed in 2019.
6. There is a TODO from 2019 that says "fix this before launch", the launch was four years ago, and at 2am I just added another TODO.
7. handleThing() is 900 lines, calls doStuff() twice, and doStuff() calls handleThing(), which is why the 2am stack trace reads like a family reunion.
8. The migration is named final_final_v2, it drops the users table, and nobody rolls it back because the backup is a screenshot.
9. We have 12 ways to log in, 3 of them work, and the one that works needs a password from a sticky note on a monitor in an office we closed.
10. The codebase has 4,000 lines of commented-out code nobody deletes because the last dev who tried took down prod for 6 hours.
11. Our linter is disabled in 214 files, the CI is green because the tests are skipped, and the 2am deploy went out on vibes alone.
12. localhost:3000 is hardcoded in production, the fix is a TODO, and the on-call dev learned it from a customer tweet at 2am.
13. The function is called processData_v2_final, it takes 14 arguments, and 11 of them are booleans named flag1 through flag11.
14. Every error message says "something went wrong", the logs say nothing, and the 2am debug session was me reading tea leaves in a 40,000-line log.
15. The repo has 3 READMEs, all contradict each other, and the one that is right is the one in a branch deleted in 2023.
16. Our database has a table called temp_backup_2021, it holds all the payments, and the only person with the password left the company in 2022.
17. The code reviews are 400 comments deep, all of them say "nit:", and the bug that took down prod at 2am was in the line everyone approved.
18. We pin 47 dependencies, use 3 of them, and the other 44 exist because someone was afraid to run npm uninstall at 2am.
19. The deploy script is a bash file called deploy.sh, it has 800 lines, and step 47 is a sleep 60 with the comment "trust me".
20. The only documentation is a Slack message from 2021 that says "don't touch auth, it works", and auth broke at 2am on a Saturday.
21. Our API returns 200 OK for errors, 500 for success, and the on-call dev diagnosed it by guessing which status code was lying.
22. The global variable is named temp2, it is used in 31 files, and changing it once took down checkout for 4 hours.
23. The codebase has a file called old_old_backup_new.py, it is imported by everything, and nobody knows what it does, including the 2am me who wrote it.
24. We have a test named test_everything, it tests nothing, and it passed the night prod went down for 6 hours.
25. The commit history is 900 messages that say "fix", "fix bug", "fix again", and the one that says "final fix" introduced the bug we are fixing at 2am.
26. The senior dev's last commit message was "it works, don't ask", the code is 2,000 lines of nested ifs, and the 2am fix was me asking anyway.
27. utils.py imports itself, config lives in six files that disagree, and the 2am deploy went out because the CI was green on 47 tests that assert True.

## Char counts (script-verified)

1:129 2:125 3:123 4:119 5:111 6:130 7:147 8:125 9:138 10:124 11:127 12:122 13:123 14:144 15:116 16:140 17:137 18:117 19:123 20:128 21:125 22:112 23:149 24:107 25:149 26:140 27:148

## Tournament (pairwise, winner advances; judged on brief criteria order)

R1: 1v2→2 (AGENTS.md frame fresher than stock "grep and pray"); 3v4→3 ("2021 Slack thread" image beats weak punch); 5v6→6 (TODO loop beats flat ending); 7v8→8 ("backup is a screenshot" out-turns "family reunion"); 9v10→9 ("office we closed" reframe beats consequence punch); 11v12→11 ("vibes alone" + 214 files + skipped tests, denser); 13v14→14 ("tea leaves in a 40,000-line log" comparison beats descriptive ending); 15v16→16 (payments-table stakes beat README loop); 17v18→17 ("nit:" irony sharper); 19v20→19 ("sleep 60, trust me" exact detail); 21v22→21 ("which status code was lying" personification); 23v24→23 (self-deprecation callback); 25v26→25 (commit-history loop tighter); 27 bye.
R2: 2v3→3; 6v8→8; 9v11→11; 14v16→14; 17v19→19; 21v23→23 (author-is-the-mystery reframe); 25v27→25 (#27 crams three flaws, no single punch).
R3: 3v8→8; 11v14→14; 19v23→19; 25 bye.
R4: 8v14→8 (screenshot reframes the safety net itself — bigger turn than tea leaves); 19v25→25 ("final fix" loop reframes the whole history).
FINAL: 8v25→8. Specificity equal-ish (named migration + users table vs commit messages); joke landing: "backup is a screenshot" is the bigger, more surprising turn; #25's punch is a consequence of its own setup. #8 tighter (125 vs 149), no filler.

## Winner v1 (#8) and revision

Winner v1: "The migration is named final_final_v2, it drops the users table, and nobody rolls it back because the backup is a screenshot." (125 chars)
Revision (genuine improvement, re-screened): add explicit 2am human stakes, keep punch word last.
Winner v2 (FINAL): "The migration is named final_final_v2, it drops the users table, and nobody rolls it back at 2am because the backup is a screenshot." (132 chars)

Rule-by-rule pass for v2:
1. Beats = 3 (migration name → drops users table → backup is a screenshot). PASS
2. Final clause alone is the punch: "the backup is a screenshot" reframes everything before it. PASS
3. >=2 specifics: final_final_v2 (name + digit), users table, 2am. PASS
4. Form fidelity: one line, one sentence, 132 chars within 1–180. PASS
5. Human stakes in one phrase: "nobody rolls it back at 2am". PASS
6. Length 132, inside 120–180 target. PASS
7. A/B reframe: observation (dangerous migration) ends with surreal reframe (the backup is a screenshot, i.e. no backup). PASS
8. Frame awareness: AGENTS.md candidate #2 included and screened head-to-head (lost R1-adjacent to #3 in R2). PASS

