# Weather Recovery Setup Guide

## Purpose

This guide describes what is required to run the first real Weather Recovery ComfyUI test from a new computer.

It documents the current repository state and the missing setup items. It does not download models, install software, or change workflow logic.

## Current Repository Root

Observed project root:

```text
D:\DWedding-AI\project
```

The runnable workflow bundle currently lives at:

```text
D:\DWedding-AI\project\workflow\comfyui\weather-recovery\v1
```

## Current Repository Review

### `workflow/`

Current status:

- `workflow/README.md` points to the Weather Recovery V1 ComfyUI workflow.
- `workflow/comfyui/weather-recovery/v1/weather_recovery_v1_api.json` exists.
- `workflow/comfyui/weather-recovery/v1/manifest.json` exists.
- `workflow/comfyui/weather-recovery/v1/README.md` exists.

Important workflow behavior:

- The workflow is mask-first.
- It requires a source image, couple-protection mask, sky mask, and mountain mask.
- It restores original couple pixels after sky recovery.
- It restores original couple pixels again after mountain recovery.
- It saves a final review candidate and debug artifacts.

### `docs/`

Current status:

- `docs/workflow/AIPipelineV1.md` defines the intended AI pipeline.
- `docs/workflow/WeatherRecoveryV1.md` defines the business workflow and quality gates.
- Supporting folders exist for architecture, operations, product, and data governance.
- This setup guide is the first zero-to-first-test setup document.

### `configs/`

Current status:

- `configs/README.md` exists.
- `configs/.env.example` exists with only generic values:
  - `APP_ENV=development`
  - `LOG_LEVEL=info`

Missing before first real test:

- Local ComfyUI path configuration.
- Local input path configuration.
- Local output path configuration.
- Model inventory configuration.
- Workflow version configuration.
- Any operator-specific paths or secrets must stay out of Git.

### `models/`

Current status:

- `models/README.md` exists.
- No model cards, model aliases, evaluation reports, or model weights are committed.
- Large model weights should not be committed to this repository unless a future storage policy explicitly allows it.

Missing before first real test:

- Approved inpainting model.
- Model file naming convention.
- Model card for the chosen checkpoint.
- Hardware and VRAM notes for the chosen model.
- Known limitations and license/usage constraints.

## Workflow Files

The current V1 workflow files are:

```text
workflow/
  comfyui/
    weather-recovery/
      v1/
        README.md
        manifest.json
        weather_recovery_v1_api.json
```

The API prompt entrypoint is:

```text
workflow/comfyui/weather-recovery/v1/weather_recovery_v1_api.json
```

## Required ComfyUI Runtime

A new computer needs a working ComfyUI installation outside this repository.

Expected local layout:

```text
D:\DWedding-AI\
  project\
  ComfyUI\
  outputs\
  references\
  models\
  dataset\
```

If the studio machine uses the original project convention instead, keep the same structure under:

```text
D:\Wedding-AI\
  project\
  ComfyUI\
  outputs\
  references\
  models\
  dataset\
```

Do not place ComfyUI runtime files, generated outputs, datasets, or large model weights inside the Git repository unless a future policy explicitly allows it.

## Required Models

### Required for the current ComfyUI JSON

The current workflow uses node `50`:

```text
CheckpointLoaderSimple
ckpt_name: weather-recovery-inpaint.safetensors
```

Before the first real test, ComfyUI must be able to load an approved photographic inpainting checkpoint with this exact filename:

```text
weather-recovery-inpaint.safetensors
```

Expected ComfyUI location:

```text
D:\DWedding-AI\ComfyUI\models\checkpoints\weather-recovery-inpaint.safetensors
```

or, if using the original project convention:

```text
D:\Wedding-AI\ComfyUI\models\checkpoints\weather-recovery-inpaint.safetensors
```

Acceptable model capability:

- High-quality photographic inpainting.
- Strong background reconstruction.
- Natural sky and distant landscape recovery.
- Good non-edited region preservation.

