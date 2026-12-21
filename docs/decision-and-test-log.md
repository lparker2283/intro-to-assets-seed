# Intro to Assets seed: decision and test log

Running log. Newest section last.

## Dec 20, 2026

### Status

| Step | State |
| --- | --- |
| Asset list and seed plan | Done (`seed-manifest.csv`, `docs/seed-plan.md`) |
| Source photos (13) and logos (2, plus badge versions) | Done |
| Finished-asset links (21) | Done and checked: every link loads at the expected size (`FINISHED.md`) |
| Repo | Done: `lparker2283/intro-to-assets-seed`, public |
| Read-only user baseline | Done (below) |
| Seeding the account (`dvkbwmd6l`) | Done (see "Seeding and live run" below) |
| Live run of Courses 1 to 3 | Done as admin and as the read-only user. One step held: no public collection link was created |

### Decisions made while working

| # | Decision | Why |
| --- | --- | --- |
| 1 | Shop name: Thistle & Tail. 2025 logo is a brown serif badge; 2026 logo is a teal rounded tile with a lowercase wordmark | Needed two clearly different logos for the "retired logo still marked Approved" case. Name is invented and not trademark-checked |
| 2 | Photos generated with Cloudinary image generation, on the connected Cloudinary account (`dmj5ft7f8`) | It was the generation tool available; that account is not the seed target. Cost 29 of its 50 image generation credits |
| 3 | First photo used the premium model (7 credits); the rest used the economy setting (1 to 2 credits each) | Premium would have exhausted the credits; economy quality was good enough on inspection |
| 4 | Biscuit's five extra photos were made from the first one as a reference image | Keeps the same dog across the set |
| 5 | Crops, logo overlays, the "Adopt Fisher" text and the soft/sharp banner pair are Cloudinary transformation links, not edited files | The workspace cannot download from Cloudinary, so it could not composite locally. A link uploads straight into the target account by Web Address |
| 6 | The photo files are not in the repo; the repo links to them | Same network limit. Logos are in the repo |
| 7 | Generated assets were moved into one folder, `intro-to-assets-seed`, in `dmj5ft7f8` | They had landed in that account's Home beside unrelated personal assets |
| 8 | Did not create a collection as the read-only user yet | It would use one of the three Free collection slots before seeding |

### Known imperfections in the images

- `puppy-kibble-email-banner`: the 3:1 crop keeps the puppy and loses the bowl.
- `puppy-kibble-social-1x1`: the logo sits over the puppy's paws.
- The paw in both logos is simple; the toes run together at small sizes.

### Test results: read-only user, before any folder is shared

User: Media Library User (`clerk@provisionalmudauthority.com`) in `dvkbwmd6l`, no folder shared yet.

| Check | Result |
| --- | --- |
| Left nav | Assets, Folders, Collections, Moderation, Studio, Portals, Creative Approval. No App Marketplace, Structured Metadata or Transformations |
| Upload button | Absent on Assets and Folders |
| Assets page | "No Assets Met Your Search Criteria". The user sees nothing until a folder or collection is shared with them |
| Folders page | Home only, "This Folder is Empty" |
| Structured Metadata page by direct link | "Access denied. You don't have permission to view this page" |
| Collections page | Shows a "Create New Collection" button. Not clicked; whether it succeeds is untested |

Course implications so far:

- Course 2 tap 3 asks "Do you see an Upload button?" That is the right question: a Media Library User with no edit role sees none.
- A brand-new Media Library User sees an empty library. Course 1's "Open your Media Library" tap should say what to do then: "Nothing here? Ask your admin to share a folder with you."

## Dec 20, 2026: seeding and live run

Admin: Master Admin on `dvkbwmd6l` (Assets Free). Read-only user: Media Library User `clerk@provisionalmudauthority.com`, Viewer on the four pet store folders.

### What is in the account now

| Item | State |
| --- | --- |
| Fields | Approval status (Approved, Needs revision, In review), Product line (Puppy food, Adult dog food, Cat toys, Adoption, Brand), Asset usage (Web hero, Social, Email banner, Logo). Free allowed three fields |
| Backup | Automatic backup on, turned on before any upload |
| Folders | Puppy food (4), Adoption (9), Brand (2), Cat toys (1). Home holds adult-kibble-hero and the three stray files |
| Assets | 20 seeded, names, tags and fields match `seed-manifest.csv` except where noted below |
| puppy-kibble-hero | Uploaded with the 2025 logo at 3:03 pm, replaced with the 2026 logo at 3:19 pm. Version History shows both |
| adoption-banner | Seeded soft, then replaced with the sharper file during the Course 2 test. It is now the sharp one |
| Collections | Biscuit adoption set (6), New year promo (9), plus one test collection made by the read-only user. All three Free slots are used |
| Sharing | The four folders are shared with the read-only user as Viewer. No public link exists |

