# Product Requirements Document

## Product

AI Wedding Production System

## MVP

Weather Recovery for Lijiang wedding images.

## Version

0.1.0

## Status

Planning

## 1. Problem

Wedding studios in Lijiang lose commercial value when bad weather hides blue sky and Jade Dragon Snow Mountain. Couples often buy a fantasy of clear scenic wedding images, but the actual shooting day may produce foggy, rainy, gray, or low-contrast photos.

Current solutions are manual, inconsistent, slow, and difficult to scale. Generic AI image tools often change faces, damage wedding clothing, create fake scenery, or fail to match lighting.

## 2. Goal

Create a studio-grade AI workflow that recovers weather-damaged wedding images while keeping the bride and groom 100% real.

## 3. Target Users

### Studio Owner

Needs higher order conversion, fewer weather-related refunds, better delivery reliability, and a premium sales story.

### Production Manager

Needs predictable throughput, quality control, review status, and batch visibility.

### Retoucher

Needs a fast tool that produces usable first drafts and reduces manual sky/mountain compositing work.

## 4. User Stories

- As a studio owner, I want to recover bad-weather photos so that I can sell scenic packages with less weather risk.
- As a retoucher, I want the couple protected from AI changes so that I do not need to manually repair identity damage.
- As a production manager, I want each image scored and flagged so that my team reviews risky outputs first.
- As a retoucher, I want before/after comparison so that I can quickly approve or reject a result.
- As a studio owner, I want consistent Lijiang scenery so that outputs match my brand and customer expectations.

## 5. MVP Functional Requirements

### 5.1 Image Intake

- Accept common studio image formats: JPG and PNG for MVP.
- Preserve original file.
- Store upload metadata: studio, album, shoot date, location tag, operator, image size, color profile when available.
- Support single-image upload first.
- Design data model for future batch upload.

### 5.2 Scene Analysis

The system should identify:

- Bride and groom.
- Hair, veil, dress, suit, bouquet, hands, and visible skin regions.
- Sky region.
- Horizon and mountain candidate region.
- Foreground and background separation.
- Weather condition: fog, rain, haze, overcast, low visibility.
- Lighting direction and color temperature.

### 5.3 Identity and Subject Protection

- Generate high-confidence subject masks.
- Lock protected regions during generation.
- Detect unwanted changes in protected regions after generation.
- Reject or flag images when subject preservation confidence is below threshold.

### 5.4 Sky Recovery

- Replace or restore gray/cloudy sky with realistic blue sky.
- Preserve natural perspective and horizon relationship.
- Avoid overly saturated, tropical, or non-Lijiang-looking skies.
- Support subtle cloud variation.

### 5.5 Jade Dragon Snow Mountain Recovery

- Add or restore Jade Dragon Snow Mountain only where plausible.
- Use location-aware mountain references.
- Match camera angle, lens perspective, haze, and scale.
- Avoid placing mountain through the couple or impossible foreground objects.
- Support conservative recovery when mountain visibility is uncertain.

### 5.6 Lighting Match

- Adjust global tone, contrast, haze, and color temperature.
- Match recovered sky and mountain with existing foreground.
- Avoid artificial rim light or dramatic shadows not supported by the original image.
- Keep skin tones natural.

### 5.7 Output Generation

- Produce one to three candidate recoveries per image.
- Store output version history.
- Include generation settings and quality scores.
- Export studio-ready JPG in MVP.
- Design for future layered PSD or TIFF export.

### 5.8 Review Workflow

- Show original and recovered image.
- Allow approve, reject, and needs manual work statuses.
- Capture operator notes.
- Track reason codes for rejection.

### 5.9 Quality Scoring

Score each output on:

- Subject preservation.
- Mask edge quality.
- Sky realism.
- Mountain realism.
- Lighting consistency.
- Overall commercial usability.

### 5.10 Audit and Traceability

- Store original image reference.
- Store output version.
- Store model version.
- Store prompt/config version if used.
- Store operator decision.
- Store timestamps for upload, generation, review, and export.

## 6. Non-Functional Requirements

### Performance

- MVP target: first preview within 60-180 seconds per image, depending on model path.
- Future target: batch throughput suitable for studio album production.

### Reliability

- Failed jobs must be recoverable.
- Original files must never be overwritten.
- Outputs must be versioned.

### Security

- Studio data must be isolated by tenant.
- Original and output images must be private by default.
- Access should be role-based in production.

### Scalability

- System should separate upload, analysis, generation, scoring, review, and export.
- Long-running image tasks should be asynchronous.
- Architecture should support GPU worker scaling.

### Compliance and Trust

- Studios must have rights to upload and process images.
- Customer consent workflow should be supported before commercial launch.
- Sensitive personal images require strict storage and retention policies.

## 7. MVP Acceptance Criteria

The MVP is accepted when:

- A studio can process a real bad-weather wedding image.
- The couple is preserved with no obvious identity or clothing changes.
- Blue sky is restored naturally.
- Jade Dragon Snow Mountain is restored or enhanced plausibly.
- Lighting is coherent enough for professional review.
- The operator can approve or reject the result.
- All outputs are traceable to original input and model/config version.

## 8. Metrics

### Product Metrics

- Percentage of outputs approved by studio operators.
- Average manual retouching time saved per image.
- Rejection rate by failure reason.
- Average turnaround time.
- Repeat studio usage.

### Quality Metrics

- Subject preservation pass rate.
- Mask edge defect rate.
- Mountain realism score.
- Lighting consistency score.
- Customer complaint rate after delivery.

### Business Metrics

- Weather-affected order recovery rate.
- Revenue saved or generated per studio.
- Studio retention.
- Average images processed per paid studio.

## 9. Risks

- AI changes the couple.
- Mountain placement looks fake.
- Weather recovery creates inconsistent album style.
- Studios expect full automation too early.
- Dataset lacks enough paired bad/good Lijiang examples.
- Customer consent and data governance are underdeveloped.

## 10. Open Questions

- Will studios prefer cloud SaaS, local deployment, or hybrid processing?
- What output format is required for real retouching teams: JPG only, TIFF, or PSD?
- How much mountain variation is acceptable before customers notice mismatch?
- What legal consent language is required for commercial AI retouching in the target market?
- What price model works best: per image, per album, monthly subscription, or studio package?