Preferred model family:

- Flux Kontext inpainting or FLUX Fill class model.

Acceptable first-test fallback:

- Studio-approved SDXL inpainting checkpoint, if the current ComfyUI graph remains compatible with `CheckpointLoaderSimple`.

### Not required for the current runnable JSON, but required for the full planned pipeline

These are documented in `docs/workflow/AIPipelineV1.md` but are not wired into the current V1 ComfyUI API prompt:

- GroundingDINO or equivalent open-vocabulary detector.
- SAM2 or equivalent segmentation model.
- Sky segmentation model.
- Mountain or distant-landscape segmentation model.
- Optional face verification model.
- Optional protected-region perceptual similarity model.
- Optional lighting harmonization model such as IC-Light.
- Optional color matching or LUT pipeline.

For the first real ComfyUI test, these can be manual/offline steps as long as the required masks are prepared before queuing the workflow.

## Required Custom Nodes

### Required by the current workflow JSON

The current workflow references these ComfyUI node classes:

- `LoadImage`
- `ImageToMask`
- `GrowMask`
- `CheckpointLoaderSimple`
- `CLIPTextEncode`
- `VAEEncodeForInpaint`
- `KSampler`
- `VAEDecode`
- `ImageCompositeMasked`
- `SaveImage`

Checklist before first test:

- Confirm the installed ComfyUI build provides every node listed above.
- Confirm `GrowMask` and `ImageCompositeMasked` are available in the local ComfyUI installation.
- Confirm the selected checkpoint works with `CheckpointLoaderSimple`, `CLIPTextEncode`, and `VAEEncodeForInpaint`.

### Optional or future custom nodes

If the team switches from the current checkpoint-loader graph to native Flux Kontext nodes, the model-loading section may need local ComfyUI custom nodes. That is a future adaptation and must preserve the existing safety contract:

- Keep source image immutable.
- Keep masks visible and auditable.
- Keep sky and mountain recovery as separate passes.
- Restore original couple pixels after every generative pass.

Do not change the workflow logic for the first test unless the installed model requires a loader-only adaptation.

## Required Input Images

The current workflow expects ComfyUI `LoadImage` paths relative to the ComfyUI input directory.

Required source image:

```text
ComfyUI\input\weather_recovery\input\source.png
```

Image requirements:

- Real wedding photo from the Weather Recovery MVP scope.
- Bad-weather scene: cloudy, foggy, rainy, hazy, or low-visibility.
- Bride and groom visible.
- Original file preserved separately before any test.
- PNG is expected by the current workflow path. If using JPG or another format, update only the `LoadImage` filename before queueing.

## Required Masks

The current workflow requires three masks.

Expected mask paths:

```text
ComfyUI\input\weather_recovery\masks\couple_protection_mask.png
ComfyUI\input\weather_recovery\masks\sky_recovery_mask.png
ComfyUI\input\weather_recovery\masks\mountain_recovery_mask.png
```

Mask convention:

- White means active mask area.
- Black means inactive mask area.
- Masks must match the source image dimensions exactly.
- Masks must align pixel-for-pixel with the source image.

### Couple Protection Mask

The couple-protection mask must cover:

- Bride.
- Groom.
- Faces.
- Hair.
- Veil.
- Bouquet.
- Hands.
- Dress.
- Suit.
- Jewelry.
- Shoes when visible.
- Any identity-critical accessory.
- A safety margin around all of the above.

Failure rule:

- If the mask cuts through face, hair, veil, fingers, bouquet, dress lace, suit edge, or body outline, do not run the workflow.

### Sky Recovery Mask

The sky mask should cover only the editable sky region.

It must exclude:

- Bride and groom.
- Veil.
- Hair.
- Dress.
- Suit.
- Bouquet.
- Hands.
- Foreground trees, buildings, props, and ground.
- Any area where the sky boundary is uncertain.

### Mountain Recovery Mask