New year promo holds: puppy-kibble-hero, puppy-kibble-hero-alt, puppy-kibble-social-1x1, puppy-kibble-email-banner, adult-kibble-hero, cat-toy-hero, adoption-banner, adopt-fisher-social, store-logo-2026. The plan said nine without naming them, so this list is my choice.

### Decisions made while seeding

| # | Decision | Why |
| --- | --- | --- |
| 9 | Seven Adoption assets keep a public ID with a random suffix (for example `P7-adoption-banner_ufhq53`); only the display name was corrected | Rename in the Media Library changes the display name only. Learners see display names. Fixing the public ID means delete and re-upload, which I did not do without asking |
| 10 | Stray tags were removed after upload | My mistake in the upload automation, plus a real widget behaviour (see finding F3). First search test was contaminated by them and was rerun clean |
| 11 | biscuit-adoption-square is In review, not Approved as the manifest said | Save Asset > New Asset copies the original's tags and fields, and the original is In review. I left what the product produced |
| 12 | Created one collection as the read-only user, "Viewer test set (Claude, safe to delete)" | It was the only way to learn whether a Viewer can create one. It uses the third Free slot until deleted |
| 13 | No public collection link created | Publishing needs your yes |
| 14 | Did not click the Studio download button as the read-only user | Downloads to your computer need your yes. The button is present and active |

### Test results

| # | Course | Check | Admin | Read-only user |
| --- | --- | --- | --- | --- |
| T1 | 1 | Search "kibble hero" returns exactly the five kibble heroes | **Fail.** 11 results. Search matches either word, in names, tags and field values. Order: adult-kibble-hero, puppy-kibble-hero, puppy-kibble-hero-alt, puppy-kibble-social-1x1, puppy-kibble-email-banner, kibble-hero-NEW-use-this, kibble_hero_Final_Final_v2, cat-toy-hero, tent-hero, rf-9000-hero, adoption-banner | **Fail.** 6 results: the four puppy assets, cat-toy-hero, adoption-banner. The Home assets are invisible to this user |
| T2 | 1 | Three custom filters leave only puppy-kibble-hero | Pass. Product line: Puppy food gives 4, plus Asset usage: Web hero gives 2, plus Approval status: Approved gives 1 | Not run; same filter bar is present |
| T3 | 1 | Last replaced differs from Created; Version History has an old version | Pass. Two versions listed, with Open in new tab, Restore visual content and Compare | Not run |
| T4 | 2 | Upload from inside the Adoption folder lands in Adoption | Pass (biscuit-adoption) | No Upload button |
| T5 | 2 | Metadata tab shows Unsaved Changes until Save | Pass. Badge appears on first change; Save clears it | Tags and fields are read-only; no Save |
| T6 | 2 | Replace adoption-banner with the sharper file | Pass. Replace opens the same upload widget, including Web Address | No Replace in the menu |
| T7 | 3 | Edit opens Studio; Auto Crop to square keeps the dog | Pass. 1536 x 1024 became 1024 x 1024 with Biscuit centred | Studio opens and crops. Square crop of puppy-kibble-hero cuts the logo in half |
| T8 | 3 | Save Asset > New Asset | Pass. New asset lands in the same folder with the original's tags and fields | Save Asset and Save Template are greyed out. Only download is available |
| T9 | 3 | Add assets to a collection | Pass, but the collection must exist first | Add to Collection is in the menu |
| T10 | 3 | Create a collection | Pass | Pass. Counts toward the account's three |
| T11 | 3 | Share Public Link | Present in the collection menu. Not clicked | **Absent.** Menu is Open, Download, Rename, Preview, Delete |

Read-only user's asset menu: Open, Image to Video, Edit, Generate from Asset, Open Containing Folder, Download, Share, Copy URL, Add to Collection. Admin adds Rename, Replace, Access Control, Delete, Run Automation.

### Findings that change the lessons

Exact wording is a suggestion for your Cloudinary Claude; I cannot edit the builds.

**F1. Course 1, search practice. The "five results" claim is false.** Typing two words finds anything with either word. Replace the line that promises five results with:

> Type kibble hero. You get more than you asked for: anything with kibble or hero in its name, tags or fields. Search casts a wide net. Filters narrow it.

This is a better setup for the filters tap than the original, and it is what the learner will see.

**F2. Course 1, read-only learners cannot see Home.** A Media Library User only sees folders shared with them. The three stray files and adult-kibble-hero sit in Home, so the hook ("three files that all look like the hero") is invisible to exactly the learner the course is for. Needs your call, see "Needs you" below.

