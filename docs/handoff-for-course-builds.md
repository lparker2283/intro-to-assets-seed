# Intro to Assets: handoff for the Course 1 to 3 builds

Dec 21, 2026. For the Claude editing the Juno builds. This one page replaces the need to read the full test log; the log (`docs/decision-and-test-log.md`) is the evidence behind it.

Everything here was observed in a live Cloudinary Assets Free account on Dec 20 and 21, 2026, as an admin and as a read-only user (Media Library User with the Viewer folder role). Where something was not confirmed, it says so.

## 1. The practice library

The shop is **Blep Pet Supply**. It has two logos: a retired 2025 one (brown round badge, serif "Blep", "Pet Supply Co. · Est. 1998") and the current 2026 one (teal tile with ears, lowercase "blep", "pet supply"). Both show a face with its tongue out.

- Images and links: `FINISHED.md` in `github.com/lparker2283/intro-to-assets-seed`. Use these for every mock.
- Names, folders, tags and field values: `seed-manifest.csv` in the same repo. Mocks should match it exactly.
- Fields: Product line (Puppy food, Adult dog food, Cat toys, Adoption, Brand), Asset usage (Web hero, Social, Email banner, Logo), Approval status (Approved, Needs revision, In review).
- Folders: Puppy food, Adoption, Brand, Cat toys. Three stray files and adult-kibble-hero sit loose in Home.
- Collections: Biscuit adoption set (6), New year promo (9).

## 2. Changes to make

### Course 1: Find the Right Asset

| # | Where | Now | Change to |
| --- | --- | --- | --- |
| C1-1 | Screen 5.1, "Searched kibble hero: 5 matches" | Promises five results | Search matches either word, in names, tags and field values. The test account returned 11; two were unrelated files with "hero" in their names, so in the pet store library alone that is 9 results, in this order: adult-kibble-hero, puppy-kibble-hero, puppy-kibble-hero-alt, puppy-kibble-social-1x1, puppy-kibble-email-banner, kibble-hero-NEW-use-this, kibble_hero_Final_Final_v2, cat-toy-hero, adoption-banner. Redo the results mock and retitle the screen. Suggested copy: "Type kibble hero. You get more than you asked for: anything with kibble or hero in its name, tags or fields. Search casts a wide net. Filters narrow it." |
| C1-2 | Tap 7, Now you try | No line for an empty library | Add: "Nothing here? Ask your admin to share a folder with you." |

The filters step is correct as built: Product line: Puppy food leaves 4, adding Asset usage: Web hero leaves 2, adding Approval status: Approved leaves puppy-kibble-hero alone.

### Course 2: Add It and Keep It Current

Nothing required. The Upload check, the Unsaved Changes and Save step, Replace and Version History all matched the product.

### Course 3: Make It Fit and Send It

| # | Where | Now | Change to |
| --- | --- | --- | --- |
| C3-1 | Tap 3, role table | "Download an edited copy without saving: To confirm" | "Any role that can open Studio". See section 4 before using this |
| C3-2 | Tap 3, role table | "Share a collection with a public link: May need a sharing role" | "Needs a sharing role. Viewers don't have it" |
| C3-3 | Tap 7, step 1 | "Open any asset's ⋮ menu, then Edit." | Add: "First time? Select Skip for Now." A promo pop-up covers Studio on first open |
| C3-4 | Tap 7, before "Add the asset to a collection" | No step | New step: "On the Collections page, create a collection." Add to Collection only lists collections that already exist. The same fix applies to the earlier line "For a set, add the assets to a collection (⋮, then Add to Collection)" |
| C3-5 | Tap 7, stuck note "Link won't open for others?" | Covers a link that fails | Retitle: "No Share Public Link in your menu?" Keep the ask-your-admin text. Keep the won't-open case as a second line |
| C3-6 | Tap 7, step 3 | "Download it with the download icon, or Save Asset, then New Asset. Never Overwrite Original." | Add: "Your copy keeps the original's approval status. Check it before you share." |

Leave the tap 3 question, "Do you see Edit?", as it is. A Viewer does see Edit, and the "yes" screen already warns that saving may be blocked.

## 3. Facts for mocks

Use these labels exactly.

- **Asset menu, admin:** Open, Image to Video, Edit, Generate from Asset, Run Automation, Download, Share, Copy URL, Rename, Replace, Add to Collection, Access Control, Delete.
- **Asset menu, Viewer:** Open, Image to Video, Edit, Generate from Asset, Open Containing Folder, Download, Share, Copy URL, Add to Collection.
- **Viewer in general:** no Upload button; tags and fields are read-only; sees only folders shared with them, so nothing loose in Home.
- **Filter bar:** Folders, Tags, Formats, Creation date, Asset types, More, Saved. Custom fields are under More, which has a search box. Each filter's dropdown says "Contains any (OR)".
- **Metadata tab:** sections Tags, Structured metadata, Contextual metadata. An "Unsaved Changes" badge shows until Save. Buttons: Discard Changes, Save.
- **Version History:** each older version offers "Open in new tab" and "Restore visual content". A Compare button sits below. The newest is marked "Current Version".
- **Studio:** Edit opens straight into Resize & Crop with Crop Method set to Auto Crop. Aspect Ratio choices: Custom, Portrait (9:16), Portrait (3:4), Square (1:1), Wide (16:9), Landscape (4:3). Save Asset offers New Asset and Overwrite Original. The Save Asset As box pre-fills "Copy of" plus the name. The new asset lands in the original's folder and copies its tags and fields. For a Viewer, Save Asset and Save Template are greyed out.
- **Collections:** the button is Create New Collection, then Create Collection or Create Dynamic Collection. Collection menu, admin: Open, Share Public Link, Download, Rename, Preview, Delete. Viewer: the same without Share Public Link. Free allows three collections in the account.
- **Folder roles when sharing:** Manager, Contributor, Viewer, Editor, Distributor.
- **Delete:** the box reads "Are you sure you want to delete the '[name]' asset?" and an "Asset deleted." toast offers Undo.

## 4. Do not assert yet

- **Viewer download from Studio (C3-1).** The download icon is present and active for a Viewer. Nobody clicked it. Confirm by hand before the role table says it works.
- **Upload window remembering tags.** The Advanced tag box seemed to keep the previous upload's tags. Seen only with automated typing. Do not add a caution to Course 2 until it is confirmed by hand.
- **Default role for learners in a team account.** Unknown. The notes above work whichever it is.
- **Plan limits other than those listed.** Keep the existing soft wording ("if your plan includes it").

## 5. Not for the builds

These are in the log and need no course change while practice stays simulated in the lesson: read-only users cannot see the strays in Home; a deleted asset's versions come back if the same public ID is reused; Free accounts sometimes show an upgrade pop-up.
