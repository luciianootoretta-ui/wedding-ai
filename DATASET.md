# Dataset Strategy

## 1. Dataset Goal

Build a legally permissioned, Lijiang-specific dataset that enables reliable Weather Recovery while protecting real couples and supporting measurable product quality.

The dataset must help the system learn:

- What real Lijiang wedding images look like.
- How Jade Dragon Snow Mountain appears from common shooting locations.
- How weather affects visibility, color, haze, and lighting.
- How to preserve bride and groom identity while changing only the environment.

## 2. Dataset Principles

- Use permissioned data only.
- Preserve original files.
- Track source, consent, and usage rights.
- Separate training, validation, test, and demo sets.
- Never use customer images without documented rights.
- Prioritize real production conditions over perfect portfolio images.
- Include failure cases, not only beautiful examples.

## 3. Dataset Categories

### 3.1 Bad-Weather Wedding Images

Images affected by:

- Fog.
- Rain.
- Haze.
- Heavy cloud.
- Flat gray sky.
- Low mountain visibility.
- Washed-out background.

These are the core MVP inputs.

### 3.2 Good-Weather Wedding Images

Images with:

- Blue sky.
- Visible Jade Dragon Snow Mountain.
- Natural Lijiang lighting.
- Similar locations and camera angles to bad-weather images.

These support reference matching, evaluation, and style targets.

### 3.3 Mountain Reference Library

A curated library of Jade Dragon Snow Mountain references:

- Multiple angles.
- Multiple focal lengths.
- Different seasons.
- Different snow visibility.
- Different haze levels.
- Different times of day.

This should be location-tagged whenever possible.

### 3.4 Sky Reference Library

Lijiang-appropriate sky references:

- Clear blue.
- Light clouds.
- High-altitude haze.
- Morning light.
- Afternoon light.
- Post-rain clarity.

Avoid skies that look tropical, coastal, desert-like, or fantasy-styled.

### 3.5 Segmentation and Mask Dataset

Annotated masks for:

- Bride.
- Groom.
- Face.
- Hair.
- Veil.
- Dress.
- Suit.
- Bouquet.
- Hands.
- Sky.
- Mountain/background.
- Foreground objects.

High-quality subject masks are essential because the couple must remain real.

### 3.6 Evaluation Dataset

A locked set of representative images used only for evaluation.

It should include:

- Easy recovery cases.
- Medium recovery cases.
- Hard recovery cases.
- Not-recoverable cases.
- Different clothing colors.
- Complex veils and hair.
- Backlit images.
- Low-resolution images.
- Images with mountain area blocked by people or props.

## 4. Metadata Schema

Recommended metadata:

- Asset ID.
- Studio ID.
- Album ID.
- Photographer ID if available.
- Shoot date.
- Location name.
- GPS coordinates if available.
- Weather condition.
- Visibility level.
- Time of day.
- Camera/lens metadata if available.
- Original format.
- Image dimensions.
- Consent status.
- Usage rights.
- Annotation status.
- Dataset split.
- Quality notes.

## 5. Labeling Plan

### Stage 1: Basic Labels

- Weather condition.
- Mountain visible: yes/no/partial.
- Sky type.
- Recoverability rating.
- Commercial quality rating.

### Stage 2: Segmentation Labels

- Bride and groom masks.
- Sky masks.
- Mountain/background region.
- Difficult edge regions.

### Stage 3: Quality Labels

Human reviewers score generated outputs:

- Couple unchanged.
- Edge quality.
- Sky realism.
- Mountain realism.
- Lighting consistency.
- Overall approval.

### Stage 4: Failure Labels

Capture rejection reasons:

- Couple changed.
- Veil/hair damaged.
- Dress damaged.
- Fake sky.
- Fake mountain.
- Lighting mismatch.
- Low resolution.
- Impossible composition.
- Manual retouch required.

## 6. Data Collection Sources

Potential sources:

- Partner wedding studios.
- Internal test shoots.
- Licensed scenic photography.
- Mountain and sky reference shoots.
- Public data only when rights clearly allow commercial use.

Do not rely on scraped customer images.

## 7. Consent and Rights

Before commercial use, every real wedding image should have:

- Studio permission.
- Couple consent where required.
- Clear allowed use: product testing, model evaluation, training, demo, or marketing.
- Retention period.
- Deletion process.

Recommended rights levels:

- Evaluation only.
- Internal development.
- Model training.
- Product demo.
- Marketing approved.

## 8. Dataset Splits

Suggested split:

- Training: 70%.
- Validation: 15%.
- Test: 15%.

Important:

- Keep images from the same couple or album in only one split.
- Keep the evaluation set stable.
- Keep a separate studio pilot benchmark set.

## 9. Quality Rubric

### 5 - Studio Approved

Natural, commercially usable, no visible couple damage.

### 4 - Minor Manual Polish

Good recovery with small retouching needs.

### 3 - Usable Reference Only

Directionally useful but not delivery-ready.

### 2 - Poor

Obvious AI artifacts, lighting issues, or weak scenic recovery.

### 1 - Fail

Couple changed, mountain fake, image damaged, or not recoverable.

## 10. Dataset Risks

- Too few real bad-weather images.
- Images without proper rights.
- Bias toward portfolio-quality photos.
- Insufficient hard cases.
- Mountain references that do not match real shooting locations.
- Label inconsistency between reviewers.
- Privacy mishandling.

## 11. Dataset Milestones

### Initial Research Set

- 100-300 bad-weather wedding images.
- 100-300 good-weather references.
- 50-100 mountain references.
- 50-100 sky references.

### MVP Evaluation Set

- 200 locked test images.
- Balanced by weather type and difficulty.
- Fully reviewed with output quality labels.

### Commercial Dataset

- Thousands of permissioned images.
- Multiple studios.
- Multiple seasons.
- Strong consent and deletion processes.

