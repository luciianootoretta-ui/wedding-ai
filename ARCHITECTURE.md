# Architecture

## 1. Architecture Goal

Create a scalable AI image production system that supports Weather Recovery first and can later expand into broader wedding production workflows.

The architecture must protect original images, preserve bride and groom identity, support asynchronous GPU workloads, track quality, and allow human approval before delivery.

## 2. System Overview

```text
Studio Upload
    |
    v
Image Intake Service
    |
    v
Asset Storage + Metadata Database
    |
    v
Scene Analysis Pipeline
    |
    v
Subject Protection + Mask Validation
    |
    v
Weather Recovery Generation
    |
    v
Quality Scoring
    |
    v
Human Review
    |
    v
Export + Audit Log
```

## 3. Major Components

### 3.1 Studio Interface

Purpose:

- Upload images.
- View processing status.
- Compare original and recovered outputs.
- Approve or reject candidates.
- Export approved images.

MVP can be internal-only. Commercial launch should support studio accounts and role-based access.

### 3.2 Image Intake Service

Responsibilities:

- Validate file type.
- Store original image.
- Extract metadata.
- Create processing job.
- Prevent destructive overwrite.
- Attach studio, album, and operator context.

### 3.3 Asset Storage

Stores:

- Original images.
- Intermediate masks.
- Scene analysis artifacts.
- Generated candidates.
- Approved exports.
- Thumbnails and previews.

Storage rules:

- Originals are immutable.
- Outputs are versioned.
- Temporary artifacts have retention policies.
- Tenant isolation is required for production.

### 3.4 Metadata Database

Core entities:

- Studio.
- User.
- Album.
- Image asset.
- Processing job.
- Mask artifact.
- Generated output.
- Quality score.
- Review decision.
- Export record.
- Model version.
- Config version.

### 3.5 Scene Analysis Pipeline

Responsibilities:

- Detect bride and groom.
- Segment protected subject regions.
- Detect sky.
- Estimate horizon.
- Detect candidate mountain/background region.
- Estimate lighting and color temperature.
- Classify weather condition.

Outputs should be stored as structured metadata and visual artifacts.

### 3.6 Subject Protection Layer

This is the most important safety layer.

Responsibilities:

- Create protected masks for bride and groom.
- Expand masks around hair, veil, dress edges, bouquet, hands, and accessories.
- Prevent generation from modifying protected regions.
- Compare before/after protected regions.
- Flag outputs with subject drift.

No output should be eligible for approval if subject preservation fails.

### 3.7 Weather Recovery Engine

Responsibilities:

- Restore blue sky.
- Restore or enhance Jade Dragon Snow Mountain.
- Blend scenery into existing composition.
- Match atmospheric perspective and haze.
- Harmonize lighting and color.

Design principle:

- Separate controllable generation from quality validation.
- The system should be able to try multiple recovery strategies and select the safest candidate.

### 3.8 Quality Scoring Service

Scores:

- Subject preservation.
- Mask edge quality.
- Sky realism.
- Mountain plausibility.
- Lighting consistency.
- Commercial usability.

Quality scores should be visible to operators and stored for model improvement.

### 3.9 Review Workflow

Statuses:

- Uploaded.
- Analyzing.
- Generating.
- Ready for review.
- Approved.
- Rejected.
- Needs manual work.
- Exported.
- Failed.

Review decisions should include reason codes, such as:

- Couple changed.
- Bad edges.
- Fake mountain.
- Fake sky.
- Lighting mismatch.
- Low resolution.
- Not recoverable.

### 3.10 Export Service

MVP:

- Export approved JPG.

Future:

- TIFF.
- PSD.
- Watermarked proof.
- Album package export.
- Studio delivery integration.

## 4. Data Flow

1. Original image is uploaded and stored.
2. Metadata record is created.
3. Job enters asynchronous queue.
4. Scene analysis creates masks and environmental estimates.
5. Subject protection validates locked regions.
6. Weather recovery generates candidates.
7. Quality scoring evaluates candidates.
8. Operator reviews results.
9. Approved output is exported.
10. Audit log records every important version and decision.

## 5. Scalability Design

### Asynchronous Processing

Image generation should not run in the request path. Use a job queue so GPU workers can scale independently.

### Worker Types

- Analysis worker.
- Mask worker.
- Generation worker.
- Scoring worker.
- Export worker.

### Scaling Strategy

- CPU-heavy analysis workers scale separately from GPU-heavy generation workers.
- Queue depth and processing time drive scaling decisions.
- Batch processing can be added without changing the core workflow.

## 6. Model Strategy

The system may combine:

- Segmentation models.
- Human parsing models.
- Sky segmentation.
- Depth or horizon estimation.
- Controlled image generation.
- Image harmonization.
- Similarity and identity preservation checks.
- Quality classifiers.

The product should not depend on one monolithic model. A modular pipeline allows individual components to improve over time.

## 7. Human-in-the-Loop Design

MVP should require human review before export.

Reasons:

- Wedding images are emotionally important.
- Studios need control.
- Quality varies by weather condition.
- Human review creates valuable training and evaluation data.

## 8. Security and Privacy

Production requirements:

- Tenant isolation.
- Private image storage.
- Signed URLs or equivalent controlled access.
- Role-based permissions.
- Audit logs.
- Retention policies.
- Consent tracking.
- Encryption at rest and in transit.

## 9. Observability

Track:

- Upload volume.
- Queue time.
- Generation time.
- Failure rate.
- Approval rate.
- Rejection reasons.
- Model version performance.
- Storage usage.
- Cost per output.

## 10. Future-Proofing

The architecture should support:

- Batch albums.
- More scenic locations.
- Video workflows.
- Advanced retouching.
- Studio-specific style presets.
- Model fine-tuning and evaluation loops.
- Hybrid cloud/local deployment if required by studios.

