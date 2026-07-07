# Business Workflow V1

## Document Status

Version: 1.0  
Owner: AI Workflow Engineering  
Product Area: Weather Recovery  
Document Type: Business Workflow  
Target Users: Wedding studio production teams, retouchers, production managers  
Primary Market: Lijiang, China wedding photography studios

## Document Purpose

This document defines the production business workflow for Weather Recovery V1.

It describes the studio-facing recovery process, review gates, quality expectations, and production safeguards. It is not the low-level AI execution pipeline. For model-node execution details, see `AIPipelineV1.md`.

## Business Goal

Recover wedding photos taken under bad weather while preserving the couple exactly as photographed.

The final image should look as if the weather had been good on the shooting day: natural blue sky, believable Jade Dragon Snow Mountain visibility, coherent lighting, and commercial wedding-studio quality.

## Golden Rule

**Bride and groom must remain 100% real.**

The system must never:

- Regenerate faces.
- Regenerate body.
- Modify pose.
- Modify clothing.
- Alter facial expression.
- Change hair, veil, bouquet, jewelry, hands, or culturally meaningful accessories.
- Beautify or stylize the couple in a way that changes identity.

AI may only reconstruct the environment: sky, mountain, atmospheric visibility, background weather effects, global lighting balance, and color harmony.

If the system cannot recover the environment without risking the couple, it must fail safely and send the image to manual review.

## Workflow Overview

```text
Input Image
    ↓
Image Analysis
    ↓
Detect Couple
    ↓
Lock Couple Region
    ↓
Detect Sky
    ↓
Detect Mountain
    ↓
Detect Foreground
    ↓
Weather Classification
    ↓
Sky Recovery
    ↓
Mountain Recovery
    ↓
Lighting Recovery
    ↓
Color Matching
    ↓
Quality Check
    ↓
Output
```

## Stage 1: Input Image

### Purpose

Receive the original wedding image and create an immutable source asset for processing.

This stage protects the original photograph and establishes the metadata required for traceability, quality review, and future model evaluation.

### Input

- Original wedding image.
- Studio ID.
- Album or order ID when available.
- Optional shoot metadata: location, shoot date, weather notes, camera metadata, photographer notes.

### Output

- Immutable original image asset.
- Image metadata record.
- Processing job ID.
- Initial workflow status: `uploaded`.

### Recommended AI Model

No AI model is required at this stage.

Recommended supporting tools:

- Image metadata extractor.
- File validation utility.
- Perceptual hash generator for duplicate detection.

### Possible Failure Cases

- Unsupported file format.
- Corrupted image.
- Very low resolution.
- Missing or invalid metadata.
- Duplicate upload.
- File exceeds size limit.
- Image contains no wedding couple or is outside MVP scope.

## Stage 2: Image Analysis

### Purpose

Understand the image composition before any recovery work begins.

This stage creates a structured scene map so later steps know where the couple, sky, mountain area, foreground, and background are likely located.

### Input

- Immutable original image.
- Image metadata.
- Optional location or scene notes.

### Output

- Scene analysis record.
- Image dimensions and orientation.
- Composition summary.
- Candidate regions for people, sky, mountain, foreground, and background.
- Confidence scores for each detected region.

### Recommended AI Model

- Vision-language model for high-level scene understanding.
- Object detection model for coarse region proposals.
- Depth estimation model for spatial separation.
- Semantic segmentation model for broad scene regions.

Candidate model families:

- Open-vocabulary object detection.
- Scene segmentation.
- Monocular depth estimation.
- Vision-language image captioning and classification.

### Possible Failure Cases

- Overly complex composition.
- Multiple couples or bystanders.
- Couple occupies most of the image and blocks the background.
- Image is too dark, blurred, or overexposed.
- Reflection, props, or dress elements are mistaken for background.
- Camera angle makes mountain recovery impossible.

## Stage 3: Detect Couple

### Purpose

Locate the bride and groom with high precision.

This is the foundation for subject preservation. Every later generation step depends on accurate couple detection.

### Input

