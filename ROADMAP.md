# Roadmap

## Phase 0: Foundation

Target: Project readiness.

### Outcomes

- Product scope locked to Weather Recovery.
- Documentation complete.
- Dataset acquisition plan defined.
- Quality rubric defined.
- Technical architecture selected.
- First studio partner requirements gathered.

### Deliverables

- README.
- Project Bible.
- PRD.
- Architecture document.
- Dataset plan.
- Roadmap.
- TODO list.

## Phase 1: Research Prototype

Target: Prove that natural weather recovery is possible on representative Lijiang wedding images.

### Outcomes

- Collect initial sample dataset.
- Test subject masking and preservation methods.
- Test sky replacement workflows.
- Test Jade Dragon Snow Mountain restoration methods.
- Define visual quality scoring rubric.
- Produce before/after examples for internal evaluation.

### Key Questions

- Can we preserve bride and groom reliably?
- Can mountain recovery look local and believable?
- Which image conditions are recoverable?
- Which conditions should fail or require manual retouching?

## Phase 2: MVP Pipeline

Target: Build the first end-to-end internal production workflow.

### Outcomes

- Upload original image.
- Analyze scene.
- Protect couple with masks.
- Generate weather-recovered candidates.
- Score and store outputs.
- Review and approve outputs.
- Export approved JPG.

### Deliverables

- Internal operator workflow.
- Job queue design.
- Storage design.
- Model/config version tracking.
- Quality dashboard draft.

## Phase 3: Studio Pilot

Target: Validate with one to three Lijiang studios.

### Outcomes

- Process real studio images.
- Measure approval rate.
- Measure manual time saved.
- Collect rejection reasons.
- Improve dataset with permissioned examples.
- Validate pricing assumptions.

### Pilot Success Criteria

- Studio operators approve at least 60% of recoverable test outputs.
- Manual retouching time reduced by at least 30% on approved outputs.
- No approved output has obvious couple identity damage.
- Studios request continued use after pilot.

## Phase 4: Commercial MVP

Target: Paid production launch for Weather Recovery.

### Outcomes

- Tenant-based studio accounts.
- Stable processing pipeline.
- Operator review interface.
- Usage tracking.
- Billing-ready event logs.
- Data retention controls.
- Support workflow.

### Commercial Success Criteria

- Paid studios process real albums.
- Support load is manageable.
- Output quality is consistent enough for repeat use.
- Product can scale beyond the first studio without custom manual handling.

## Phase 5: Production Scale

Target: Scale reliability, throughput, and quality.

### Outcomes

- Batch album processing.
- GPU worker autoscaling.
- Better quality scoring.
- Album-level consistency controls.
- Model evaluation suite.
- Studio admin dashboard.
- More robust data governance.

## Phase 6: Expansion Modules

Target: Expand beyond Weather Recovery after MVP success.

Potential modules:

- Album consistency.
- Fine retouch assist.
- Crowd and object removal.
- Dress and veil cleanup.
- Seasonal scenery styles.
- Video weather recovery.
- Other scenic destination markets.

## Roadmap Principles

- Do not expand before Weather Recovery is trusted.
- Keep human review until quality is proven at scale.
- Build reusable production infrastructure.
- Use real studio data and measured outcomes, not demo images only.

