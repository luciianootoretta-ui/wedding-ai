# Weather Recovery V1 ComfyUI Workflow

## Purpose

This bundle defines the first production-ready ComfyUI workflow for the Weather Recovery MVP.

The workflow produces a review candidate for Lijiang wedding photos affected by cloudy, foggy, rainy, or hazy weather. It recovers a natural sky and, when plausible, Jade Dragon Snow Mountain while preserving the real bride and groom.

## Production Decision

V1 is mask-first.

The workflow does not trust generation to protect the couple by itself. A human-approved couple-protection mask is required before any generation step runs. After sky recovery and again after mountain recovery, the original source pixels are composited back over the protected couple region.

This is intentionally conservative because the commercial rule is strict: bride and groom identity, pose, clothing, veil, bouquet, hair, jewelry, and hands must remain real.

## Files

- `weather_recovery_v1_api.json` - ComfyUI API prompt for queue execution.
- `manifest.json` - Workflow contract, required inputs, required nodes, model slot, outputs, and quality gates.
- `README.md` - Operator and engineering runbook.

## Required Inputs

Place these files where the ComfyUI workflow can load them, or replace the file names in nodes `10`, `20`, `30`, and `40` before queuing.

| Input | Node | Requirement |
| --- | --- | --- |
| `weather_recovery/input/source.png` | `10` | Immutable original wedding image. |
| `weather_recovery/masks/couple_protection_mask.png` | `20` | White mask over bride, groom, face, body, hair, veil, bouquet, hands, dress, suit, jewelry, and safety margin. |
| `weather_recovery/masks/sky_recovery_mask.png` | `30` | White editable sky region. Must exclude couple and foreground. |
| `weather_recovery/masks/mountain_recovery_mask.png` | `40` | White editable distant mountain or horizon region. Must exclude couple and foreground. |

Mask convention: white means active mask area, black means inactive.

## Model Slot

Node `50` loads `weather-recovery-inpaint.safetensors` through `CheckpointLoaderSimple`.

Use this file name as a local alias for the studio-approved inpainting model. The preferred production model is a Flux Kontext or FLUX Fill class inpainting model. If the installed ComfyUI environment uses a different Flux loader graph, keep the workflow contract and safety nodes intact while adapting only the model-loading and sampler section.

## Workflow Stages

1. Load the source image and three approved masks.
2. Convert the couple-protection image to a mask and expand it by 24 pixels.
3. Inpaint the sky region with a natural Lijiang good-weather prompt.
4. Restore the original couple pixels over the sky candidate.
5. Inpaint the mountain region with Jade Dragon Snow Mountain constraints.
6. Restore the original couple pixels over the mountain candidate.
7. Save the final review candidate and debug artifacts.

## Safety Gates

Before running:

- The source image must be preserved unchanged.
- The couple-protection mask must include every identity-critical pixel.
- The sky mask and mountain mask must not touch the bride, groom, veil, dress, suit, bouquet, hair, hands, or jewelry.
- The mountain mask must only be used when the camera angle and composition make Jade Dragon Snow Mountain plausible.

After running:

- Compare the original and output inside the expanded couple mask.
- Reject any candidate with face, pose, clothing, hand, veil, bouquet, or hair drift.
- Reject any candidate where the sky looks artificial, oversaturated, or mismatched to the lighting.
- Reject any candidate where the mountain appears too sharp, too large, geographically generic, or pasted in.
- Human studio review is required before export.

## Output Contract

The workflow saves:

- `weather_recovery_v1/review_candidate*` - final candidate for review.
- `weather_recovery_v1/debug_sky_pass*` - intermediate sky candidate after couple restoration.
- `weather_recovery_v1/debug_couple_mask*` - mask preview for audit.

The review candidate is not a customer-delivery file. It is eligible for studio review only.

## Adaptation Notes

Different ComfyUI installations may use different node graphs for Flux Kontext or FLUX Fill. The production invariant is more important than the loader implementation:

- Keep the source image immutable.
- Keep the couple-protection mask visible and auditable.
- Keep sky and mountain generation in separate passes.
- Restore original couple pixels after every generative pass.
- Save debug artifacts for traceability.

If an installed model requires a native Flux loader instead of `CheckpointLoaderSimple`, replace nodes `50`, `60`, `61`, `62`, `63`, `64`, `70`, `71`, `72`, `73`, and `74` with the local equivalent while preserving nodes `10`, `20`, `21`, `22`, `30`, `31`, `40`, `41`, `65`, `75`, `80`, `81`, and `82`.

