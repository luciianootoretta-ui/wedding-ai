# AI Pipeline V1

## Document Status

Version: 1.0  
Owner: AI Workflow Engineering  
Product Area: Weather Recovery  
Document Type: AI Execution Pipeline  
Audience: AI engineers, ML engineers, workflow engineers, infrastructure engineers  
Primary Market: Lijiang, China wedding photography studios

## Purpose

This document defines the first AI execution pipeline for Weather Recovery V1.

It is not a business workflow. It describes the ordered AI nodes that transform a bad-weather wedding image into a weather-recovered candidate while preserving the bride and groom exactly as photographed.

The business workflow is documented separately in `WeatherRecoveryV1.md`.

## Golden Rule

**Bride and groom must remain 100% real.**

The AI pipeline must never regenerate:

- Faces.
- Body.
- Pose.
- Clothing.
- Hair.
- Veil.
- Bouquet.
- Jewelry.
- Hands.
- Any couple-region detail that affects identity or authenticity.

The pipeline may only reconstruct environment regions outside the protected couple mask.

## Pipeline Overview

```text
Input Image
    ↓
GroundingDINO
(People Detection)
    ↓
SAM2
(Precise Couple Mask)
    ↓
Protection Mask Builder
    ↓
Sky Segmentation
    ↓
Mountain Segmentation
    ↓
Flux Kontext Inpainting
(Sky Recovery)
    ↓
Flux Kontext Inpainting
(Mountain Recovery)
    ↓
IC-Light
(Global Lighting Harmonization)
    ↓
Color Matching
    ↓
Identity Verification
    ↓
Output
```

## Runtime Assumptions

The estimates in this document are planning estimates, not service-level guarantees.

Baseline hardware assumptions:

- Single NVIDIA GPU.
- 16-24 GB VRAM for standard production preview.
- 24-48 GB VRAM for higher-resolution or multi-candidate generation.
- Input image normalized to a production working size before generation.
- Final export may require upscaling or re-compositing in a later pipeline version.

Approximate cost labels:

- Low: lightweight detection, segmentation, or comparison node.
- Medium: moderate GPU memory or image-processing cost.
- High: diffusion or inpainting generation node.
- Very high: multiple diffusion passes, high resolution, or batch candidates.

## Node 1: Input Image

### Purpose

Prepare the source image for AI execution while preserving the original file.

This node validates the image, normalizes working dimensions, extracts metadata, and creates the initial pipeline payload.

### Input

- Original wedding image.
- Optional metadata: studio ID, album ID, shoot location, shoot date, camera metadata.
- Pipeline configuration.

### Output

- Immutable original image reference.
- Working image tensor or normalized image file.
- Image dimensions.
- Color profile metadata when available.
- Pipeline job metadata.

### Recommended Model

No AI model.

Recommended utilities:

- Image decoder.
- EXIF reader.
- Color profile handler.
- Image validator.

### Why This Model Is Selected

No AI model is needed because this stage is deterministic preprocessing. Keeping this node non-generative reduces risk and preserves source integrity.

### Alternative Models

Not applicable.

### GPU Cost Estimate

None.

### Estimated Runtime

0.1-2 seconds, depending on image size and storage latency.

### Failure Cases

- Corrupted image.
- Unsupported format.
- Missing color profile.
- Extremely large image.
- Very low resolution.
- Non-wedding image.
- Multiple images incorrectly packaged as one asset.

## Node 2: GroundingDINO (People Detection)

### Purpose

Detect the bride and groom as editable-scene constraints and produce coarse person bounding boxes.

GroundingDINO is used before segmentation because text-grounded detection can target wedding-specific people concepts such as bride, groom, person, wedding couple, dress, suit, and bouquet.

### Input

- Working image.
- Text prompts such as `bride`, `groom`, `wedding couple`, `person`, `wedding dress`, `suit`.
- Detection confidence thresholds.

### Output

- Candidate bride bounding box.
- Candidate groom bounding box.
- Candidate person boxes.
- Confidence score per detection.
- Detection class labels.

### Recommended Model

GroundingDINO.

### Why This Model Is Selected

GroundingDINO supports open-vocabulary detection, which is useful for wedding scenes where the couple's clothing, pose, and composition vary widely. It can detect people and wedding-specific visual concepts without requiring a custom detector in the first MVP.

### Alternative Models

- YOLO family person detector.
- RT-DETR.
- Detectron2 Mask R-CNN.
- OWL-ViT.
- Florence-style open-vocabulary detection.
- Custom wedding-couple detector trained on studio images.

### GPU Cost Estimate

Low to medium.

### Estimated Runtime