The mountain mask should cover only the plausible distant mountain or horizon recovery region.

It must exclude:

- Bride and groom.
- Foreground.
- Buildings or trees that should remain real.
- Any region where Jade Dragon Snow Mountain would be compositionally impossible.

Failure rule:

- If the camera angle, horizon, foreground, or scene layout does not plausibly support Jade Dragon Snow Mountain recovery, use an empty black mountain mask or skip mountain recovery in a future workflow variant.

## Required Configuration Files

Current repository configuration is not enough for a real test.

Before testing, create local-only configuration outside committed source or in an ignored local file:

```text
APP_ENV=development
LOG_LEVEL=info
COMFYUI_ROOT=D:\DWedding-AI\ComfyUI
COMFYUI_INPUT_DIR=D:\DWedding-AI\ComfyUI\input
COMFYUI_OUTPUT_DIR=D:\DWedding-AI\ComfyUI\output
WEATHER_RECOVERY_WORKFLOW=D:\DWedding-AI\project\workflow\comfyui\weather-recovery\v1\weather_recovery_v1_api.json
WEATHER_RECOVERY_MODEL=weather-recovery-inpaint.safetensors
WEATHER_RECOVERY_VERSION=1.0.0
```

Do not commit machine-specific local configuration if it contains private paths, keys, or studio information.

## Expected Folder Structure Before First Test

Repository:

```text
D:\DWedding-AI\project\
  configs\
    .env.example
    README.md
  docs\
    SetupGuide.md
    workflow\
      AIPipelineV1.md
      WeatherRecoveryV1.md
  models\
    README.md
  workflow\
    README.md
    comfyui\
      weather-recovery\
        v1\
          README.md
          manifest.json
          weather_recovery_v1_api.json
```

ComfyUI runtime:

```text
D:\DWedding-AI\ComfyUI\
  input\
    weather_recovery\
      input\
        source.png
      masks\
        couple_protection_mask.png
        sky_recovery_mask.png
        mountain_recovery_mask.png
  models\
    checkpoints\
      weather-recovery-inpaint.safetensors
  output\
```

Project output archive:

```text
D:\DWedding-AI\outputs\
  weather_recovery_v1\
```

Reference materials:

```text
D:\DWedding-AI\references\
  jade_dragon_snow_mountain\
  lijiang_sky\
```

Dataset materials:

```text
D:\DWedding-AI\dataset\
  bad_weather\
  good_weather_reference\
  masks\
```

The `outputs`, `references`, and `dataset` folders are expected project-level folders, not Git-tracked workflow logic.

## Expected Outputs

The workflow currently saves these ComfyUI outputs:

```text
ComfyUI\output\weather_recovery_v1\review_candidate*
ComfyUI\output\weather_recovery_v1\debug_sky_pass*
ComfyUI\output\weather_recovery_v1\debug_couple_mask*
```

Output meanings:

- `review_candidate*` - final Weather Recovery candidate for studio review.
- `debug_sky_pass*` - intermediate result after sky recovery and original couple restoration.
- `debug_couple_mask*` - mask artifact for audit and troubleshooting.

The review candidate is not approved customer delivery. It must go through human review.

## First Real Test Checklist

### Repository

- [x] `workflow/comfyui/weather-recovery/v1/weather_recovery_v1_api.json` exists.
- [x] `workflow/comfyui/weather-recovery/v1/manifest.json` exists.
- [x] `workflow/comfyui/weather-recovery/v1/README.md` exists.
- [x] `docs/workflow/AIPipelineV1.md` exists.
- [x] `docs/workflow/WeatherRecoveryV1.md` exists.
- [x] `configs/.env.example` exists.
- [x] `models/README.md` exists.
- [ ] `docs/SetupGuide.md` reviewed by the operator who will run the first test.

### ComfyUI Runtime