- Original image.
- Scene analysis record.
- Candidate person regions.

### Output

- Bride mask.
- Groom mask.
- Combined couple mask.
- Face bounding boxes.
- Body and clothing regions.
- Accessory regions when detectable: veil, bouquet, jewelry, hands, shoes, hair.
- Confidence scores.

### Recommended AI Model

- Human instance segmentation model.
- Face detection model.
- Human parsing model for clothing and body-part segmentation.
- Optional wedding-specific accessory detector for veil, dress, bouquet, and suit edges.

Candidate model families:

- Instance segmentation.
- Human matting.
- Face detection.
- Human parsing.
- Salient object segmentation.

### Possible Failure Cases

- Veil blends into fog or sky.
- White dress blends into overcast background.
- Black suit blends into dark foreground.
- Hair or veil edges are too fine for reliable masking.
- Bride and groom overlap tightly.
- Couple partially hidden by props.
- Bystanders are detected as part of the couple.
- Reflections or posters are detected as real people.

## Stage 4: Lock Couple Region

### Purpose

Protect the bride and groom from AI modification.

This stage creates a non-editable protected region. All generation and recovery operations must treat this mask as locked.

### Input

- Original image.
- Bride mask.
- Groom mask.
- Face bounding boxes.
- Clothing and accessory masks.

### Output

- Final protected couple mask.
- Expanded safety mask around edges.
- Protected face regions.
- Protected body and clothing regions.
- Mask quality score.
- Lock status: `pass`, `warning`, or `fail`.

### Recommended AI Model

- Image matting model for fine edges.
- Human parsing model.
- Face verification model.
- Image similarity model for protected-region comparison.

Candidate model families:

- Portrait matting.
- Semantic human parsing.
- Face embedding comparison.
- Perceptual similarity scoring.

### Possible Failure Cases

- Mask cuts through veil, hair, bouquet, fingers, or dress lace.
- Mask includes too much background, limiting recovery quality.
- Mask misses transparent or semi-transparent veil areas.
- Protected region cannot be separated from foggy background.
- Face region confidence is low.
- Couple is too small for reliable identity preservation checks.

## Stage 5: Detect Sky

### Purpose

Identify the sky region that can be recovered or replaced.

The system must understand where sky exists and how it connects to the horizon, mountain, trees, architecture, and couple mask.

### Input

- Original image.
- Scene analysis record.
- Protected couple mask.

### Output

- Sky mask.
- Horizon estimate.
- Sky confidence score.
- Occlusion map showing trees, buildings, props, veil, and couple overlap.
- Sky recovery eligibility status.

### Recommended AI Model

- Sky segmentation model.
- Semantic segmentation model.
- Horizon estimation model.
- Edge detection or matting model for skyline boundaries.

Candidate model families:

- Outdoor scene segmentation.
- Sky-specific segmentation.
- Horizon line detection.
- Depth-aware segmentation.

### Possible Failure Cases

- Fog and sky are indistinguishable.
- White dress or veil is mistaken for sky.
- Reflections are mistaken for sky.
- Trees, roofs, or props create complex sky boundaries.
- Sky area is too small for meaningful recovery.
- Horizon is hidden or ambiguous.

## Stage 6: Detect Mountain

### Purpose

Identify whether Jade Dragon Snow Mountain is visible, partially visible, hidden, or compositionally plausible to recover.

The goal is not to insert a generic mountain. The recovered mountain must match Lijiang geography, camera angle, scale, haze, and scene depth.

### Input

- Original image.
- Scene analysis record.
- Sky mask.
- Horizon estimate.
- Protected couple mask.
- Optional location metadata.

### Output

- Mountain visibility classification: `visible`, `partial`, `hidden`, `not_applicable`, or `unknown`.
- Candidate mountain region mask.
- Mountain placement constraints.
- Scale and perspective estimates.
- Mountain recovery eligibility status.

### Recommended AI Model

- Semantic segmentation model for distant landscape.
- Vision-language model for mountain visibility classification.
- Depth estimation model.
- Location-aware reference matching system.
- Optional landmark recognition model trained on Jade Dragon Snow Mountain views.

