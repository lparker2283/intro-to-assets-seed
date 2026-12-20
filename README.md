# Intro to Assets: pet store seed pack

Practice library for the three-course Cloudinary Academy series "Intro to Assets" (Find the Right Asset; Add It and Keep It Current; Make It Fit and Send It).

The shop is fictional: **Thistle & Tail**, a pet supply store. Every photo is AI-generated and the logos are drawn for this pack, so there are no third-party rights to clear. See `ATTRIBUTION.md`.

## What is here

| Path | What it holds |
| --- | --- |
| `seed-manifest.csv` | One row per asset: name, folder, field values, tags, source, which course uses it |
| `SOURCES.md` | Each source photo: its link, the model that made it, and the prompt |
| `FINISHED.md` | Each finished asset as a ready-to-upload link (crop and logo already applied) |
| `logos/` | The 2025 (retired) and 2026 (current) store logos, plus badge versions for overlaying on photos |
| `docs/seed-plan.md` | Account setup, decisions, and the live test plan |
| `docs/decision-and-test-log.md` | Running log of decisions made and test results |

The photos themselves are not in this repo yet. They are stored in Cloudinary and linked from `SOURCES.md` and `FINISHED.md`.

## How to seed an account

1. Create folders: Puppy food, Adoption, Brand, Cat toys.
2. Create three structured metadata fields (single-selection lists): Approval status, Product line, Asset usage. Values are in `docs/seed-plan.md`.
3. For each row in `seed-manifest.csv`: open the folder in Folders view and click Upload. Open Advanced, type the asset name in Public ID, then click into the tag box. Clear any tags left from the previous upload (the widget remembers them) and add this asset's tags. Then choose Web Address, paste the asset's link from `FINISHED.md` and press Enter. Fill in the three fields afterwards with the bulk Edit Structured Metadata dialog. Tested Dec 20, 2026; see `docs/decision-and-test-log.md`.
4. Replace `puppy-kibble-hero` once (old-logo file first, then the new-logo file) so its Last replaced date differs from Created.
5. Create the two collections listed in `docs/seed-plan.md`.