0.5-3 seconds per image on a modern GPU.

### Failure Cases

- Bride or groom missed due to fog, backlighting, or unusual pose.
- Bystanders detected as the couple.
- White dress merges into gray sky.
- Groom in dark suit merges into dark foreground.
- Bouquet or veil misdetected as a person.
- Multiple couples in one image.
- Boxes are too loose and include too much background.

## Node 3: SAM2 (Precise Couple Mask)

### Purpose

Convert coarse people detections into precise masks for bride and groom protection.

SAM2 receives person boxes or points from GroundingDINO and produces high-quality segmentation masks for the couple.

### Input

- Working image.
- GroundingDINO person boxes.
- Optional positive and negative points.
- Segmentation thresholds.

### Output

- Bride mask.
- Groom mask.
- Combined couple mask.
- Mask confidence.
- Multiple mask candidates when uncertain.

### Recommended Model

SAM2.

### Why This Model Is Selected

SAM2 provides strong promptable segmentation and can produce detailed object masks from bounding boxes or points. It is suitable for an MVP pipeline because it can be combined with GroundingDINO without training a wedding-specific segmentation model first.

### Alternative Models

- SAM.
- HQ-SAM.
- FastSAM.
- SegFormer.
- Mask2Former.
- MODNet or other portrait matting models.
- Custom human parsing model.

### GPU Cost Estimate

Medium.

### Estimated Runtime

1-5 seconds per image, depending on resolution and number of prompts.

### Failure Cases

- Veil transparency is not captured.
- Hair edges are incomplete.
- Fingers, bouquet, lace, or dress train are missed.
- Mask leaks into sky or mountain region.
- Couple overlap creates merged masks.
- SAM2 selects only clothing but misses face or hands.
- Mask is too tight for safe inpainting.

## Node 4: Protection Mask Builder

### Purpose

Create the final locked protection mask used by every generative node.

This node expands and validates the SAM2 mask so inpainting cannot alter the couple.

### Input

- Bride mask.
- Groom mask.
- GroundingDINO boxes.
- Working image.
- Optional face boxes and human parsing masks.
- Safety expansion settings.

### Output

- Final protection mask.
- Dilated safety mask.
- Inpainting exclusion mask.
- Edge-risk map.
- Couple-lock confidence score.

### Recommended Model

Hybrid deterministic and AI-assisted mask builder:

- Morphological dilation and erosion.
- Edge detection.
- Optional face detector.
- Optional human parsing model.
- Optional portrait matting model for hair and veil refinement.

### Why This Model Is Selected

The protection mask should be conservative and auditable. A hybrid approach gives engineers deterministic control while using AI only where it improves fine boundaries.

### Alternative Models

- Pure SAM2 mask expansion.
- Human parsing only.
- Portrait matting only.
- Manual retoucher-provided mask.
- Custom wedding-subject protection model.

### GPU Cost Estimate

Low to medium.

### Estimated Runtime

0.2-3 seconds per image.

### Failure Cases

- Safety expansion hides too much recoverable background.
- Mask does not include veil, bouquet, or dress train.
- Mask includes background fog, preventing natural blending.
- Face detector misses profile or backlit face.
- Hair and veil edges remain unsafe.
- Inpainting mask accidentally overlaps protected couple pixels.

## Node 5: Sky Segmentation

### Purpose

Detect the sky region that can be recovered.

The sky mask must exclude the couple and foreground objects while preserving natural skyline boundaries.

### Input

- Working image.
- Protection mask.
- Scene metadata when available.
- Optional horizon estimate.

### Output

- Sky segmentation mask.
- Sky confidence score.
- Horizon estimate.
- Skyline edge map.
- Sky recovery mask excluding protected couple region.

### Recommended Model

Outdoor semantic segmentation model specialized or fine-tuned for sky segmentation.

### Why This Model Is Selected

Sky segmentation is a constrained task that benefits from semantic segmentation rather than open-ended generation. A dedicated sky mask reduces inpainting leakage and improves controllability.

### Alternative Models

- SegFormer.
- Mask2Former.
- DeepLabV3+.
- U-Net fine-tuned on sky masks.
- SAM2 prompted with sky points.
- Vision-language segmentation model.

### GPU Cost Estimate

Low to medium.

### Estimated Runtime

0.3-2 seconds per image.

### Failure Cases

- Fog is confused with sky.
- White dress or veil is classified as sky.
- Mountain snow is classified as sky.
- Reflections are classified as sky.
- Tree branches and architecture create poor sky edges.
- Small sky area makes recovery unhelpful.

## Node 6: Mountain Segmentation

### Purpose