Candidate model families:

- Landmark recognition.
- Outdoor semantic segmentation.
- Visual retrieval.
- Depth estimation.
- Vision-language classification.

### Possible Failure Cases

- Mountain is fully hidden by fog.
- Camera angle does not plausibly face Jade Dragon Snow Mountain.
- Foreground blocks the mountain region.
- Existing background contains buildings or trees where mountain would not fit.
- Low-resolution background prevents reliable placement.
- Wrong mountain reference is selected.
- Mountain scale appears too large, too small, too sharp, or too clear.

## Stage 7: Detect Foreground

### Purpose

Separate foreground objects from recoverable background.

Foreground detection protects real scene elements such as grass, flowers, trees, architecture, props, and ground surfaces while allowing background weather recovery.

### Input

- Original image.
- Scene analysis record.
- Couple mask.
- Sky mask.
- Mountain candidate region.

### Output

- Foreground mask.
- Background mask.
- Occlusion map.
- Depth ordering estimate.
- Recovery-safe background regions.

### Recommended AI Model

- Depth estimation model.
- Semantic segmentation model.
- Object detection model for props, trees, buildings, and ground elements.
- Matting model for complex boundaries.

Candidate model families:

- Monocular depth estimation.
- Panoptic segmentation.
- Outdoor scene parsing.
- Object detection.

### Possible Failure Cases

- Foreground trees blend into fog.
- Veil or dress train is treated as foreground scenery.
- Props are mistaken for background.
- Depth estimation fails on flat gray weather scenes.
- Reflections or glass surfaces confuse region separation.
- Ground haze is removed too aggressively.

## Stage 8: Weather Classification

### Purpose

Classify the bad-weather condition and determine the safest recovery strategy.

Different weather conditions require different recovery levels. Fog, rain, haze, and overcast light should not all be treated as the same problem.

### Input

- Original image.
- Scene analysis record.
- Sky mask.
- Mountain visibility classification.
- Lighting estimate.
- Optional photographer or studio weather notes.

### Output

- Weather type: `fog`, `rain`, `haze`, `overcast`, `cloudy`, `mixed`, or `unknown`.
- Severity score.
- Recoverability score.
- Recommended recovery strategy.
- Failure risk flags.

### Recommended AI Model

- Image classification model trained on weather conditions.
- Vision-language model for descriptive weather assessment.
- Contrast and visibility estimator.
- Atmospheric haze estimator.

Candidate model families:

- Weather classification.
- Image quality assessment.
- Visibility estimation.
- Vision-language reasoning.

### Possible Failure Cases

- Mixed weather conditions.
- Artificial studio lighting changes perceived weather.
- Heavy editing already applied before upload.
- Rain streaks are too subtle or too severe.
- Fog, haze, and overexposure are confused.
- Weather is recoverable but composition is not.

## Stage 9: Sky Recovery

### Purpose

Restore a natural Lijiang blue sky while preserving the couple and foreground.

The result should look like a real good-weather shooting day, not a fantasy sky replacement.

### Input

- Original image.
- Protected couple mask.
- Sky mask.
- Horizon estimate.
- Weather classification.
- Lighting estimate.
- Lijiang sky reference constraints.

### Output

- Recovered sky candidate.
- Sky blend mask.
- Sky realism score.
- Edge quality score.
- Generation metadata.

### Recommended AI Model

- Controlled image generation model with inpainting support.
- Sky replacement model.
- Image harmonization model.
- Edge-aware blending model.

Candidate model families:

- Masked inpainting.
- Control-guided diffusion.
- Sky replacement and harmonization.
- Reference-guided generation.

### Possible Failure Cases

- Sky appears too saturated or artificial.
- Clouds do not match Lijiang altitude and atmosphere.
- Sky leaks into veil, hair, dress, or face.
- Skyline edges are harsh or blurred.
- Lighting direction conflicts with the recovered sky.
- Reflections or wet surfaces are not updated consistently.

## Stage 10: Mountain Recovery

