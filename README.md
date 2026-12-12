# GATE EC Hub (version 2)

A redesigned, game-style version of [GATE EC Hub](https://dinesh28465.github.io/Skilling_Vertical_Website_for_GATE/)
with user accounts, XP, levels, streaks and boss fights. Students sign up, log in, tick off topics across all ten GATE EC subjects, open the resources
the TAs picked for each topic, and plan their weeks up to the exam.

**Live site:** https://varunsai12341.github.io/gate-ec-hub-v2/

## What's on the site

The site opens straight on the subjects and resources. Anyone can browse; logging in adds progress and the game.

| Tab | Guests | Signed in |
| --- | --- | --- |
| Dashboard | n/a | Level, XP, streak, today's mission, syllabus circuit, boss board, badges |
| Subjects | All subjects, chapters, topics and each topic's resources | Same, plus ticking topics and boss HP |
| Planner | Try a week-by-week plan (not saved) | Plan is saved to the account |
| Library | All 579 resources with search and filters | Same, plus a Saved list |
| About | Subject weightage, how the game works, guide authors | Same |
| Log in / Account | Log in, create an account, reset a password | Change password, copy or restore progress, delete account |

Ticking a topic or starring a resource as a guest points to the Log in tab. Press `/` anywhere to search topics and
resources.

## The game layer

Everything is worked out from the topics a person has ticked, so it needs no extra storage and stays in sync across devices.

| Piece | Rule |
| --- | --- |
| XP | 100 XP per study hour of each cleared topic, plus 50 XP for every day with at least one cleared topic |
| Levels | Level L starts at 75 x L x (L - 1) XP, so each level needs 150 x L more. All 400 topics is about level 27 |
| Titles | A new title every level: 1 Wire, 2 Solder Joint, 3 Resistor, 4 Capacitor, 5 Inductor, 6 Diode, 7 Zener Diode, 8 LED, 9 BJT, 10 MOSFET, 11 CMOS Inverter, 12 Logic Gate, 13 Op-amp, 14 Comparator, 15 Flip-flop, 16 Counter, 17 Multiplexer, 18 Oscillator, 19 Active Filter, 20 PLL, 21 ADC, 22 ALU, 23 Microprocessor, 24 Transceiver, 25 SoC, 26 Chip Architect, 27 GATE Ready; beyond that, GATE Legend |
| Streak | Consecutive days with a cleared topic, counting today or yesterday |
| Today's mission | The shortest of the next few unfinished topics in the plan; one topic a day keeps the streak |
| Bosses | Each subject's HP is the share of its topics not yet cleared |
| Badges | 16 badges for topic counts, streaks, a 5-topic day, cleared subjects, setting a plan, saving resources, and studying late or early |

Colours: crimson `#ff1f3d`, cyan `#22d3e6`, chrome-silver gradient headings on black. Fonts: Chakra Petch and Barlow.

## How login works

Accounts use [Firebase](https://firebase.google.com/) (project `gate-ec-hub-332e3`, free Spark plan):

- **Firebase Authentication** (email and password) stores passwords securely and makes each email usable by only one
  account.
- **Cloud Firestore** (region asia-south1, Mumbai) holds two collections:
  - `usernames/{loginId}` claims a login ID for one account. The security rules only allow creating an ID nobody owns yet,
    so the same login ID can't be registered twice.
  - `users/{uid}` holds each person's name, login ID, join date and progress. Only that signed-in person can read or
    change it.
- People log in with their login ID or email, and their progress is the same on every device.
- Passwords need at least 8 characters, a letter and a number, and must not contain the login ID.
- **Forgot password?** emails a reset link from Firebase. The same message shows whether or not the account exists, so
  nobody can use it to test which emails are registered.
- On the Account page people can change their password or permanently delete their account (which frees the email and
  login ID).
- **Copy progress / Restore progress** (Account page): copy saves a text backup of ticked topics, saved resources and the
  plan; pasting it into Restore shows what it contains, then replaces the current progress after confirmation.

The Firebase settings in `index.html` (`FB_CFG`) are public by design; the Firestore security rules are what protect the
data. Manage users, rules and the reset-email template in the
[Firebase console](https://console.firebase.google.com/project/gate-ec-hub-332e3).

## Files

```
index.html               the whole website: layout, styles and code
data.json                subjects, topics and resources the page loads
tools/make_data_json.py  rebuilds data.json from the original project's data files
.nojekyll                tells GitHub Pages to serve the files as they are
```

## Publishing on GitHub Pages

1. Create a new public repository on GitHub.
2. **Add file → Upload files**, drop in everything from this folder (including `tools/`), and commit.
3. Go to **Settings → Pages**. Under *Build and deployment*, choose **Deploy from a branch**, branch **main**,
   folder **/ (root)**, and save.
4. After a minute or two the address appears at the top of that page. Put it in the *Live site* line above.

## Common edits

| To change | Edit this |
| --- | --- |
| Exam date used for the countdown and planner | `index.html`: `exam` in the `window.SITE` block near the bottom |
| Exam dates and result date shown in the footer | `index.html`: the `<footer>` text |
| Link to the guide PDFs | `index.html`: `guideBase` in the `window.SITE` block (points to the original site's PDFs) |
| Colours and fonts | `index.html`: the `:root` variables in the first `<style>` block |
| Firebase project settings | `index.html`: `FB_CFG` near the top of the main script |

Open the file on GitHub, click the **pencil** icon, make the change and **Commit changes**. The site updates in about
a minute.

## Updating the topics and resources

`data.json` is a copy of the original project's content. When the TAs update their guides there, refresh it:

1. Download the original repository: https://github.com/dinesh28465/Skilling_Vertical_Website_for_GATE
2. From this repository's folder, run:

   ```
   python tools/make_data_json.py path/to/Skilling_Vertical_Website_for_GATE/site
   ```

   This writes a new `data.json` into that `site` folder. Copy it here, replacing the old one, and commit.

## Previewing on your own computer

The page loads `data.json`, so open it through a local server, not by double-clicking the file. Login works from
`localhost` because it is an authorised domain in Firebase:

```
python -m http.server 8000
```

Then open http://localhost:8000.

## Credits

Content comes from the original GATE EC Hub. The subject guides were written by the GATE EC TA team; names for each
subject are listed on the home page. Every resource link points to its original source: NPTEL, MIT OCW, YouTube,
publishers and practice sites.

## Disclaimer

Not an official GATE website. Exam dates come from the official GATE 2027 site and can change, so always check
https://gate2027.iitm.ac.in/. Marks and study hours are estimates.
