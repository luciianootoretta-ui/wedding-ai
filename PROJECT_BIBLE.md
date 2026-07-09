# Project Bible

## 1. Mission

Build the most trusted AI production system for Lijiang wedding studios, beginning with weather recovery for wedding images affected by fog, rain, haze, and cloudy skies.

The product exists to protect studio revenue, reduce reshoot pressure, improve customer satisfaction, and preserve the authenticity of the bride and groom.

## 2. Non-Negotiable Product Rule

**The bride and groom must remain 100% real.**

The system must not alter:

- Face identity.
- Facial expression.
- Body shape.
- Pose.
- Skin details in a way that changes identity.
- Wedding dress structure.
- Suit structure.
- Jewelry, bouquet, veil, or culturally meaningful accessories.
- Relative position between bride and groom.

Weather recovery may adjust environment, sky, mountain visibility, atmospheric haze, and global lighting only when those changes do not compromise the authenticity of the couple.

## 3. Market Context

Lijiang is a destination wedding photography market where scenic value is part of the package being sold. Jade Dragon Snow Mountain is one of the strongest visual anchors in the region.

Bad weather creates a direct commercial problem:

- Couples expect mountain and blue-sky images.
- Studios cannot control weather.
- Reshoots are costly and operationally difficult.
- Refunds and disputes damage studio margins.
- Photographers lose confidence selling premium packages during uncertain weather.

The opportunity is to create a dependable AI-assisted production layer that makes weather risk manageable.

## 4. Primary Customer

The first customer is the wedding studio owner or production manager.

They care about:

- Order conversion.
- Delivery consistency.
- Turnaround speed.
- Natural results.
- Low complaint rate.
- Retoucher productivity.
- Brand reputation.

## 5. Primary User

The first daily user is the studio retoucher or production operator.

They care about:

- Batch processing.
- Simple review workflow.
- Fast comparison between original and recovered image.
- Clear failure reasons.
- Manual override when AI output is not good enough.
- Export formats that fit their existing delivery process.

## 6. MVP Product Boundary

The MVP is Weather Recovery only.

It must answer one question:

**Can we reliably recover commercially usable Lijiang wedding images when weather hides the sky and Jade Dragon Snow Mountain?**

Everything outside this question is deferred.

## 7. Core Experience

1. Studio uploads one or more bad-weather wedding images.
2. System detects people, sky, mountain region, foreground, and lighting.
3. System protects the bride and groom with strict masks.
4. System generates weather-recovered candidate images.
5. System scores outputs for identity preservation, realism, and scenic accuracy.
6. Operator reviews before/after comparison.
7. Operator approves, rejects, or sends for manual refinement.
8. Approved images are exported with audit metadata.

## 8. Quality Bar

An output is acceptable only if:

- The couple looks untouched.
- The mountain placement is plausible for the original camera angle.
- The sky color and cloud pattern are natural.
- Haze and depth feel consistent with Lijiang altitude and atmosphere.
- Shadows and highlights do not contradict the recovered sky.
- Edges around veil, hair, bouquet, and dress are clean.
- The image can pass as professional wedding post-production, not AI art.

## 9. Failure Philosophy

The system must fail honestly.

If recovery cannot be done naturally, the system should:

- Refuse full recovery.
- Produce a conservative enhancement.
- Flag the image for manual retouching.
- Explain the likely reason: weak composition, blocked mountain region, poor mask, extreme rain, low resolution, motion blur, or impossible lighting.

False confidence is worse than a failed generation.

## 10. Brand Positioning

The product should feel:

- Professional.
- Studio-grade.
- Reliable.
- Localized to Lijiang.
- Respectful of real couples.
- Built for commercial production, not casual image play.

## 11. Future Expansion

After Weather Recovery works, future modules may include:

- Batch album consistency.
- Seasonal scenery enhancement.
- Fine retouching assist.
- Dress and veil cleanup.
- Background crowd removal.
- Snowline and mountain detail control.
- Short-form video recovery.
- Studio customer preview portal.
- Multi-location scenic packages.

These must not dilute the MVP focus.

## 12. Operating Principles

- Preserve reality first.
- Optimize for studio workflow.
- Keep humans in the approval loop.
- Measure quality with real production images.
- Build reusable architecture from day one.
- Localize for Lijiang, then expand to other scenic wedding markets.
- Treat data permission and customer trust as core infrastructure.

# Core Architecture Principles

1. Never bind the product to a specific AI model.

The product must be able to replace AI engines without redesigning the system.

2. Models are replaceable. Data is forever.

The company's permanent assets are:
- datasets
- prompts
- workflows
- run history
- QA results
- AI Memory

AI models are only interchangeable engines.

3. Every experiment becomes knowledge.

Every execution must create a run record.

Failed runs are valuable.

Every test should improve the platform.

4. Adapter First Architecture

Every AI provider must be accessed through an adapter.

Examples:

- ComfyUI Adapter
- OpenAI Images Adapter
- Flux Adapter
- Future Adapter

The product must never directly depend on a specific model.