Detect visible or plausible Jade Dragon Snow Mountain regions and define the mountain recovery area.

This node determines where mountain recovery can occur without violating composition, geography, or the protected couple mask.

### Input

- Working image.
- Sky mask.
- Protection mask.
- Horizon estimate.
- Optional shoot location metadata.
- Optional Jade Dragon Snow Mountain reference constraints.

### Output

- Mountain visibility status.
- Existing mountain mask when visible.
- Candidate mountain recovery mask when hidden.
- Placement constraints.
- Mountain recovery confidence score.

### Recommended Model

Hybrid mountain segmentation and landmark-aware region proposal:

- Semantic segmentation for distant landscape.
- Vision-language classification for mountain visibility.
- Optional visual retrieval against Jade Dragon Snow Mountain references.

### Why This Model Is Selected

Jade Dragon Snow Mountain recovery is both visual and geographic. A hybrid node reduces the risk of placing a generic or implausible mountain into the background.

### Alternative Models

- SAM2 prompted on candidate mountain region.
- Mask2Former.
- Custom Jade Dragon Snow Mountain segmentation model.
- CLIP-style visual retrieval.
- Geo-aware landmark recognition model.
- Manual mountain placement mask.

### GPU Cost Estimate

Medium.

### Estimated Runtime

1-5 seconds per image.

### Failure Cases

- Mountain is fully hidden and placement is speculative.
- Wrong ridge line is detected.
- Trees or buildings are classified as mountain.
- Mountain region conflicts with foreground objects.
- Camera angle is not compatible with Jade Dragon Snow Mountain.
- Mountain mask overlaps the protected couple region.
- Existing mountain is too faint for reliable segmentation.

## Node 7: Flux Kontext Inpainting (Sky Recovery)

### Purpose

Recover or replace the bad-weather sky with a natural blue Lijiang sky.

This node edits only the sky recovery mask and must preserve all protected couple pixels.

### Input

- Working image.
- Sky recovery mask.
- Protection mask as negative edit constraint.
- Weather classification or prompt context.
- Lijiang sky style constraints.
- Optional reference sky image.

### Output

- Sky-recovered candidate image.
- Inpainting metadata.
- Prompt or conditioning record.
- Sky generation confidence score.

### Recommended Model

Flux Kontext Inpainting.

### Why This Model Is Selected

Flux Kontext is selected for context-aware image editing and inpainting where the output must blend naturally with the original photograph. It is suitable for controlled environmental reconstruction while maintaining non-edited regions.

### Alternative Models

- FLUX.1 Fill.
- Stable Diffusion XL inpainting.
- Stable Diffusion 3 inpainting.
- Adobe-style sky replacement pipeline.
- LaMa for non-semantic inpainting.
- Custom sky replacement and harmonization model.

### GPU Cost Estimate

High.

### Estimated Runtime

8-45 seconds per candidate, depending on resolution, steps, sampler, and GPU.

### Failure Cases

- Sky becomes too saturated or fantasy-like.
- Clouds do not match Lijiang atmosphere.
- Inpainting bleeds into veil, hair, or dress.
- Horizon edge is unnatural.
- Wet ground or reflections are inconsistent.
- New sky implies lighting that does not match the couple.
- Multiple generated candidates have inconsistent style.

## Node 8: Flux Kontext Inpainting (Mountain Recovery)

### Purpose

Restore or reconstruct Jade Dragon Snow Mountain behind the couple when compositionally plausible.

This node must recover the mountain as part of the real environment, not as a decorative fantasy background.

### Input

- Sky-recovered candidate image.
- Mountain recovery mask.
- Protection mask as negative edit constraint.
- Mountain placement constraints.
- Optional Jade Dragon Snow Mountain reference image.
- Haze and depth constraints.

### Output

- Mountain-recovered candidate image.
- Mountain inpainting metadata.
- Placement and reference metadata.
- Mountain plausibility score.

### Recommended Model

Flux Kontext Inpainting.

### Why This Model Is Selected

Flux Kontext is selected because mountain recovery needs context-aware generation that respects existing sky, foreground, depth, and horizon. A single contextual inpainting model can reconstruct distant scenery while blending into the image.

### Alternative Models

- FLUX.1 Fill.
- Stable Diffusion XL inpainting with ControlNet.
- Stable Diffusion 3 inpainting.
- Reference-guided diffusion pipeline.
- Manual compositing with licensed mountain plates.
- Custom Jade Dragon Snow Mountain generator.

### GPU Cost Estimate

High to very high.

### Estimated Runtime

10-60 seconds per candidate, depending on resolution, conditioning, and number of attempts.

