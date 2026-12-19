# OGN-SD-019 — Membership invitation pop-up: clearer, context-aware, accessible (Foundational)

Improves the "become a member" pop-up that non-members see after opening a grant
from search. It now names the grant the visitor is actually looking at, and the
"what membership unlocks" list is labelled for screen readers. This is the
assignment's "accessible overlay copy" option and it serves the membership-
conversion goal directly.

## Baseline

- EcoServants Open Grant Network — **4.0.2.3**
- SHA-256: `fa9f061323c2706383247be2f3e8e8e9fbff4e74be421f0894530cce60279c50`
- Plugin folder: `eco-grant-tracker-pro`

Verified to apply cleanly to a fresh extract with `git apply --check`.

## Problem

When a non-member opens a grant from search, a pop-up invites them to join. Two
issues:

1. **It was generic.** The copy said "Explore this grant for free…" without ever
   naming the grant the person was looking at. A pop-up that references the
   specific opportunity is clearer and converts better.
2. **The benefits list had no label.** The list of what membership unlocks (funder
   names, full profiles, saved grants) appeared with no heading, so a screen
   reader read three items with no context about what they were.

The pop-up's other accessibility basics were already in place (it has an
accessible name and description, a labelled close button, and returns focus to
the grant on close), so this change does **not** re-add those — it fixes the two
real gaps.

## What changed

In `ogn_membership_invite()`:

1. The description now names the grant using its **public (redacted) title**:
   *"You're viewing **<grant>**. Explore it for free — become a member to access
   the full funder profile…"*. It reuses the same redacted title shown on the
   public page, so it exposes nothing new. If no grant is available it falls back
   to the original generic sentence.
2. The benefits list gets a visible heading, **"Your membership unlocks:"**, and
   the list is tied to it with `aria-labelledby`, so assistive tech announces the
   list's purpose.

One CSS rule was added for the new heading. No change to the dialog's behaviour,
links, or the existing accessibility attributes.

### Before / after

```
BEFORE  <p id="ogn-invite-description">Explore this grant for free. Become a member …</p>
        <ul class="ogn-invite-benefits"> … </ul>

AFTER   <p id="ogn-invite-description">You're viewing <strong>Coastal Habitat Restoration Grant</strong>.
          Explore it for free — become a member …</p>
        <p class="ogn-invite-benefits-head" id="ogn-invite-benefits-head">Your membership unlocks:</p>
        <ul class="ogn-invite-benefits" aria-labelledby="ogn-invite-benefits-head"> … </ul>
```

See `invite-before.png` and `invite-after.png`.

## Privacy / no-leak

The grant name is rendered with `ogn_public_redacted_html(ogn_public_grant_title())`
— the same redaction the public catalog uses. If a grant's title itself names a
members-only funder, it is masked. This is proven two ways: the new test renders
an identifying title and asserts the funder name does not appear, and the
existing `public-redaction-render` test (which renders this very pop-up from a
sensitive fixture) still passes unchanged.

## Changed files

- `includes/open-grant-network.php` — `ogn_membership_invite()` updated.
- `assets/ogn-public.css` — one rule added for the benefits heading.
- `tests/membership-invite-accessibility.php` — new standalone test (added).

## Dependencies

None. PHP 8.0+ to run the tests (verified on PHP 8.3). No WordPress install,
database, account or network access needed for the tests.

## Setup and test commands

From the `eco-grant-tracker-pro` plugin root:

```sh
git apply --check OGN-SD-019-membership-invite.patch
git apply OGN-SD-019-membership-invite.patch

php tests/membership-invite-accessibility.php   # new suite (10 checks)
php tests/public-redaction-render.php           # existing — renders this pop-up, checks no leak
php tests/public-catalog-search.php             # existing regression
php tests/search-metrics.php                    # existing regression
php tests/homepage.php                          # existing regression
```

## Test results

New suite — `tests/membership-invite-accessibility.php` — 10 checks pass:
- Normal: the dialog names the grant; the benefits heading renders and labels the
  list; the existing accessible name/description, close label, dismiss control and
  pricing link are all preserved.
- Negative: an identifying grant title is redacted in the dialog (no funder leak),
  and the invitation copy stays intact.
- Boundary: with no grant available, the copy falls back to the generic sentence
  and the benefits heading still renders.

Existing suites after the patch (no regression):
`public-redaction-render` 32, `public-catalog-search` 25, `search-metrics` 21,
`homepage` 63 — all pass.

## Acceptance criteria check

- **No private details in guest payloads** — grant name is the redacted public
  title; covered by the new negative test and the existing redaction test.
- **Existing search/open trigger preserved** — pop-up still only appears for a
  non-member arriving from search; links and dismiss behaviour unchanged.
- **No pricing, billing or forced interactions changed.**
- **Tests include normal, boundary and failure cases.**

## Limitations and compatibility

- The visible change is wording plus one small heading; the dialog's layout and
  behaviour are otherwise unchanged (see the before/after screenshots).
- The screenshots use synthetic fixture data for the grant name.
- Targets the 4.0.2.3 baseline; WordPress 5.x+/PHP 8.0+; no new dependencies.