### Purpose

Restore or reconstruct Jade Dragon Snow Mountain in a plausible and natural way.

Mountain recovery must respect the original camera angle, composition, haze, depth, and protected couple region.

### Input

- Original image.
- Protected couple mask.
- Sky recovery candidate.
- Mountain candidate region.
- Horizon estimate.
- Foreground and occlusion masks.
- Jade Dragon Snow Mountain reference constraints.
- Weather classification.

### Output

- Mountain recovery candidate.
- Mountain blend mask.
- Mountain placement metadata.
- Mountain realism score.
- Plausibility status.

### Recommended AI Model

- Reference-guided inpainting model.
- Landmark-aware visual retrieval system.
- Depth-aware compositing model.
- Image harmonization model.

Candidate model families:

- Controlled diffusion inpainting.
- Visual reference retrieval.
- Landmark-specific reconstruction.
- Depth-aware image composition.

### Possible Failure Cases

- Mountain appears geographically wrong.
- Mountain is too sharp for atmospheric distance.
- Mountain scale does not match lens perspective.
- Mountain overlaps protected couple region.
- Mountain conflicts with foreground trees, buildings, or props.
- Mountain is added when the original camera direction makes it implausible.
- Output looks like a postcard background rather than a real wedding photo.

## Stage 11: Lighting Recovery

### Purpose

Adjust lighting so the recovered environment and original couple feel like one photograph.

The system may harmonize global illumination, haze, contrast, and shadow softness, but it must not relight the couple in a way that changes identity or clothing detail.

### Input

- Original image.
- Protected couple mask.
- Sky recovery candidate.
- Mountain recovery candidate.
- Lighting estimate.
- Weather classification.

### Output

- Lighting-adjusted candidate.
- Global tone adjustment parameters.
- Local background adjustment parameters.
- Lighting consistency score.

### Recommended AI Model

- Image harmonization model.
- Illumination estimation model.
- Exposure and contrast correction model.
- Optional intrinsic image decomposition model.

Candidate model families:

- Image harmonization.
- Relighting estimation.
- Color and tone transfer.
- Intrinsic decomposition.

### Possible Failure Cases

- Couple appears pasted onto the recovered background.
- Skin tone shifts unnaturally.
- Dress loses texture or becomes overexposed.
- Suit shadows become crushed.
- Background is too bright compared with foreground.
- Recovered sky suggests sunlight that does not match original shadows.

## Stage 12: Color Matching

### Purpose

Match the final image color palette so the recovery feels like professional wedding post-production.

This stage should produce a natural commercial look while preserving skin tones, clothing color, and studio style.

### Input

- Lighting-adjusted candidate.
- Original image.
- Protected couple mask.
- Studio style constraints when available.
- Lijiang good-weather reference color targets.

### Output

- Color-matched candidate.
- Color correction parameters.
- Skin tone preservation score.
- Background color harmony score.

### Recommended AI Model

- Color transfer model.
- Image harmonization model.
- Skin tone preservation checker.
- Perceptual image quality model.

Candidate model families:

- Color grading.
- Reference-based color transfer.
- Perceptual quality assessment.
- Skin tone analysis.

### Possible Failure Cases

- Skin tone becomes too warm, pale, red, or gray.
- Dress color shifts.
- Suit color shifts.
- Blue sky dominates the image unnaturally.
- Mountain snow becomes too blue or too white.
- Album consistency differs from the studio's editing style.

## Stage 13: Quality Check

### Purpose

Decide whether the recovered image is safe for human review, should be regenerated, or must be sent to manual retouching.

Quality check is a gate, not a decoration. No image should be eligible for approval if the couple is changed or if the recovery looks obviously artificial.

### Input

- Original image.
- Final recovered candidate.
- Protected couple mask.
- Stage-level confidence scores.
- Generation metadata.
- Model and config versions.

### Output

- Quality report.
- Pass, warning, fail, or manual-review-required status.
- Subject preservation score.
- Face preservation score.
- Clothing preservation score.
- Mask edge score.
- Sky realism score.
- Mountain plausibility score.
- Lighting consistency score.
- Color harmony score.
- Commercial usability score.
- Failure reason codes when applicable.