### Failure Cases

- Mountain looks geographically incorrect.
- Mountain scale is unrealistic.
- Snow texture looks synthetic.
- Mountain is too sharp for the atmospheric distance.
- Mountain overlaps protected couple pixels.
- Mountain conflicts with foreground trees or buildings.
- Mountain recovery is attempted when the camera angle is implausible.

## Node 9: IC-Light (Global Lighting Harmonization)

### Purpose

Harmonize the recovered environment with the original wedding photograph.

This node adjusts global lighting and background illumination so sky, mountain, foreground, and couple feel like one photograph.

### Input

- Mountain-recovered candidate image.
- Original image.
- Protection mask.
- Background editable mask.
- Lighting direction and exposure estimates.

### Output

- Lighting-harmonized candidate.
- Lighting adjustment metadata.
- Foreground/background consistency score.

### Recommended Model

IC-Light.

### Why This Model Is Selected

IC-Light is selected for image relighting and illumination harmonization. It can help align generated sky and mountain lighting with the original scene while supporting a controlled production pipeline.

### Alternative Models

- Intrinsic image decomposition model.
- Retinex-based illumination correction.
- HDRNet-style image enhancement.
- Diffusion-based relighting.
- Traditional color and exposure harmonization.
- Manual retouching pass.

### GPU Cost Estimate

Medium to high.

### Estimated Runtime

3-20 seconds per image, depending on resolution and implementation.

### Failure Cases

- Couple is unintentionally relit.
- Skin tones shift.
- Dress highlights clip.
- Suit shadows lose detail.
- Background becomes brighter than physically plausible.
- Original rainy or foggy foreground still conflicts with sunny sky.
- Lighting direction contradicts original shadows.

## Node 10: Color Matching

### Purpose

Match colors across original and AI-recovered regions so the final image feels like professional wedding post-production.

This node should protect skin tones and clothing while harmonizing sky, mountain, and background.

### Input

- Lighting-harmonized candidate.
- Original image.
- Protection mask.
- Background mask.
- Optional studio color style profile.
- Optional Lijiang good-weather reference palette.

### Output

- Color-matched candidate.
- Color correction metadata.
- Skin tone preservation score.
- Background color harmony score.

### Recommended Model

Hybrid color matching:

- Reference-based color transfer.
- LUT or tone-curve adjustment.
- Skin-tone protected color correction.
- Optional lightweight image harmonization model.

### Why This Model Is Selected

Color matching should be stable, predictable, and easy to audit. A hybrid deterministic approach avoids unnecessary generative edits while still supporting studio style consistency.

### Alternative Models

- Reinhard color transfer.
- Histogram matching.
- 3D LUT pipeline.
- Neural color harmonization.
- CLIP-guided color style matching.
- Manual color grading.

### GPU Cost Estimate

Low to medium.

### Estimated Runtime

0.2-5 seconds per image.

### Failure Cases

- Skin tone changes.
- Dress becomes blue, gray, or overexposed.
- Suit loses color detail.
- Sky blue dominates the image.
- Mountain snow becomes unnaturally cyan.
- Color style does not match the rest of the album.

## Node 11: Identity Verification

### Purpose

Verify that the couple has not changed.

This is the final safety gate before the image becomes eligible for human studio review.

### Input

- Original image.
- Color-matched candidate.
- Protection mask.
- Face regions.
- Clothing and body regions when available.

### Output

- Identity preservation score.
- Face similarity score.
- Protected-region perceptual similarity score.
- Clothing preservation score.
- Pass, warning, or fail decision.
- Failure reason codes.

### Recommended Model

Hybrid identity verification:

- Face embedding comparison model.
- Protected-region perceptual similarity model.
- Structural similarity check.
- Optional vision-language critique model for visible subject drift.

### Why This Model Is Selected

No single verification model can guarantee wedding-subject preservation. A hybrid verification node checks face identity, protected-region pixels, and perceptual differences before allowing review.

### Alternative Models

- ArcFace-style face verification.
- FaceNet-style embeddings.
- LPIPS.
- SSIM or MS-SSIM.
- DINOv2 feature similarity.
- CLIP image similarity.
- Human QA only.

### GPU Cost Estimate

Low to medium.

### Estimated Runtime

0.5-5 seconds per image.

### Failure Cases

- Face is too small or turned away.
- Veil partially covers face.
- Similarity score misses clothing drift.
- Perceptual metric flags harmless background changes.
- Mask alignment error causes false failure.
- Couple is backlit or motion-blurred.
- Verification passes subtle identity damage that a human notices.

## Node 12: Output

### Purpose