**F3. Course 2, upload. The Upload widget's Advanced tag box keeps the last upload's tags.** Upload two files in a row and the second inherits the first one's tags unless you clear them. Add one line after the upload step:

> Uploading another? Open Advanced and clear the tag box first. It remembers the last file's tags.

I saw this only with automated typing (IMG_4823 arrived carrying the previous upload's dog, kibble, hero tags, which I never typed for it). Worth one manual check before the line goes in.

**F4. Course 3, Studio first open.** A "Make Every Image Its Best Version" pop-up covers Studio the first time. Add: "First time here? Select Skip for Now." Edit opens straight into Resize & Crop with Auto Crop already chosen. Aspect Ratio choices are Custom, Portrait (9:16), Portrait (3:4), Square (1:1), Wide (16:9), Landscape (4:3).

**F5. Course 3, saving the copy.** The Save Asset As box pre-fills "Copy of biscuit-adoption". The new asset lands in the original's folder and copies its tags and fields, including Approval status. Add:

> Your copy inherits everything from the original, including its approval status. Check the Metadata tab before you share it.

The folder list needed a refresh before the copy showed.

**F6. Course 3, collections.** Add to Collection only lists collections that exist; you cannot make one from that box. Teach "create the collection first, then add". The path is select assets, Share icon, Add to Collection, or right-click, Add to Collection.

**F7. Course 3, sharing by role.** A Viewer can build a collection but has no Share Public Link. The role check tap should say:

> No Share Public Link in the menu? Your role lets you build the set, not publish it. Send your admin the collection name.

**F8. Course 3, read-only editing.** A Viewer can open Studio and crop, but cannot save. The honest path for them is crop, then download. If the course promises "save a square copy", it needs a branch for this role.

Smaller facts confirmed: folder roles on Free are Manager, Contributor, Viewer, Editor, Distributor (Distributor is Viewer plus sharing assets publicly). Bulk Edit Structured Metadata makes you tick each field before it unlocks, and warns "Leaving the field empty will delete existing values". Rename changes the display name only. The More filter menu has a search box and a "Build query" button; the docs' "Custom filters" heading appears once you type.

### Things changed in the account that I did not create

- Approval status field: added the value "In review".
- Settings: automatic backup turned on.
- Nothing in `fernbank`, `gvsw` or the older Home assets was touched. Two fernbank assets (tent-hero, rf-9000-hero) show up in the "kibble hero" search because their names contain "hero".

### Needs you

1. **Home visibility (F2).** Either move the three strays and adult-kibble-hero into a shared folder (say "Unsorted"), or accept that read-only learners meet the mess through search results only. Moving them changes the Course 2 line about uploads landing in Home.
2. **Delete the viewer test collection** to free the third slot. Say the word and I will, or delete it from the read-only login.
3. **Public link.** If you want Course 3's share step tested end to end, say yes to creating a public link for Biscuit adoption set. I will turn it off afterwards if you want.
4. **biscuit-adoption-square status.** Leave it In review (what the product did) or set it to Approved (what the manifest planned).
5. **Seven suffixed public IDs.** Fine for learners. If the DevRel demo account will be built from this repo, upload by the method in the README so the IDs come out clean.

## Dec 21, 2026: checklist for the builds (supersedes F7 and F8 above)

I reread the Course 2 and 3 builds. The role scaffolding is already there: tap 3 checks the learner's role in their own account, and tap 7 (Now you try) has stuck notes. So Course 3 needs no new branches. It needs existing notes sharpened, because some guard against the wrong failure. Practice in the middle of each course is simulated in the lesson, so finding F2 (read-only users cannot see Home) only matters for whoever builds a real shared demo account.

### Course 3

| # | Where | Says now | Seen as a Viewer | Change to |
| --- | --- | --- | --- | --- |
| C3-1 | Tap 3, role table | "Download an edited copy without saving: To confirm" | Studio opens, the crop works, the download icon is live. Not clicked, so the download itself is unconfirmed | "Any role that can open Studio", after one manual click to confirm |
| C3-2 | Tap 3, role table | "Share a collection with a public link: May need a sharing role" | Share Public Link is absent from the collection menu | "Needs a sharing role. Viewers don't have it" |
| C3-3 | Tap 7, step 1 | "Open any asset's ⋮ menu, then Edit." | A promo pop-up covers Studio on first open | Add: "First time? Select Skip for Now." |
| C3-4 | Tap 7, before step 4 | (no step) | Add to Collection only lists collections that already exist | New step: "On the Collections page, create a collection." |
| C3-5 | Tap 7, stuck note | "Link won't open for others?" | The earlier failure is that there is no Share Public Link to click | Retitle: "No Share Public Link in your menu?" Keep the ask-your-admin text. Keep the won't-open case as a second line |
| C3-6 | Tap 7, step 3 | "Download it with the download icon, or Save Asset, then New Asset. Never Overwrite Original." | A saved copy inherits tags, fields and approval status | Add: "Your copy keeps the original's approval status. Check it before you share." |

The tap 3 probe, "Do you see Edit?", stays. A Viewer does see Edit, and the "yes" screen already warns that saving may be blocked.

### Courses 1 and 2

| # | Where | Change |
| --- | --- | --- |
| C1-1 | Course 1, search practice | Fix the "five results" line and the results mock (finding F1) |
| C1-2 | Course 1, tap 7 | Add: "Nothing here? Ask your admin to share a folder with you." A user with no shared folder opens an empty library |
| C2 | Course 2 | Nothing required. The Upload check and "Can't upload?" note matched what the read-only user saw. Optional tag-box caution (F3) once checked by hand |

### Open question for Jen or DevRel

What role do learners hold by default in a team account? Environment access and role are separate settings, so "one environment" does not settle it. The notes above are written so the course works either way.

## Dec 21, 2026: shop renamed to Blep Pet Supply

"Thistle & Tail" is retired. Earlier sections of this log still use the old name where they describe what was true at the time.

| # | Decision | Why |
| --- | --- | --- |
| 15 | New name: Blep Pet Supply. Both logos show a face with its tongue out. 2025 is a brown round badge with a serif wordmark; 2026 is a teal tile with ears and a lowercase wordmark | Lindsey's pick. Zoomies was the first choice but is a live registered mark for pet retail stores (Zoomies, LLC), so it was dropped |
| 16 | Name check for Blep: one web search found no pet shop or registered mark. That is not a clearance | Flag for whoever approves published Cloudinary material |
| 17 | New logo files have new public IDs in `dmj5ft7f8` (`blep-logo-2025`, `blep-logo-2026`, and `-badge` versions). The four Thistle & Tail files are still there, unused | New IDs avoid stale cached copies of the old overlays |
| 18 | Badge overlay widths in `FINISHED.md` were scaled down (2026 by about 0.73, 2025 by about 0.92) | The new badges are narrower than the old ones; this keeps the logo the same height on each photo |
| 19 | Ten assets in `dvkbwmd6l` were swapped with Replace: kibble_hero_Final_Final_v2, kibble-hero-NEW-use-this, adult-kibble-hero, puppy-kibble-hero-alt, puppy-kibble-social-1x1, puppy-kibble-email-banner, adopt-fisher-social, cat-toy-hero, store-logo-2025, store-logo-2026 | Replace keeps name, tags, fields and collection membership. Each now has one older Thistle & Tail version in its Version History |
| 20 | puppy-kibble-hero and adoption-banner were deleted and uploaded fresh (Lindsey approved), each as the older file first and then a Replace. Each now has exactly two versions, both Blep | A Replace on the old assets would have left Thistle & Tail versions in the history the courses point at |
| 21 | The new puppy-kibble-hero has the public ID `puppy_kibble_hero` (underscores); its display name is unchanged | See finding F9. Re-using the old public ID brought the deleted asset's versions back |
| 22 | Tags and fields for those two were typed in the Metadata tab after upload, not in the upload window | Avoids the leftover-tags problem in F3 |

`logos/make_logos.py` redraws all four logo files.

### Found while doing the swap

**F9. Deleting an asset does not clear its history.** With backup on, I deleted puppy-kibble-hero and uploaded a new file under the same public ID. Version History showed three versions: the new one and both deleted ones, with the original Created date. A different public ID gave a clean history. Worth knowing for any lesson that says "delete it and start over", and for whoever builds the demo account.

**F10. Delete has an Undo.** After Delete, a toast reads "Asset deleted." with an Undo link for a few seconds. The confirmation box names the asset ("Are you sure you want to delete the 'puppy-kibble-hero' asset?").

**F11. Free accounts show an upgrade pop-up.** A "Choose your plan" box appeared once over the Media Library with no action from me. Learners on Free may meet it mid-lesson; "Not now" or the X closes it.

One thing that got weaker: the two rebuilt assets were uploaded and replaced a minute apart (hero 2:53 pm then 2:54 pm; banner both 2:57 pm), so Created and Last replaced now differ by a minute or less. Course 1 asks the learner to notice that they differ. The old seed had 16 minutes between them. If that beat needs to be obvious, replace each once more on a later day.
