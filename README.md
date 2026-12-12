# GATE EC Hub (version 2)

A redesigned, separate version of [GATE EC Hub](https://dinesh28465.github.io/Skilling_Vertical_Website_for_GATE/)
with user accounts. Students sign up, log in, tick off topics across all ten GATE EC subjects, open the resources
the TAs picked for each topic, and plan their weeks up to the exam.

**Live site:** https://varunsai12341.github.io/gate-ec-hub-v2/

## What's on the site

| Part | What it does |
| --- | --- |
| Home page | Subject weightage, what you get after signing in, and the TAs who wrote each guide |
| Sign up / Log in | Create an account with a login ID, email and password, then log in with the login ID or email |
| Dashboard | Days to exam day, topics and hours done, the next topics to study, and progress per subject drawn as a circuit |
| Subjects | Chapters and topics for each subject, with checkboxes, study hours and the linked resources |
| Planner | Packs topics into weeks from your start date, hours per week and subject order, and says whether you finish before exam day |
| Library | All 579 resources, with search, filters by type and subject, and a Saved list |
| Account | Change password, copy your progress as a backup, sign out, delete the account |

Press `/` anywhere after signing in to search topics and resources.

## How login works

- Passwords need at least 8 characters, a letter and a number, and must not contain the login ID.
- Passwords are never stored. The site keeps a salted PBKDF2-SHA256 hash (210,000 rounds) and checks the password
  against it at login.
- After 5 wrong passwords, login for that ID pauses for 60 seconds.
- **Forgot password:** at sign-up, each account gets a one-time recovery key (like `K7QM-2XWD-9RFA-P3HT`), stored only
  as a hash. "Forgot password?" on the login form resets the password using the login ID and that key. Each reset issues
  a new key, and a lost key can be replaced from the Account page while signed in. Without the key, a password can't be
  recovered.
- "Keep me signed in" keeps you logged in for 30 days. Without it, you're signed out when the tab closes.

**Limitation:** accounts and progress are stored in the visitor's own browser (localStorage). An account made on one
browser or device can't log in from another, and clearing browser data removes it. For real accounts that work
everywhere, connect a login service such as Firebase Authentication or Supabase.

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

The page loads `data.json`, so open it through a local server, not by double-clicking the file:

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