Package the AI result for the business workflow review stage.

The output of this pipeline is a review candidate, not automatic customer delivery.

### Input

- Final candidate image.
- Identity verification report.
- Node metadata.
- Model versions.
- Runtime logs.
- Failure reason codes when applicable.

### Output

- AI-recovered review image.
- Preview thumbnail.
- Pipeline report.
- Model and config version record.
- Quality status: `pass`, `warning`, `fail`, or `manual_review_required`.

### Recommended Model

No AI model.

Recommended utilities:

- Image exporter.
- Metadata writer.
- Report generator.
- Audit logger.

### Why This Model Is Selected

Output packaging should be deterministic and traceable. No generation should occur after identity verification.

### Alternative Models

Not applicable.

### GPU Cost Estimate

None.

### Estimated Runtime

0.1-3 seconds per image.

### Failure Cases

- Metadata is missing.
- Wrong candidate is exported.
- Image color profile is lost.
- Preview differs from final output.
- Failed candidate is incorrectly marked as review-ready.
- Model version is not recorded.

## Pipeline Optimization Ideas

- Cache GroundingDINO detections and SAM2 masks for repeated generation attempts.
- Run sky and mountain segmentation in parallel after protection mask creation.
- Generate low-resolution preview candidates before high-resolution final candidates.
- Use dynamic routing: skip mountain recovery when mountain placement confidence is too low.
- Use conservative recovery mode for high-risk masks.
- Precompute Jade Dragon Snow Mountain reference embeddings.
- Reuse lighting and color estimates across album images.
- Batch lightweight nodes while reserving GPU priority for inpainting.
- Store all masks as reusable artifacts for manual retouching.
- Add early failure gates before expensive Flux Kontext nodes.
- Use cost-aware candidate generation: one candidate by default, three only when confidence is low.

## Future Model Upgrades

- Fine-tuned wedding-couple protection model for bride, groom, veil, dress, bouquet, and hands.
- Jade Dragon Snow Mountain landmark detector trained on local reference images.
- Location-aware mountain placement using GPS, shoot spot, and camera direction.
- Album-level sky and mountain consistency model.
- Dedicated veil and lace matting model.
- Higher-resolution inpainting model for large studio prints.
- Learned commercial usability classifier trained from studio approval data.
- Better identity preservation model for non-frontal faces.
- Video-capable weather recovery pipeline.
- Local deployment optimization for studios with private data requirements.

## ComfyUI Mapping

This mapping describes how the pipeline can be represented in ComfyUI. Exact node names may vary by installed custom node packs.

The first production workflow bundle is located at `workflow/comfyui/weather-recovery/v1/`. It is intentionally mask-first: operator-approved protection, sky, and mountain masks are required before generation, and original couple pixels are restored after every generative pass.

| Pipeline Node | ComfyUI Mapping | Notes |
| --- | --- | --- |
| Input Image | Load Image | Load original source image. |
| GroundingDINO | GroundingDINO detection node | Use text prompts for bride, groom, person, wedding couple. |
| SAM2 | SAM2 segmentation node | Use GroundingDINO boxes as prompts. |
| Protection Mask Builder | Mask expand, mask combine, mask blur, mask preview nodes | Dilate and validate couple protection mask. |
| Sky Segmentation | Semantic segmentation or sky mask node | Produce editable sky mask excluding protected couple. |
| Mountain Segmentation | SAM2, semantic segmentation, or custom mask node | Produce mountain recovery mask and placement constraints. |
| Flux Kontext Inpainting (Sky Recovery) | Flux Kontext inpainting workflow | Inpaint sky mask only; protection mask must be excluded. |
| Flux Kontext Inpainting (Mountain Recovery) | Flux Kontext inpainting workflow with reference conditioning | Inpaint mountain region with Jade Dragon Snow Mountain constraints. |
| IC-Light | IC-Light relighting node | Harmonize global lighting without changing protected couple details. |
| Color Matching | Color match, LUT, histogram, or image harmonization nodes | Apply protected skin-tone and clothing constraints. |
| Identity Verification | Face similarity, image compare, LPIPS/SSIM custom nodes | Gate the output before review. |
| Output | Save Image and metadata/report nodes | Save candidate, preview, masks, and pipeline report. |

Recommended ComfyUI graph principles:

- Keep protection mask visible and inspectable throughout the graph.
- Wire protection mask into every inpainting stage as a hard exclusion constraint.
- Save intermediate masks for debugging.
- Save every generated candidate with model, seed, prompt, and config metadata.
- Use separate branches for sky recovery and mountain recovery when testing.
- Add manual mask override inputs for studio retouching workflows.
