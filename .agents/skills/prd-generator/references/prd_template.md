# Standard PRD Template

```markdown
# Product Requirements Document: [Product Name]

**Status**: [DRAFT | IN-REVIEW | APPROVED]  
**Version**: 1.0  
**Target Milestone**: v1 MVP  

---

## 1. Problem & Context
- **Problem**: What pain point is being addressed?
- **Why Now**: Why is this timely?
- **Target User**: Primary audience definition.

---

## 2. Goals & Non-Goals
### Goals
1. Deliver core functionality X.
2. Ensure response time under 200ms.

### Non-Goals (Out of Scope)
- Advanced analytics dashboard in MVP.
- Multi-tenant enterprise SSO.

---

## 3. User Stories & Acceptance Criteria

### US-01: [Feature Name]
**As a** [user persona]  
**I want** [action]  
**So that** [benefit]  

**Acceptance Criteria**:
- Given [initial context], when [action occurs], then [expected outcome].
- Given invalid input, when submitted, then return clear error message.

---

## 4. Technical & Governance Constraints
- Follow Antigravity permission policies (`antigravity.yaml`).
- Produce structured artifacts for downstream verification.
```
