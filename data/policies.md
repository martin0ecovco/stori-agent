# Credit Approval Policies

## Policy 1 – Approve
**Condition**: credit_score ≥ 700
**Decision**: Approved
The applicant demonstrates strong creditworthiness.

## Policy 2 – Conditional Approve
**Condition**: 600 ≤ credit_score < 700 AND debt_ratio < 0.40
**Decision**: Conditionally Approved
The applicant has acceptable credit with manageable debt levels.

## Policy 3 – Reject
**Condition**: credit_score < 600 OR debt_ratio > 0.50
**Decision**: Rejected
The applicant presents too high a credit risk.
