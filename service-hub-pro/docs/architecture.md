# Service Hub Pro Architecture

## System purpose
Internal operations platform for Cummins Saudi Arabia service teams across Workshop, Field Service, and PMC.

## Module breakdown
- Auth & Access Control Module: JWT auth, RBAC enforcement, role claims.
- User & Role Management: users, roles, profile lifecycle.
- Work Order / Service Engine: work order lifecycle + state machine.
- Parts & Inventory System: stock, DO tracking, issue/reconcile.
- Workflow Automation Engine: transition triggers, escalation, approvals.
- Reporting & Analytics Module: KPI snapshots and CSV exports.
- Audit & Logging System: immutable activity/event logs.
- Notification System: in-app alerts for parts/escalations/compliance.

## API style
REST-first API with `/v1` versioning for external clients.
