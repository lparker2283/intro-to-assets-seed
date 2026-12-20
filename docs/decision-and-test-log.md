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
| Seeding the account (`dvkbwmd6l`) | **Not started. Blocked: no admin login available** |
| Live run of Courses 1 to 3 | Not started; needs the seed |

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

### Blocker

Browser 2 was signed in as the read-only user, which replaced the admin session there. Browser 1 is signed into a different Cloudinary account (`dmj5ft7f8`). Seeding needs an admin login to `dvkbwmd6l` in one of them.

### Next, once admin is available

1. Create folders and fields; add "In review" to Approval status; turn on backup.
2. Upload the 18 seeded assets by Web Address from `FINISHED.md`; rename, tag, set fields.
3. Replace `puppy-kibble-hero` (2025 file, then 2026 file).
4. Share the four folders with the read-only user as Viewer.
5. Create the two collections.
6. Run Courses 1 to 3 as admin and as the read-only user; log results here.
