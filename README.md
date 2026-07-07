# AI Wedding Production System

Commercial AI production system for wedding studios in Lijiang, China.

The first MVP focuses on Weather Recovery: transforming foggy, rainy, overcast, or low-visibility wedding images into natural-looking deliverables with restored blue sky, visible Jade Dragon Snow Mountain, and lighting that matches the real bride and groom.

## Product Thesis

Wedding photography in Lijiang depends heavily on weather. When Jade Dragon Snow Mountain is hidden by fog, rain, haze, or flat cloud cover, studios lose orders, reshoots become expensive, and couples receive images that do not match the dream they purchased.

This system gives studios a reliable post-production recovery workflow while preserving the most important rule:

**The bride and groom must remain 100% real.**

The AI may recover the environment, sky, mountain visibility, and lighting balance, but it must not hallucinate or beautify the couple in ways that alter their identity, clothing, face, body, pose, or emotional expression.

## MVP Scope

The first release is Weather Recovery only.

### Included

- Preserve bride and groom identity and pose.
- Restore or replace cloudy sky with natural blue sky.
- Restore Jade Dragon Snow Mountain where compositionally appropriate.
- Match lighting, haze, contrast, and color temperature.
- Produce studio-ready outputs for human review.
- Track quality, edits, failures, and operator decisions.
- Build a scalable foundation for future wedding production modules.

### Excluded From MVP

- Face retouching.
- Body reshaping.
- Makeup changes.
- Dress replacement.
- Background location swapping outside approved Lijiang scenic contexts.
- Fully automated delivery without studio review.
- Video production.
- Customer-facing ordering portal.

## Target Customers

- Wedding photography studios in Lijiang.
- Photo retouching teams serving Lijiang wedding studios.
- Studio chains that sell destination wedding packages around Jade Dragon Snow Mountain.

## Core Documents

- [PROJECT_BIBLE.md](PROJECT_BIBLE.md) - company-level product doctrine and operating principles.
- [PRD.md](PRD.md) - product requirements for the Weather Recovery MVP.
- [ROADMAP.md](ROADMAP.md) - phased execution plan.
- [ARCHITECTURE.md](ARCHITECTURE.md) - scalable system architecture.
- [DATASET.md](DATASET.md) - dataset strategy, labeling plan, and governance.
- [TODO.md](TODO.md) - execution checklist.
- [CHANGELOG.md](CHANGELOG.md) - project history.

## Success Definition

The MVP is successful when a wedding studio can upload bad-weather images and consistently receive natural, commercially usable recovery candidates where:

- The couple remains unchanged.
- The sky looks believable.
- Jade Dragon Snow Mountain appears naturally integrated.
- Lighting feels coherent.
- Operators can approve, reject, or request revisions efficiently.

## Guiding Principle

This is not a fantasy image generator. It is a commercial recovery system for real wedding memories.