### Recommended AI Model

- Face verification model.
- Perceptual similarity model focused on protected regions.
- Image quality assessment model.
- Artifact detection model.
- Vision-language critique model.
- Optional human review classifier trained on studio approval data.

Candidate model families:

- Face embedding comparison.
- Perceptual similarity.
- No-reference image quality assessment.
- AI artifact detection.
- Visual question answering.

### Possible Failure Cases

- Automated score passes an image that looks fake to human reviewers.
- Quality model misses subtle face or clothing drift.
- Quality model penalizes valid studio style.
- Low-resolution originals make preservation comparison unreliable.
- Model cannot judge local geographic accuracy.
- Conflicting scores require human review.

## Stage 14: Output

### Purpose

Deliver a traceable, reviewable recovery result for studio production use.

The output is not considered final customer delivery until approved by a human studio operator.

### Input

- Final recovered candidate.
- Quality report.
- Original image reference.
- Review status.
- Model and config metadata.

### Output

- Studio-review image.
- Preview thumbnail.
- Before/after comparison asset.
- Audit metadata.
- Export-ready file after approval.
- Workflow status: `ready_for_review`, `approved`, `rejected`, `needs_manual_work`, or `exported`.

### Recommended AI Model

No new AI model is required at this stage.

Recommended supporting tools:

- Image exporter.
- Metadata writer.
- Audit logger.
- Thumbnail generator.

### Possible Failure Cases

- Export color profile mismatch.
- Output resolution does not match studio requirements.
- Metadata is incomplete.
- Wrong candidate is exported.
- Human review status is skipped.
- Output filename conflicts with studio workflow.

## Acceptance Criteria

Weather Recovery V1 is acceptable when:

- The original image is preserved and never overwritten.
- The bride and groom remain visually unchanged.
- Face, body, pose, clothing, veil, bouquet, jewelry, and hands are protected.
- The sky is recovered naturally and fits the scene.
- Jade Dragon Snow Mountain is restored only when plausible.
- Mountain scale, haze, placement, and perspective feel believable.
- Lighting and color match the original scene.
- The final image looks like professional wedding post-production, not AI art.
- Quality checks produce clear pass, warning, fail, or manual review decisions.
- Every output is traceable to the input image, model version, config version, and review decision.
- Human review is required before final export.

## Success Metrics

### Production Metrics

- Average processing time per image.
- Queue wait time.
- Generation success rate.
- Regeneration rate.
- Manual review rate.
- Export success rate.

### Quality Metrics

- Subject preservation pass rate.
- Face preservation pass rate.
- Clothing preservation pass rate.
- Mask edge defect rate.
- Sky realism score.
- Mountain plausibility score.
- Lighting consistency score.
- Color harmony score.
- Commercial usability score.

### Business Metrics

- Studio operator approval rate.
- Manual retouching time saved per image.
- Weather-affected image recovery rate.
- Rejection rate by failure reason.
- Repeat studio usage.
- Customer complaint rate after delivery.

### MVP Target Benchmarks

- 100% of approved outputs must pass subject preservation review.
- At least 60% of recoverable pilot images should be approved by studio operators.
- At least 30% manual retouching time reduction on approved outputs.
- 0 approved images with obvious face, body, pose, or clothing alteration.

## Future Improvements

- Batch album processing with consistent sky, mountain, and color style.
- Studio-specific style presets.
- Location-aware mountain reference matching by GPS or shoot location.
- Dedicated Jade Dragon Snow Mountain landmark model.
- Better veil, lace, hair, and bouquet edge protection.
- PSD or layered export for professional retouchers.
- Human feedback loop for model evaluation and retraining.
- Automated not-recoverable prediction before generation.
- Video weather recovery for short wedding clips.
- Multi-location expansion beyond Lijiang.
- Customer consent and rights workflow integrated into upload.
- Cost-aware routing between fast preview models and high-quality final models.
