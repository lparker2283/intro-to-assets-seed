# Intro to Assets: pet store seed plan

Dec 20, 2026. Decisions agreed with Lindsey the same day. Built from the three Juno-format builds (Course 1, Course 2, Course 3; 26 screens each) and the Dec 15 console check.

## Purpose

Seed one real pet store library so all three courses can be run end to end in a Cloudinary account, first in Lindsey's Free account, later in the DevRel demo account from the same pack. The asset list itself is in `seed-manifest.csv` (20 rows).

## Account setup

| What | Value | Status |
| --- | --- | --- |
| Folders | Puppy food, Adoption, Brand, Cat toys (plus Home, the top level) | To create |
| Field: Approval status | Approved, In review, Needs revision | Exists with two values; add In review |
| Field: Product line | Puppy food, Adult dog food, Cat toys, Adoption, Brand | To create |
| Field: Asset usage | Web hero, Social, Email banner, Logo | To create |
| Backup | Automatic backup on, so Version History holds the old-logo hero | Off today; needs Lindsey's yes |
| Second user | Media Library User, Viewer on the four folders | Needs a second email; Lindsey accepts the invite |
| Collections | Biscuit adoption set (6), New year promo (9). The third slot stays free for the learner | To create |

## Source material

Thirteen photos and two drawn logos make all 20 assets.

| ID | What it is | Becomes |
| --- | --- | --- |
| P1 | Puppy with a bowl of kibble | puppy-kibble-hero, social 1x1, email banner, Final_Final_v2 decoy |
| P2 | Second puppy and kibble shot | hero-alt, NEW-use-this decoy |
| P3 | Adult dog with food | adult-kibble-hero |
| P4 | Cat with a toy | cat-toy-hero |
| P5 | A second adoptable dog (Fisher) | adopt-fisher-social |
| P6 | Any casual pet snapshot | IMG_4823 |
| P7 | Wide pet photo for a banner | adoption-banner (soft) and its sharper upload file |
| B1 to B6 | Six photos of the same dog (Biscuit). B1 is 3:2 with the dog left of centre; B2 has the dog centred | The Biscuit set |
| L1, L2 | Fictional store logo, 2025 and 2026 versions | store-logo-2025, store-logo-2026, and the overlay on branded shots |

## Files kept in the repo but not seeded

These are what the learner, or the tester, uploads during a course.

| File | Used in |
| --- | --- |
| `uploads/biscuit-adoption.jpg` (B1) | Course 2 tap 5: upload into Adoption |
| `uploads/puppy-kibble-hero-2026.jpg` (P1 + new logo) | Seeding step: the replace that gives the hero a real Last replaced date |
| `uploads/adoption-banner-sharper.jpg` (P7, sharp) | Course 2 tap 6: the replace practice |

## Suggested repo layout

```
intro-to-assets-seed/
  README.md            what this is, how to seed, licence summary
  seed-manifest.csv    one row per asset: folder, fields, tags, source
  ATTRIBUTION.md       every source photo: author, link, licence
  sources/             the untouched originals (P1 to P7, B1 to B6)
  logos/               L1 and L2
  seed/                the finished files, named as in the manifest
  uploads/             files a learner uploads during a course
```

## Decisions (agreed Dec 20)

| # | Decision | What gets seeded |
| --- | --- | --- |
| 1 | Course 2's replace is a sharper version of the adoption banner, not a new logo on the hero | The hero is replaced once during seeding and then left alone. `adoption-banner` is seeded soft; the sharp file waits in `uploads/` |
| 2 | The library is 13 assets, not 12 | `adoption-banner` is in from the start |
| 3 | Seed two collections and leave one free | Biscuit adoption set, New year promo |
| 4 | The shared set holds six approved photos; the In review photo stays out | `biscuit-walk` added; `biscuit-new-home` is In review and not in the set |
| 5 | `adult-kibble-hero` lives in Home | No extra folder |
| 6 | Mock folder counts follow the seeded account | Adoption holds 3 at the start of Course 2 and 9 by the end of Course 3 |

## Course copy that changes as a result

For whoever edits the builds.

| Course | Screen | Change |
| --- | --- | --- |
| 1 | Tap 5 library count; Course 2 tap 2 library count | "12 assets" becomes "13 assets", with `adoption-banner` shown |
| 2 | Tap 4 step 3 and its details | Keep the wording; nothing about the logo here |
| 2 | Tap 6, replace (three screens) | New set-up: "The photographer sent a sharper version of the adoption banner. It's already on three web pages." The asset is `adoption-banner` in Folders, Adoption. Success line: "Every page using its link shows the sharper photo." |
| 2 | Tap 6, sort 3 changes, item 2 | It currently repeats the same case ("a sharper version of the same shot"). Swap for a different replace case, for example "The cat toy hero has a typo in the artwork, and design sent a corrected file." |
| 2 | Tap 5.1, Adoption folder | Shows `adoption-banner`, `adopt-fisher-social` and the new `biscuit-adoption`: 3 assets, which matches |
| 3 | Tap 6.2, Adoption folder after saving | Count and thumbnails follow the seed: 9 assets, including `adoption-banner` and the Biscuit photos |
| 3 | Tap 6.3, collections list | Two collections, not three: Biscuit adoption set (6) and New year promo (9). Drop Cat toys spring |
| 3 | Tap 4 step 3 details | "Free plans allow up to 3 collections" stays true |

## What the live test will check

| Check | Course |
| --- | --- |
| Searching "kibble hero" returns exactly the five the mock shows, and not the social or email banner assets | 1 |
| Three custom filters narrow to `puppy-kibble-hero` alone | 1 |
| Upload from Folders lands in Adoption; fields need Save | 2 |
| Replace keeps name, public ID and link; Version History shows the old file once backup is on | 2 |
| Auto Crop keeps an off-centre dog in a 1:1 frame; Pad and Fill behave as the practice says | 3 |
| Save Asset > New Asset leaves the original untouched | 3 |
| A public collection link opens in a private window, and shows a replaced photo | 3 |
| As the Viewer user: sees Upload or not, sees Edit or not, can download an edited copy, can share a collection | 2 and 3 |