- [ ] ComfyUI installed outside the repository.
- [ ] ComfyUI can launch on the target machine.
- [ ] ComfyUI API queue endpoint is reachable.
- [ ] Current workflow JSON can be loaded or queued.
- [ ] All required node classes are available.
- [ ] Output directory is writable.

### Models

- [ ] Approved inpainting checkpoint selected.
- [ ] Checkpoint file available in ComfyUI model directory.
- [ ] Checkpoint filename matches `weather-recovery-inpaint.safetensors`, or node `50` is updated before queueing.
- [ ] Model license and usage rights confirmed for commercial wedding production.
- [ ] Model card added under `models/` or linked from `models/README.md`.
- [ ] VRAM requirement confirmed on the target GPU.

### Input Assets

- [ ] Source wedding image selected.
- [ ] Source image copied to `ComfyUI\input\weather_recovery\input\source.png`.
- [ ] Original source image preserved outside the working test copy.
- [ ] Source image dimensions recorded.
- [ ] Image is in MVP scope: real couple, bad weather, plausible scenic recovery.

### Masks

- [ ] Couple-protection mask created.
- [ ] Couple-protection mask covers all identity-critical pixels plus safety margin.
- [ ] Sky recovery mask created.
- [ ] Sky mask excludes couple and foreground.
- [ ] Mountain recovery mask created.
- [ ] Mountain mask excludes couple and foreground.
- [ ] Mountain placement is plausible for the image.
- [ ] All masks match source image dimensions exactly.
- [ ] Masks have been visually inspected before queueing.

### Configuration

- [ ] Local ComfyUI root path recorded.
- [ ] Local input and output paths recorded.
- [ ] Workflow file path recorded.
- [ ] Model filename recorded.
- [ ] Workflow version recorded as `1.0.0`.
- [ ] No secrets or private studio data committed.

### Quality Review

- [ ] Compare original and output inside the expanded couple mask.
- [ ] Reject output if bride or groom identity changes.
- [ ] Reject output if face, pose, clothing, hair, veil, bouquet, jewelry, or hands change.
- [ ] Reject output if sky looks artificial or oversaturated.
- [ ] Reject output if mountain looks geographically wrong, too sharp, too large, or pasted in.
- [ ] Save final review decision with failure reasons.

## Local Verification Commands

Run these from the repository root:

```powershell
git status --short
```

```powershell
Get-Content workflow\comfyui\weather-recovery\v1\weather_recovery_v1_api.json | ConvertFrom-Json | Out-Null
Get-Content workflow\comfyui\weather-recovery\v1\manifest.json | ConvertFrom-Json | Out-Null
```

```powershell
Get-ChildItem workflow\comfyui\weather-recovery\v1
Get-ChildItem docs
Get-ChildItem configs
Get-ChildItem models
```

These commands verify repository files only. They do not verify that ComfyUI, model weights, input images, or masks exist.

## Current Missing Items Before First Real ComfyUI Test

The repository is documented enough to prepare a first test, but the test cannot run yet from repository contents alone.

Still missing:

- Working ComfyUI installation on the target computer.
- Confirmed availability of all required ComfyUI node classes.
- Approved inpainting checkpoint named or aliased as `weather-recovery-inpaint.safetensors`.
- Source wedding image at the expected ComfyUI input path.
- Couple-protection mask.
- Sky recovery mask.
- Mountain recovery mask.
- Local runtime configuration for ComfyUI paths and workflow version.
- Model card or model inventory note for the selected checkpoint.
- Human QA process for first output review.

## First Test Definition of Done

The first real Weather Recovery workflow test is complete only when:

- ComfyUI queues `weather_recovery_v1_api.json` successfully.
- The workflow produces `review_candidate*`, `debug_sky_pass*`, and `debug_couple_mask*`.
- The original source image remains unchanged.
- The couple appears unchanged in the final candidate.
- The sky recovery looks natural.
- Mountain recovery is plausible or correctly rejected.
- A human reviewer records pass, warning, fail, or manual-review-required.

